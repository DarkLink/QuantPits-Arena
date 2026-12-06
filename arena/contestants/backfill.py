"""Staged enrollment from the existing season anchor."""

import hashlib
import json
import pickle
import re
import shutil
import tempfile
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from arena.config import QLIB_DATA_URI, REPO_ROOT, RUNS_DIR
from arena.contestants.lifecycle import (
    candidate_cache, candidate_registry, check_assets, fingerprint, generation_root, write_json,
)
from arena.contestants.manifest import load_manifest
from arena.contestants.registry import ContestantRegistry
from arena.inference.cache import prediction_cache_path
from arena.seasons import SeasonManager
from arena.state import atomic_pickle, atomic_write, clone_run_tree, operation_lock


def verify_backfill_source(root):
    marker = root / 'private/backfill.json'
    if not marker.exists():
        return None
    receipt = json.loads(marker.read_text())
    if receipt['provider_snapshot'] != str(QLIB_DATA_URI.resolve()):
        raise ValueError('Market data snapshot changed during historical admission')
    for relative, expected in receipt['source_files'].items():
        if fingerprint(REPO_ROOT / relative) != expected:
            raise ValueError('Published inputs changed during historical admission')
    for filename, expected in receipt['participants'].items():
        path = root / 'staging/manifests/private' / filename
        if fingerprint(path) != expected:
            raise ValueError('Prepared participant definition changed')
    return receipt


def backfill_inference_lock(root, market):
    return operation_lock(root / 'locks' / candidate_cache(root, market).with_suffix('.lock').name)


def prepare_backfill(spec_path):
    spec = yaml.safe_load(Path(spec_path).read_text())
    root = generation_root(spec['generation'])
    marker = root / 'private/backfill.json'
    with operation_lock(root.parent / 'refresh.lock'):
        if marker.exists():
            receipt = json.loads(marker.read_text())
            if receipt['spec_sha256'] != fingerprint(spec_path):
                raise ValueError('Prepared historical admission has a different specification')
            if not (root / 'complete.json').exists():
                verify_backfill_source(root)
            return root

        registry = ContestantRegistry()
        mapping = yaml.safe_load(registry.alias_map_file.read_text())
        existing = {registry.get_anonymous_id(c.contestant_id) for c in registry.list_contestants()}
        participants = {}
        for filename in spec['participants']:
            if not re.fullmatch(r'contestant_[a-z]+\.yaml', filename):
                raise ValueError('Historical admission requires private anonymous manifests')
            path = registry.private_dir / filename
            participant = load_manifest(path)
            if (participant.contestant_id.lower() + '.yaml' != filename
                    or participant.contestant_id in existing or filename in participants
                    or participant.observation_start or not participant.statistics_eligible
                    or participant.inference_adapter != 'registered'
                    or not participant.train_cutoff < spec['anchor_date']
                    or participant.arena_eligible_from != spec['anchor_date']):
                raise ValueError('Participant is not eligible for independent full-season replay')
            check_assets(participant)
            participants[filename] = participant
        if not participants:
            raise ValueError('Historical admission requires at least one participant')

        sources = {registry.alias_map_file}
        market_files = {}
        for sid in SeasonManager.SEASON_ORDER:
            cfg = SeasonManager.get_season_config(sid)
            run = RUNS_DIR / f'{sid}_run'
            metadata_file = run / 'public/evaluation_manifest.json'
            metadata = json.loads(metadata_file.read_text())
            if (cfg.anchor_date != spec['anchor_date'] or cfg.end_date != spec['end_date']
                    or metadata['cutoff'] != spec['end_date']):
                raise ValueError('Historical admission must use the existing published window')
            source = generation_root(metadata['evaluation_id'])
            provenance_file = source / 'inputs/manifest.json'
            provenance = json.loads(provenance_file.read_text())
            market_file = source / f'inputs/{sid}_market.pkl'
            if (provenance['cutoff'] != spec['end_date']
                    or fingerprint(market_file) != provenance['files'][f'inputs/{sid}_market.pkl']):
                raise ValueError('Published frozen market provenance is invalid')
            market_files[sid] = str(market_file.relative_to(REPO_ROOT))
            sources.update((metadata_file, provenance_file, market_file,
                            run / 'checkpoints/latest_state.pkl', run / 'monkey/compact/manifest.json',
                            prediction_cache_path(cfg.universe_code)))

        private = root / 'staging/manifests/private'
        public = root / 'staging/manifests/public'
        private.mkdir(parents=True, exist_ok=True)
        shutil.copytree(registry.public_dir, public, dirs_exist_ok=True)
        for manifest in mapping['mappings']:
            source = registry.private_dir / manifest['private_file']
            sources.add(source)
            shutil.copy2(source, private / source.name)
        for filename, participant in participants.items():
            cid = participant.contestant_id
            shutil.copy2(participant.source_file, private / filename)
            definition = dict(contestant_id=cid, display_name=cid, family='Anonymous',
                              arena_eligible_from=spec['anchor_date'], integrity_class='RETROSPECTIVE')
            atomic_write(public / filename, yaml.safe_dump(definition, sort_keys=False).encode())
            mapping['mappings'].append(dict(private_id=cid, anonymous_id=cid, private_file=filename, public_file=filename))
        atomic_write(private / 'alias_map.yaml', yaml.safe_dump(mapping, sort_keys=False).encode())
        for sid in SeasonManager.SEASON_ORDER:
            market = SeasonManager.get_season_config(sid).universe_code
            target = candidate_cache(root, market)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(prediction_cache_path(market), target)

        receipt = dict(spec=spec, spec_sha256=fingerprint(spec_path), market_files=market_files,
                       provider_snapshot=str(QLIB_DATA_URI.resolve()),
                       participants={name: fingerprint(private / name) for name in participants},
                       source_files={str(path.relative_to(REPO_ROOT)): fingerprint(path) for path in sorted(sources)})
        write_json(marker, receipt)
    print(f'[backfill] {len(participants)} full-season participants staged across {len(market_files)} pools', flush=True)
    return root


