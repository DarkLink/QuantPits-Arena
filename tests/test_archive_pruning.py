import json
import subprocess
from pathlib import Path

import pytest

from arena.state import clone_run_tree
from scripts.prune_evaluation_archives import ArchiveError, digest, prune_archives


SEASON = 'season_01'
BATCH = Path('monkey/compact/batch_00000000_00001.npz')
CHECKPOINT = Path('checkpoints/latest_state.pkl')
RAW = Path('private/detail.csv')


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def save(path, value):
    write(path, json.dumps(value))


def make_run(path, evaluation_id, cutoff):
    write(path / BATCH, 'control batch')
    write(path / CHECKPOINT, 'fixture checkpoint')
    write(path / RAW, 'normalized fixture detail')
    write(path / 'private/receipt.json', '{}')
    write(path / 'public/daily_nav_curves.csv', 'date,nav\n2026-07-03,1.0\n')
    write(path / 'monkey/compact/input_fixture.npz', 'frozen fixture')
    save(path / 'monkey/compact/manifest.json', dict(complete=True, cutoff=cutoff,
         count=1, batch_size=1, batch_hashes={BATCH.name: digest(path / BATCH)}))
    save(path / 'public/evaluation_manifest.json', dict(evaluation_id=evaluation_id, cutoff=cutoff))
    return path


def make_release(root, cutoff):
    save(root / 'complete.json', dict(evaluation_id=root.name, cutoff=cutoff, seasons=[SEASON]))
    save(root / 'private/publication_journal.json', dict(phase='complete'))


@pytest.fixture
def archive_repo(tmp_path):
    subprocess.run(['git', 'init', '-q'], cwd=tmp_path, check=True)
    write(tmp_path / '.gitignore', 'artifacts/evaluations/\nruns/\n')
    archives = tmp_path / 'artifacts/evaluations'
    current = archives / 'advance_20261218'
    previous = current / 'legacy/runs/season_01_run'
    live = make_run(tmp_path / 'runs/season_01_run', current.name, '2026-12-18')
    make_run(previous, 'advance_20261211', '2026-12-11')
    make_release(current, '2026-12-18')
    clone_run_tree(live, current / 'staging/runs/season_01_run')
    clone_run_tree(previous, current / 'swapped_runs/season_01_run')
    bundle = tmp_path / 'web/js/data/arena_release.js'
    write(bundle, f'window.ARENA_ACTIVE_EVALUATION = "{current.name}";\n')
    receipt = json.loads((current / 'complete.json').read_text())
    receipt['bundle_sha256'] = digest(bundle)
    save(current / 'complete.json', receipt)
    write(current / 'inputs/frozen.txt', 'frozen input')
    save(current / 'inputs/manifest.json', dict(cutoff='2026-12-18', seasons=[SEASON],
         files={'inputs/frozen.txt': digest(current / 'inputs/frozen.txt')}))

    old = archives / 'advance_20261204'
    make_release(old, '2026-12-04')
    old_run = make_run(old / 'staging/runs/season_01_run', old.name, '2026-12-04')
    clone_run_tree(old_run, old / 'swapped_runs/season_01_run')
    admission = archives / 'entry_fixture'
    make_release(admission, '2026-12-04')
    make_run(admission / 'swapped_runs/season_01_run', admission.name, '2026-12-04')
    referenced = archives / 'advance_20261127'
    make_release(referenced, '2026-11-27')
    source = make_run(referenced / 'staging/runs/season_01_run', referenced.name, '2026-11-27')
    write(tmp_path / 'manifests/private/reference.yaml',
          f'source: {source.relative_to(tmp_path) / CHECKPOINT}\n')
    make_run(archives / 'advance_20261225/staging/runs/season_01_run', 'pending', '2026-12-25')
    return tmp_path


def test_prune_completed_copies_preserves_releases_and_history(archive_repo):
    archives = archive_repo / 'artifacts/evaluations'
    current = archives / 'advance_20261218'
    live = archive_repo / 'runs/season_01_run'
    previous = current / 'legacy/runs/season_01_run'
    old = archives / 'advance_20261204'
    old_stage = old / 'staging/runs/season_01_run'
    admission = archives / 'entry_fixture/swapped_runs/season_01_run'
    copies = [current / 'staging/runs/season_01_run', current / 'swapped_runs/season_01_run',
              old_stage, old / 'swapped_runs/season_01_run']
    expected_bytes = sum((run / name).stat().st_blocks * 512 for run in copies for name in (RAW, CHECKPOINT))
    expected_bytes += sum(path.stat().st_blocks * 512 for path in (old_stage / BATCH, admission / BATCH, admission / RAW))

    preview = prune_archives(archive_repo)
    assert preview['files'] == 14
    assert preview['estimated_reclaimed_bytes'] == expected_bytes
    assert all((run / BATCH).is_file() for run in copies)

    result = prune_archives(archive_repo, apply=True)
    assert result['phase'] == 'complete' and result['files'] == preview['files']
    for run in copies:
        assert not any((run / path).exists() for path in (BATCH, CHECKPOINT, RAW))
        for path in ('public/daily_nav_curves.csv', 'monkey/compact/manifest.json',
                     'monkey/compact/input_fixture.npz', 'private/receipt.json'):
            assert (run / path).is_file()
    assert (admission / CHECKPOINT).is_file()
    assert not (admission / BATCH).exists() and not (admission / RAW).exists()
    for run in (live, previous, archives / 'advance_20261127/staging/runs/season_01_run',
                archives / 'advance_20261225/staging/runs/season_01_run'):
        assert all((run / path).is_file() for path in (BATCH, CHECKPOINT, RAW))
    assert (current / 'inputs/frozen.txt').is_file()
    assert len(list(archives.glob('archive_maintenance_*.json'))) == 1
    assert prune_archives(archive_repo, apply=True)['files'] == 0


def test_prune_requires_recovered_publication(archive_repo):
    root = archive_repo / 'artifacts/evaluations/advance_20261204'
    save(root / 'private/publication_journal.json', dict(phase='prepared'))
    with pytest.raises(ArchiveError, match='needs recovery'):
        prune_archives(archive_repo, apply=True)
    assert (root / 'staging/runs/season_01_run' / BATCH).is_file()


def test_prune_refuses_incomplete_live_controls(archive_repo):
    live = archive_repo / 'runs/season_01_run'
    (live / BATCH).unlink()
    with pytest.raises(ArchiveError, match='missing control batches'):
        prune_archives(archive_repo, apply=True)
    old = archive_repo / 'artifacts/evaluations/advance_20261204/staging/runs/season_01_run'
    assert (old / BATCH).is_file()
