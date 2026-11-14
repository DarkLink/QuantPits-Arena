from copy import deepcopy
import hashlib
import json
import pickle
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from arena.calendar import WeeklyCycle
from arena.controls.compact import pack_inputs, evaluate_batch
from arena.data.market import MarketDataProvider
from arena.data.vintage import continue_market_vintage
from arena.portfolio.policy import ExecutionPolicy


def providers():
    old=MarketDataProvider(use_real_qlib=True)
    for date in ('2026-07-03','2026-07-06'):
        old._cache[('STOCK_01',date)]={
            'real_open':10.,'real_close':10.25,'factor':1.,'adj_open':10.,'adj_close':10.25}
        old._tradable_cache[('STOCK_01',date)]=True
    old._reindex()
    fresh=deepcopy(old)
    for row in fresh._cache.values():
        row['real_open']*=1+1e-7
        row['real_close']*=1-1e-7
    fresh._cache[('STOCK_01','2026-07-13')]={
        'real_open':11.,'real_close':11.25,'factor':1.,'adj_open':11.,'adj_close':11.25}
    fresh._tradable_cache[('STOCK_01','2026-07-13')]=True
    fresh._reindex()
    return old,fresh


def test_continuation_keeps_exact_history_new_quotes_and_stale_marks():
    old,fresh=providers()
    before_old,before_fresh=pickle.dumps(old),pickle.dumps(fresh)
    continued,receipt=continue_market_vintage(old,fresh,'2026-07-06')
    assert continued._cache[('STOCK_01','2026-07-03')]==old._cache[('STOCK_01','2026-07-03')]
    assert continued._cache[('STOCK_01','2026-07-13')]==fresh._cache[('STOCK_01','2026-07-13')]
    assert continued.quote('STOCK_01','2026-07-07').price==10.25
    assert continued.snapshot_frozen
    assert receipt['changed_source_quotes']==4
    assert pickle.dumps(old)==before_old and pickle.dumps(fresh)==before_fresh


@pytest.mark.parametrize('change',[
    'price_revision','subcent_revision','cent_boundary','validity','tradability',
    'missing_row','extra_row','coverage','direction','event',
])
def test_continuation_rejects_substantive_historical_changes(change):
    old,fresh=providers();key=('STOCK_01','2026-07-06')
    if change=='price_revision':fresh._cache[key]['real_open']=11.
    elif change=='subcent_revision':fresh._cache[key]['real_open']=10.0001
    elif change=='cent_boundary':
        old._cache[key]['real_open']=10.0049999
        fresh._cache[key]['real_open']=10.0050001
    elif change=='validity':fresh._cache[key]['real_open']=np.nan
    elif change=='tradability':fresh._tradable_cache[key]=False
    elif change=='missing_row':del fresh._cache[key]
    elif change=='extra_row':fresh._cache[('STOCK_02',key[1])]=dict(fresh._cache[key])
    elif change=='coverage':fresh.metadata_coverage['direction_status']=True
    elif change=='direction':fresh.direction_status[('STOCK_01',key[1],'BUY')]=False
    elif change=='event':fresh.events[key[1]]=[{'event_id':'EVENT_01'}]
    with pytest.raises(ValueError):continue_market_vintage(old,fresh,'2026-07-06')


def test_controls_continue_from_identical_historical_inputs():
    old,fresh=providers();continued,_=continue_market_vintage(old,fresh,'2026-07-06')
    cycles=[WeeklyCycle(0,'2026-07-03','2026-07-06','2026-07-06',['2026-07-06']),
            WeeklyCycle(1,'2026-07-06','2026-07-13','2026-07-13',['2026-07-13'])]
    runner=SimpleNamespace(signal_history={'CONTESTANT_A':{
        i:pd.Series([1.],index=['STOCK_01']) for i in range(2)}},deal_price_mode='open')
    previous,_=pack_inputs(runner,cycles[:1],old.get_real_price,old.is_tradable)
    combined,_=pack_inputs(runner,cycles,continued.get_real_price,continued.is_tradable)
    for key in previous:
        np.testing.assert_array_equal(previous[key],combined[key][:len(previous[key])])
    policy=ExecutionPolicy()
    first=evaluate_batch(previous,policy,100000000,0,3,threads=1)
    full=evaluate_batch(combined,policy,100000000,0,3,threads=1)
    tail={k:v[1:].copy() for k,v in combined.items()}
    tail['starts']-=1;tail['ends']-=1
    appended=evaluate_batch(tail,policy,100000000,0,3,threads=1,state=first)
    np.testing.assert_array_equal(first['daily_nav'],full['daily_nav'][:,:,:1])
    np.testing.assert_array_equal(appended['daily_nav'],full['daily_nav'][:,:,1:])
    for key in ('cash','ids','qty','returns'):
        np.testing.assert_array_equal(appended[key],full[key])


@pytest.mark.parametrize('mutation',[None,'source','candidate','current'])
def test_native_continuation_verifies_provenance_and_resumed_inputs(tmp_path,monkeypatch,mutation):
    from arena import evaluation
    old,fresh=providers();sid='season_01';generation='published_fixture'
    manifest=tmp_path/'runs'/f'{sid}_run/public/evaluation_manifest.json'
    manifest.parent.mkdir(parents=True)
    manifest.write_text(json.dumps({'evaluation_id':generation,'cutoff':'2026-07-06'}))
    inputs=tmp_path/'artifacts/evaluations'/generation/'inputs';inputs.mkdir(parents=True)
    source=inputs/f'{sid}_market.pkl';source.write_bytes(pickle.dumps(old))
    expected=hashlib.sha256(source.read_bytes()).hexdigest()
    (inputs/'manifest.json').write_text(json.dumps({
        'cutoff':'2026-07-06','files':{f'inputs/{sid}_market.pkl':expected}}))
    monkeypatch.setattr(evaluation,'REPO_ROOT',tmp_path)
    monkeypatch.setattr(evaluation,'RUNS_DIR',tmp_path/'runs')
    monkeypatch.setattr(evaluation.SeasonManager,'get_season_config',lambda s:SimpleNamespace(anchor_date='2026-07-03'))
    def load(self,*args):self.__dict__.update(deepcopy(fresh.__dict__))
    monkeypatch.setattr(MarketDataProvider,'load_qlib_data',load)
    target=tmp_path/'candidate'
    result=evaluation.continuation_market(target,sid,'2026-07-13')
    assert result.snapshot_frozen and result.get_real_price('STOCK_01','2026-07-06','close')==10.25
    if mutation=='source':source.write_bytes(b'changed fixture')
    elif mutation=='candidate':(target/'private/market_vintage'/f'{sid}.pkl').write_bytes(b'changed fixture')
    elif mutation=='current':fresh._cache[('STOCK_01','2026-07-13')]['real_close']=12.
    if mutation:
        with pytest.raises(ValueError,match='digest changed|inputs changed'):
            evaluation.continuation_market(target,sid,'2026-07-13')
    else:
        resumed=evaluation.continuation_market(target,sid,'2026-07-13')
        assert resumed.__dict__==result.__dict__