def verify_backfill_asof(root, market, date):
    from arena.inference.batch_infer import patch_graph_temporal_adapter
    from arena.inference.registered import infer_registered

    with backfill_inference_lock(root, market):
        receipt = verify_backfill_source(root)
        path = candidate_cache(root, market)
        signature = fingerprint(path)
        with path.open('rb') as stream:
            cache = pickle.load(stream)
        registry = candidate_registry(root)
        patch_graph_temporal_adapter()
        for filename in receipt['participants']:
            cid = filename.removesuffix('.yaml').upper()
            expected = cache[cid][date]
            actual = infer_registered(registry.get_contestant(cid), market, date, date)[date]
            if not expected.index.equals(actual.index) or not np.allclose(expected, actual, rtol=0, atol=1e-12):
                raise ValueError(f'{market}: {cid} standalone decision differs from its historical window')
        verify_backfill_source(root)
        proof = dict(cache_sha256=signature, participants=receipt['participants'], date=date)
        write_json(root / 'verification' / f'{market}_{date}.json', proof)
    print(f'[verify] {market}: all full-season admission signals agree at {date}', flush=True)


def backfill_cache(root, receipt, market, days):
    path = candidate_cache(root, market)
    anchor = receipt['spec']['anchor_date']
    proof = json.loads((root / 'verification' / f'{market}_{anchor}.json').read_text())
    if proof != dict(cache_sha256=fingerprint(path), participants=receipt['participants'], date=anchor):
        raise ValueError('Historical admission requires a bound standalone decision check for every pool')
    with path.open('rb') as stream:
        cache = pickle.load(stream)
    with prediction_cache_path(market).open('rb') as stream:
        previous = pickle.load(stream)
    targets = {name.removesuffix('.yaml').upper() for name in receipt['participants']}
    if set(cache) != (set(previous) | targets) or set(previous) & targets:
        raise ValueError('Unexpected prediction identities in the candidate cache')
    for key, original in previous.items():
        if original.keys() != cache[key].keys() or any(not s.equals(cache[key][d]) for d, s in original.items()):
            raise ValueError('Candidate changed a published prediction')
    for cid in targets:
        if set(cache[cid]) != set(days) or any(
                not isinstance(s, pd.Series) or s.empty or not s.index.is_unique or not np.isfinite(s).all()
                for s in cache[cid].values()):
            raise ValueError('Historical admission predictions are incomplete')
    return {cid: cache[cid] for cid in sorted(targets)}


