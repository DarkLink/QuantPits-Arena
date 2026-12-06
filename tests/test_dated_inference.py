"""Inference state only observes outcomes matured by the requested date."""
import numpy as np
import pandas as pd
import pytest
from types import SimpleNamespace

from arena.inference.registered import batched_scores, fuse_scores, isolate_sequence_history, predict_asof


class DatedDataset:
    def __init__(self):
        self.dates=['2026-09-30','2026-10-08','2026-10-09','2026-10-12','2026-10-13']
        self._memory=np.zeros((5,1))
        self._label=np.array([.1,.2,.3,.4,.5])
        self.horizon=1
        self.segments={'test':['2026-09-30','2026-10-13']}

    def restore_index(self,positions):
        return pd.MultiIndex.from_product([pd.to_datetime(self.dates),['STOCK_01']],names=['datetime','instrument'])[positions]

    def clear_memory(self):
        self._memory[:]=0


class DatedPredictor:
    def __init__(self):self.seen=[]

    def predict(self,dataset):
        end=dataset.segments['test'][1]
        assert not dataset._memory.any()
        self.seen.append((end,dataset._label.copy()))
        value=float(np.nansum(dataset._label))
        index=dataset.restore_index(np.arange(5))
        return pd.Series(value,index=index).loc[:end]


def test_dated_inference_uses_real_trading_sessions_and_preserves_prefix():
    model=DatedPredictor()
    full=predict_asof(model,DatedDataset(),'2026-10-09','2026-10-13')
    first=predict_asof(DatedPredictor(),DatedDataset(),'2026-10-09','2026-10-09')
    assert model.seen[0][1].tolist()[:2]==[.1,.2]
    assert np.isnan(model.seen[0][1][2:]).all()
    assert full.loc[pd.Timestamp('2026-10-09')].iloc[0]==first.iloc[0]
    assert full.loc[pd.Timestamp('2026-10-13')].iloc[0]==1.0


def test_score_plan_ranks_before_intersection_and_uses_equal_group_weights():
    rows = pd.MultiIndex.from_product([pd.to_datetime(['2026-07-03']),
                                     ['STOCK_01', 'STOCK_02', 'STOCK_03']], names=['datetime', 'instrument'])
    scores = {'member_1': pd.Series([3., 1., 2.], index=rows),
              'member_2': pd.Series([3., 1., 2.], index=rows),
              'member_3': pd.Series([1., 2., np.nan], index=rows)}
    simple = fuse_scores(scores, {})
    grouped = fuse_scores(scores, {'groups': [['member_1', 'member_2'], ['member_3']]})
    assert simple.index.equals(rows[:2])
    assert list(simple) == pytest.approx([5/6, 5/9])
    assert list(grouped) == [.75, .75]
    with pytest.raises(ValueError, match='partition'):
        fuse_scores(scores, {'groups': [['member_1', 'member_1'], ['member_3']]})


def test_daily_batch_scores_follow_the_actual_prediction_order():
    dates = pd.to_datetime(['2026-07-03', '2026-07-06'])
    rows = pd.MultiIndex.from_product([['STOCK_01', 'STOCK_02'], dates], names=['instrument', 'datetime']).swaplevel()
    model = SimpleNamespace(predict=lambda _: pd.Series([10, 20, 30, 40], index=rows))
    dataset = SimpleNamespace(segments={'test': ['2026-06-29', '2026-07-06']})
    scores = batched_scores(model, dataset, '2026-07-03', '2026-07-06', {'daily_output_order': True})
    assert dataset.segments['test'] == ['2026-07-03', '2026-07-06']
    assert scores.loc[(dates[0], 'STOCK_02')] == 20
    assert scores.loc[(dates[1], 'STOCK_01')] == 30


def test_sequence_windows_end_at_each_instruments_own_history():
    rows = pd.MultiIndex.from_product([['STOCK_01', 'STOCK_02'], pd.to_datetime(['2026-07-03', '2026-07-06'])],
                                      names=['instrument', 'datetime'])
    windows = [slice(0, 1), slice(0, 2), slice(0, 3), slice(1, 4)]
    dataset = SimpleNamespace(_index=rows, seq_len=3, _batch_slices=np.array(windows, dtype=object),
        _daily_slices=np.array([[windows[0], windows[2]], [windows[1], windows[3]]], dtype=object))
    isolate_sequence_history(dataset)
    assert list(dataset._batch_slices) == [slice(0, 1), slice(0, 2), slice(2, 3), slice(2, 4)]
    assert dataset._daily_slices.tolist() == [[slice(0, 1), slice(2, 3)], [slice(0, 2), slice(2, 4)]]
