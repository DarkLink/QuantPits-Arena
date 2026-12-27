#!/usr/bin/env python3
"""Slim completed local evaluation archives after a successful release."""

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from arena.state import atomic_write, operation_lock


# These are copies made by the publication and diagnostic workflows.
RUN_COPY_DIRS = (
    'legacy/runs',
    'staging/runs',
    'swapped_runs',
    'private/diagnostics_before_axis_redaction/runs',
    'private/diagnostics_before_universe_upgrade/staging/runs',
    'private/family_metadata_revision/swapped_runs',
)


class ArchiveError(ValueError):
    """A verification failure with a privacy-safe diagnostic."""


def read_json(path):
    return json.loads(path.read_text())


def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            sha.update(block)
    return sha.hexdigest()


def publication_journals(root):
    return [p for p in (root / 'private/publication_journal.json',
                        root / 'publication_journal.json') if p.is_file()]


def completed_release(root):
    receipt = root / 'complete.json'
    journals = publication_journals(root)
    if not receipt.is_file() or not journals:
        return None
    if any(read_json(p).get('phase') != 'complete' for p in journals):
        return None
    advance = root / 'advance_journal.json'
    if advance.is_file() and read_json(advance).get('phase') != 'complete':
        return None
    value = read_json(receipt)
    if value.get('evaluation_id') != root.name:
        raise ArchiveError('Evaluation completion ID differs from its directory')
    return value


def current_release(repo, archives):
    bundle = repo / 'web/js/data/arena_release.js'
    match = re.search(r'^window\.ARENA_ACTIVE_EVALUATION = "([A-Za-z0-9_-]+)";$',
                      bundle.read_text(), re.MULTILINE)
    if not match:
        raise ArchiveError('The current website bundle has no complete evaluation ID')
    root = archives / match[1]
    receipt = completed_release(root)
    if receipt is None:
        raise ArchiveError('The active evaluation publication is incomplete')
    actual = digest(bundle)
    expected = receipt['bundle_sha256']
    if actual != expected:
        revision = read_json(root / 'private/editorial_revision.json')
        if (revision.get('base_bundle_sha256') != expected
                or revision.get('revised_bundle_sha256') != actual
                or revision.get('cutoff') != receipt['cutoff']
                or revision.get('economic_fields_unchanged') is not True):
            raise ArchiveError('The active website bundle differs from its release receipt')
    inputs = read_json(root / 'inputs/manifest.json')
    if (inputs['cutoff'] != receipt['cutoff'] or set(inputs['seasons']) != set(receipt['seasons'])
            or not inputs['files']):
        raise ArchiveError('The active frozen inputs do not match the release')
    for relative, expected in inputs['files'].items():
        path = root / relative
        if not path.resolve().is_relative_to(root) or digest(path) != expected:
            raise ArchiveError('An active frozen input failed verification')
    return root, receipt


def snapshot_cutoff(directory, seasons, verify_hashes=False, evaluation_id=None):
    """Check that a retained snapshot is resumable across every published pool."""
    cutoffs = set()
    for sid in seasons:
        if not re.fullmatch(r'season_[A-Za-z0-9_]+', sid):
            raise ArchiveError('Invalid published season ID')
        run = directory / f'{sid}_run'
        if not (run / 'checkpoints/latest_state.pkl').is_file():
            raise ArchiveError('A retained snapshot is missing its checkpoint')
        metadata = read_json(run / 'public/evaluation_manifest.json')
        if evaluation_id is not None and metadata['evaluation_id'] != evaluation_id:
            raise ArchiveError('Live checkpoints belong to a different evaluation')
        compact = run / 'monkey/compact'
        manifest = read_json(compact / 'manifest.json')
        count, batch_size = manifest['count'], manifest['batch_size']
        hashes = manifest['batch_hashes']
        if (not manifest.get('complete') or count <= 0 or batch_size <= 0
                or len(hashes) != (count + batch_size - 1) // batch_size
                or manifest['cutoff'] != metadata['cutoff']):
            raise ArchiveError('A retained snapshot has incomplete control coverage')
        if set(hashes) != {p.name for p in compact.glob('batch_*.npz')}:
            raise ArchiveError('A retained snapshot is missing control batches')
        for name, expected in hashes.items():
            path = compact / name
            if not path.is_file() or (verify_hashes and digest(path) != expected):
                raise ArchiveError('A retained control batch failed verification')
        cutoffs.add(metadata['cutoff'])
    if len(cutoffs) != 1:
        raise ArchiveError('Retained pool cutoffs differ')
    return cutoffs.pop()


def previous_snapshot(current, receipt, verify_hashes):
    # The initial legacy clone is preferred over later publication backups.
    for relative in ('legacy/runs', 'swapped_runs'):
        directory = current / relative
        try:
            cutoff = snapshot_cutoff(directory, receipt['seasons'], verify_hashes)
        except (FileNotFoundError, KeyError, ValueError):
            continue
        if cutoff <= receipt['cutoff']:
            return directory, cutoff
    raise ArchiveError('No full preceding snapshot is available to retain')