def replay_pool(root, sid, receipt, registry, predicted, monkey_count):
    from arena.controls.compact import CompactDistribution
    from arena.controls.monkey import CANONICAL_STRATEGY_SPECS
    from arena.evaluation import verify_execution_sources
    from arena.reports.refresh_release import read_controls
    from arena.reports.sanitizer import DualTierExporter
    from arena.runner.weekly_cycle import WeeklyCycleRunner

    cfg = SeasonManager.get_season_config(sid)
    source = RUNS_DIR / f'{sid}_run'
    verify_execution_sources(source)
    with (source / 'checkpoints/latest_state.pkl').open('rb') as stream:
        state = pickle.load(stream)
    market_file = REPO_ROOT / receipt['market_files'][sid]
    with market_file.open('rb') as stream:
        market = pickle.load(stream)
    cutoff = receipt['spec']['end_date']
    if (not market.snapshot_frozen or any(cp.daily_valuations[-1].date != cutoff for cp in state['engines'].values())):
        raise ValueError('Historical replay requires a frozen market and complete published checkpoints')

    runner = WeeklyCycleRunner(anchor_date=cfg.anchor_date, end_date=cutoff, season_id=sid,
                               initial_cash=cfg.initial_cash, market_provider=market, registry=registry,
                               auth_store_path=candidate_cache(root, cfg.universe_code))
    runner.frozen_signals = {cid: {cycle.cycle_idx: scores[cycle.decision_date] for cycle in runner.cycles}
                             for cid, scores in predicted.items()}
    available = {key[0] for key in market._cache}
    if any(not set(scores.index) <= available for series in runner.frozen_signals.values() for scores in series.values()):
        raise ValueError('Historical admission requires quotes from the published market snapshot')
    if state['cycle_contract'] != {cycle.cycle_idx: (cycle.decision_date, cycle.trade_date) for cycle in runner.cycles}:
        raise ValueError('Historical admission calendar differs from the published run')
    paths = runner.run(contestants=[registry.get_contestant(cid) for cid in predicted])
    new = runner.export_checkpoint()
    if (len(new['engines']) != len(predicted) * len(runner.animals)
            or state['engines'].keys() & new['engines'].keys()):
        raise ValueError('Historical admission did not replay every requested path')
    expected_dates = [cfg.anchor_date] + [day for cycle in runner.cycles for day in cycle.trading_days]
    for key in new['engines']:
        path = paths[key]
        marks = path.daily_valuations
        if ([mark.date for mark in marks] != expected_dates or marks[0].nav != 1.0
                or not all(np.isfinite(mark.nav) and mark.nav > 0 for mark in marks)):
            raise ValueError('Historical admission NAV does not cover the full season')
    state['engines'].update(new['engines'])
    state['signal_history'].update(new['signal_history'])
    signals_path = root / 'inputs' / f'{sid}_signals.pkl'
    market_path = root / 'inputs' / f'{sid}_market.pkl'
    atomic_pickle(signals_path, state['signal_history'])
    if not market_path.exists():
        atomic_write(market_path, market_file.read_bytes())
    if fingerprint(market_path) != fingerprint(market_file):
        raise ValueError('Staged frozen market differs from the published snapshot')
    state['source_signature'] = hashlib.sha256(
        (fingerprint(signals_path) + fingerprint(market_path)).encode()).hexdigest()
    runner.load_checkpoint(state)
    full_paths = {key: engine.to_portfolio_path() for key, engine in runner.engines.items()}
    for key, engine in runner.engines.items():
        full_paths[key].diagnostics['rebalance_days_with_buy'] = engine.rebalance_days_with_buy
    full_paths['BENCHMARK', 'taotie'] = runner.taotie_benchmark.engine.to_portfolio_path()
    full_paths['BENCHMARK', 'ghost_taotie'] = runner.ghost_taotie_benchmark.engine.to_portfolio_path()

    daily, controls = read_controls(source / 'monkey/compact', monkey_count)
    if controls['cutoff'] != cutoff or controls['anchor_date'] != cfg.anchor_date:
        raise ValueError('Published controls do not cover the requested season')
    terminal = daily[:, :, -1] - 1
    del daily
    specs = [spec.spec_id for spec in CANONICAL_STRATEGY_SPECS.values() if not spec.passive_pool]
    distributions = {spec: CompactDistribution(terminal[:, i], np.empty((0, 0)))
                     for i, spec in enumerate(specs)}
    passive = full_paths['BENCHMARK', 'taotie'].total_return
    distributions['P_ALL_0'] = CompactDistribution(np.array([passive]), np.empty((0, 0)), deterministic=True)

    stage = root / 'staging/runs' / source.name
    stage.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f'{sid}.', dir=root / 'private') as temporary:
        ready = Path(temporary) / source.name
        clone_run_tree(source, ready)
        atomic_pickle(ready / 'checkpoints/latest_state.pkl', state)
        exporter = DualTierExporter(source.name, base_dir=Path(temporary))
        artifacts = exporter.export(full_paths, registry)
        exporter.export_monkey_reports(distributions, full_paths, registry)
        old_nav = pd.read_csv(source / 'public/daily_nav_curves.csv', index_col='datetime', float_precision='round_trip')
        new_nav = pd.read_csv(artifacts['public_nav'], index_col='datetime', float_precision='round_trip')
        pd.testing.assert_frame_equal(new_nav[old_nav.columns], old_nav, check_exact=True)
        metadata_file = ready / 'public/evaluation_manifest.json'
        metadata = json.loads(metadata_file.read_text())
        metadata.update(evaluation_id=root.name, signal_source='published_history_plus_full_season_admission',
                        source_signature=state['source_signature'], retrospective_replay=True)
        write_json(metadata_file, metadata)
        if stage.exists():
            stage.rename(Path(temporary) / 'previous_attempt')
        ready.rename(stage)
    print(f'[backfill] {sid}: {len(new["engines"])} independent paths replayed and prior NAV verified', flush=True)


