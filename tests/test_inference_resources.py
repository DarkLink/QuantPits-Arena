import pytest

from arena.inference.runtime import qlib_resource_options


def test_inference_workers_leave_existing_default_unchanged(monkeypatch):
    monkeypatch.delenv('ARENA_QLIB_WORKERS',raising=False)
    assert qlib_resource_options()=={}


def test_inference_worker_budget_is_forwarded(monkeypatch):
    monkeypatch.setenv('ARENA_QLIB_WORKERS','8')
    assert qlib_resource_options()=={'kernels':8}


@pytest.mark.parametrize('value',['0','-1','1.5','many',''])
def test_invalid_worker_budget_fails_before_feature_loading(monkeypatch,value):
    monkeypatch.setenv('ARENA_QLIB_WORKERS',value)
    with pytest.raises(ValueError,match='positive integer'):
        qlib_resource_options()
