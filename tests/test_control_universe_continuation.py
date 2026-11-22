from types import SimpleNamespace
import hashlib
import json
import numpy as np
import pandas as pd
import pytest

from arena.calendar import WeeklyCycle
from arena.controls import compact
from arena.controls.continuation import LEGACY_CONTROL_CODE_SIGNATURE,LEGACY_COMPACT_SOURCE_SHA256
from arena.data.market import MarketDataProvider
from arena.portfolio.policy import ExecutionPolicy


def runner_fixture():
    names=[f'STOCK_{i:03d}' for i in range(140)]
    newcomer='STOCK_001_NEW'
    cycles=[WeeklyCycle(0,'2026-07-03','2026-07-06','2026-07-07',['2026-07-06','2026-07-07']),
            WeeklyCycle(1,'2026-07-10','2026-07-13','2026-07-14',['2026-07-13','2026-07-14'])]
    market=MarketDataProvider(use_real_qlib=True)
    for date in [day for c in cycles for day in c.trading_days]:
        for j,name in enumerate(names+[newcomer]):
            p=10+j*.07+int(date[-2:])*.01
            market._cache[(name,date)]={'real_open':p,'real_close':p*1.003}
            market._tradable_cache[(name,date)]=True
    history={0:pd.Series(1.,index=names),1:pd.Series(1.,index=[newcomer]+names[1:])}
    r=SimpleNamespace(signal_history={'CONTESTANT_A':history},cycles=cycles,
                      execution_policy=ExecutionPolicy(),initial_cash=100000000.,anchor_date='2026-07-03',
                      deal_price_mode='open',registry=SimpleNamespace(list_contestants=lambda:[]),season_id='season_fixture')
    r._setup_market_provider=lambda *args:(market.get_real_price,market.is_tradable)
    passive=SimpleNamespace(to_portfolio_path=lambda:SimpleNamespace(total_return=0.),
        weekly_settlements=[SimpleNamespace(end_nav=1.) for _ in cycles],
        daily_valuations=[SimpleNamespace(date=d,nav=1.) for c in cycles for d in c.trading_days])
    r.taotie_benchmark=SimpleNamespace(engine=passive)
    return r,market


def legacy_cache(directory,runner):
    directory.mkdir()
    price,tradable=runner._setup_market_provider(None,None,None)
    inputs,days=compact.pack_inputs(runner,runner.cycles[:1],price,tradable)
    signature=hashlib.sha256((runner.execution_policy.signature+str(runner.initial_cash)+LEGACY_CONTROL_CODE_SIGNATURE).encode())
    for key,value in inputs.items():signature.update(key.encode()+value.tobytes())
    signature=signature.hexdigest()
    np.savez(directory/f'input_{signature}.npz',**inputs)
    hashes={};prefix={}
    for first in (0,2):
        values=compact.evaluate_batch(inputs,runner.execution_policy,runner.initial_cash,first,2,threads=1)
        values['cutoff']=np.array(days[-1]);path=directory/f'batch_{first:08d}_00002.npz'
        np.savez(path,**values);hashes[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
        prefix[path.name]=values['daily_nav'].copy()
    value=dict(version='compact-v3',signature=signature,count=4,batch_size=2,seed=2026,
        cutoff=days[-1],random_specs=10,deterministic_references=1,nav_frequency='daily',
        policy_signature=runner.execution_policy.signature,code_signature=LEGACY_CONTROL_CODE_SIGNATURE,
        days=days,complete=True,batch_hashes=hashes)
    (directory/'manifest.json').write_text(json.dumps(value))
    return prefix


def compare_batches(a,b,prefix):
    for filename,before in prefix.items():
        with np.load(a/filename) as continued,np.load(b/filename) as full:
            np.testing.assert_array_equal(continued['daily_nav'][:,:,:before.shape[2]],before)
            for key in ('cash','ids','qty','returns','daily_nav','weekly_nav'):
                np.testing.assert_array_equal(continued[key],full[key])


def test_known_legacy_upgrade_is_explicit_and_matches_complete_reference(tmp_path):
    runner,market=runner_fixture();directory=tmp_path/'continued';prefix=legacy_cache(directory,runner)
    with pytest.raises(ValueError,match='implementation changed'):
        compact.run_compact(runner,directory,4,2,threads=1)
    runner.allow_control_upgrade=True
    compact.run_compact(runner,directory,4,2,threads=1)
    compact.run_compact(runner,tmp_path/'full',4,2,threads=1)
    compare_batches(directory,tmp_path/'full',prefix)
    metadata=json.loads((directory/'manifest.json').read_text())
    assert metadata['version']=='compact-v4' and len(metadata['instrument_fingerprints'])==141
    assert 'instruments' not in metadata
    assert not any('STOCK_' in value for value in metadata['instrument_fingerprints'])
    assert metadata['continuation']['added_instruments']==1
    before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in directory.glob('batch_*.npz')}
    compact.run_compact(runner,directory,4,2,threads=1)
    assert before=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in directory.glob('batch_*.npz')}