def publish_backfill(spec_path, monkey_count=100000):
    from arena.calendar import TradingCalendar
    from arena.reports.refresh_release import publish, recover_pending_publications

    spec = yaml.safe_load(Path(spec_path).read_text())
    root = generation_root(spec['generation'])
    with operation_lock(root.parent / 'refresh.lock'), ExitStack() as locks:
        recover_pending_publications()
        if (root / 'complete.json').exists():
            receipt = json.loads((root / 'private/backfill.json').read_text())
            if receipt['spec_sha256'] != fingerprint(spec_path):
                raise ValueError('Completed historical admission has a different specification')
            print('[backfill] historical admission is already published', flush=True)
            return
        receipt = verify_backfill_source(root)
        if not receipt or receipt['spec_sha256'] != fingerprint(spec_path):
            raise ValueError('Historical admission must be prepared before publication')
        sids = list(receipt['market_files'])
        days = TradingCalendar().get_trading_days(spec['anchor_date'], spec['end_date'])
        all_scores = {}
        for sid in sids:
            market = SeasonManager.get_season_config(sid).universe_code
            locks.enter_context(backfill_inference_lock(root, market))
            all_scores[sid] = backfill_cache(root, receipt, market, days)
        registry = candidate_registry(root)
        for filename in receipt['participants']:
            check_assets(registry.get_contestant(filename.removesuffix('.yaml').upper()))
        legacy = root / 'legacy/chronicles'
        if not legacy.exists():
            legacy.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=legacy.parent) as temporary:
                copied = Path(temporary) / 'chronicles'
                shutil.copytree(REPO_ROOT / 'chronicles', copied)
                copied.rename(legacy)
        (root / 'private').mkdir(exist_ok=True)
        files = {}
        for sid in sids:
            replay_pool(root, sid, receipt, registry, all_scores[sid], monkey_count)
            for kind in ('signals', 'market'):
                relative = f'inputs/{sid}_{kind}.pkl'
                files[relative] = fingerprint(root / relative)
        write_json(root / 'inputs/manifest.json', dict(cutoff=spec['end_date'], seasons=sids, files=files,
                   historical_signal_source='published_history_plus_full_season_admission'))
        verify_backfill_source(root)
        publish(root, sids, spec['end_date'], monkey_count)