def source_references(repo, generations):
    """Read operational definitions, including pending admission definitions."""
    directories = [repo / 'manifests', repo / 'artifacts/configs']
    paths = []
    for root in generations:
        directories.extend((root / 'staging/manifests', root / 'staging/artifacts/configs'))
        paths.extend((root / 'entry.json', root / 'inputs/manifest.json'))
    for directory in directories:
        paths.extend(p for p in directory.rglob('*')
                     if p.suffix in ('.yaml', '.yml', '.json', '.toml', '.txt'))
    # These local file references may contain private names. Never echo them.
    return '\n'.join(p.read_text(errors='replace') for p in paths if p.is_file())


def derived_files(directory, keep_checkpoints):
    for run in sorted(directory.glob('season_*_run')):
        if run.is_symlink() or not run.is_dir():
            continue
        patterns = [(run / 'monkey/compact', 'batch_*.npz'), (run / 'private', '*.csv')]
        if not keep_checkpoints:
            patterns.append((run / 'checkpoints', '*.pkl'))
        for folder, pattern in patterns:
            if folder.resolve() != folder:
                continue
            for path in folder.rglob(pattern):
                if path.is_file() and not path.is_symlink() and path.resolve() == path:
                    yield path


def prune_archives(repo, apply=False):
    repo = repo.resolve()
    archives = repo / 'artifacts/evaluations'
    if not archives.is_dir() or archives.resolve() != archives:
        raise ArchiveError('The evaluation archive directory is unavailable')
    if (subprocess.check_output(['git', 'ls-files', '--', 'artifacts/evaluations'], cwd=repo)
            or subprocess.run(['git', 'check-ignore', '-q', 'artifacts/evaluations/'], cwd=repo).returncode):
        raise ArchiveError('Archive pruning requires an ignored, untracked evaluation directory')

    with operation_lock(archives / 'refresh.lock'):
        generations = sorted(p for p in archives.iterdir() if p.is_dir() and not p.is_symlink())
        for root in generations:
            if any(read_json(p).get('phase') == 'prepared' for p in publication_journals(root)):
                raise ArchiveError('A publication transaction needs recovery before archive pruning')
        current, receipt = current_release(repo, archives)
        live_cutoff = snapshot_cutoff(repo / 'runs', receipt['seasons'], apply, current.name)
        if live_cutoff != receipt['cutoff']:
            raise ArchiveError('Live run cutoff differs from the published evaluation')
        previous, prior_cutoff = previous_snapshot(current, receipt, apply)

        references = source_references(repo, generations)
        candidates = set()
        counts = Counter()
        inodes = {}
        device = archives.stat().st_dev
        for root in generations:
            complete = completed_release(root)
            if complete is None or complete['cutoff'] > receipt['cutoff']:
                continue
            # Non-routine releases may contain participant fork source states.
            keep_checkpoints = re.fullmatch(r'advance_\d{8}', root.name) is None or (root / 'entry.json').exists()
            for relative in RUN_COPY_DIRS:
                directory = root / relative
                if directory == previous or not directory.is_dir() or directory.resolve() != directory:
                    continue
                if f'{root.name}/{relative}' in references:
                    continue
                for path in derived_files(directory, keep_checkpoints):
                    if path in candidates:
                        continue
                    info = path.lstat()
                    if not stat.S_ISREG(info.st_mode) or info.st_dev != device:
                        raise ArchiveError('An archive candidate is outside the expected file storage')
                    candidates.add(path)
                    counts[root.name] += 1
                    inode = inodes.setdefault((info.st_dev, info.st_ino), [info.st_blocks * 512, info.st_nlink, 0])
                    inode[2] += 1

        estimated_bytes = sum(size for size, links, selected in inodes.values() if links == selected)
        result = dict(phase='dry_run', cutoff=receipt['cutoff'], retained_previous_cutoff=prior_cutoff,
                      retained_previous=str(previous.relative_to(repo)), files=len(candidates),
                      generations=dict(counts), estimated_reclaimed_bytes=estimated_bytes)
        print(f'Archive candidates: {len(candidates):,} files in {len(counts)} generations; '
              f'estimated release {estimated_bytes / 2**30:.2f} GiB.')
        print(f'Retaining current cutoff {receipt["cutoff"]} and full preceding snapshot {prior_cutoff}.')
        if not apply or not candidates:
            return result

        timestamp = datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S_%f')
        journal = archives / f'archive_maintenance_{timestamp}.json'
        result.update(phase='prepared', free_bytes_before=shutil.disk_usage(archives).free)
        atomic_write(journal, json.dumps(result, indent=2).encode())
        for path in sorted(candidates):
            path.unlink()
        if (snapshot_cutoff(repo / 'runs', receipt['seasons'], evaluation_id=current.name) != live_cutoff
                or snapshot_cutoff(previous, receipt['seasons']) != prior_cutoff):
            raise ArchiveError('Retained snapshot verification failed after archive pruning')
        result.update(phase='complete', free_bytes_after=shutil.disk_usage(archives).free)
        atomic_write(journal, json.dumps(result, indent=2).encode())
        print(f'Removed {len(candidates):,} files; '
              f'available space changed by {(result["free_bytes_after"] - result["free_bytes_before"]) / 2**30:.2f} GiB.')
        print(f'Maintenance receipt: {journal.relative_to(repo)}')
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Remove the verified archive candidates')
    args = parser.parse_args()
    try:
        prune_archives(REPO_ROOT, args.apply)
    except ArchiveError as exc:
        print(f'[FAIL] {exc}', file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, RuntimeError):
        # Some local exceptions can embed private filenames or data.
        print('[FAIL] Archive verification or pruning failed; inspect the release state and maintenance receipt.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