def test_partial_upgrade_resumes_without_remapping_completed_batch_twice(tmp_path,monkeypatch):
    runner,_=runner_fixture();runner.allow_control_upgrade=True
    directory=tmp_path/'continued';prefix=legacy_cache(directory,runner)
    original=compact.evaluate_batch;calls=[]
    def interrupted(*args,**kwargs):
        calls.append(args[3])
        if len(calls)==2:raise RuntimeError('fixture interruption')
        return original(*args,**kwargs)
    monkeypatch.setattr(compact,'evaluate_batch',interrupted)
    with pytest.raises(RuntimeError,match='fixture interruption'):
        compact.run_compact(runner,directory,4,2,threads=1)
    first=directory/'batch_00000000_00002.npz';before=hashlib.sha256(first.read_bytes()).hexdigest()
    monkeypatch.setattr(compact,'evaluate_batch',original)
    compact.run_compact(runner,directory,4,2,threads=1)
    assert hashlib.sha256(first.read_bytes()).hexdigest()==before
    compact.run_compact(runner,tmp_path/'full',4,2,threads=1)
    compare_batches(directory,tmp_path/'full',prefix)


def test_partial_upgrade_rejects_changed_future_inputs(tmp_path,monkeypatch):
    runner,market=runner_fixture();runner.allow_control_upgrade=True
    directory=tmp_path/'continued';legacy_cache(directory,runner)
    original=compact.evaluate_batch;calls=[]
    def interrupted(*args,**kwargs):
        calls.append(args[3])
        if len(calls)==2:raise RuntimeError('fixture interruption')
        return original(*args,**kwargs)
    monkeypatch.setattr(compact,'evaluate_batch',interrupted)
    with pytest.raises(RuntimeError):compact.run_compact(runner,directory,4,2,threads=1)
    market._cache[('STOCK_001_NEW','2026-07-13')]['real_open']+=1.
    monkeypatch.setattr(compact,'evaluate_batch',original)
    with pytest.raises(ValueError,match='inputs changed'):
        compact.run_compact(runner,directory,4,2,threads=1)


@pytest.mark.parametrize('change',['quote','batch','code','missing'])
def test_upgrade_does_not_accept_historical_changes(tmp_path,change):
    runner,market=runner_fixture();runner.allow_control_upgrade=True
    directory=tmp_path/'continued';legacy_cache(directory,runner)
    if change=='quote':market._cache[('STOCK_000','2026-07-06')]['real_open']+=.01
    elif change=='batch':(directory/'batch_00000000_00002.npz').write_bytes(b'changed fixture')
    elif change=='missing':(directory/'batch_00000000_00002.npz').unlink()
    elif change=='code':
        p=directory/'manifest.json';m=json.loads(p.read_text());m['code_signature']='unknown';p.write_text(json.dumps(m))
    with pytest.raises(ValueError):compact.run_compact(runner,directory,4,2,threads=1)


def test_source_upgrade_allows_only_known_control_source(tmp_path):
    from arena.evaluation import verify_execution_sources
    public=tmp_path/'public';public.mkdir()
    path=public/'evaluation_manifest.json'
    path.write_text(json.dumps({'execution_source_hashes':{'arena/controls/compact.py':LEGACY_COMPACT_SOURCE_SHA256}}))
    with pytest.raises(ValueError):verify_execution_sources(tmp_path)
    verify_execution_sources(tmp_path,allow_control_upgrade=True)
    path.write_text(json.dumps({'execution_source_hashes':{'arena/portfolio/engine.py':'unknown'}}))
    with pytest.raises(ValueError):verify_execution_sources(tmp_path,allow_control_upgrade=True)
