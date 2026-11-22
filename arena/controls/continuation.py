"""Exact cache continuation when a pool introduces new instrument identifiers."""
import hashlib
from pathlib import Path
import numpy as np

LEGACY_COMPACT_SOURCE_SHA256 = 'a91f80ea357b701ba3f02a0ab96072889b295878f343a3de85882249d9b212d4'
LEGACY_CONTROL_CODE_SIGNATURE = 'bb085259234075496c902394687dcc166c57ad388681d65dc678dcc33ef6f92c'
LEGACY_KERNEL_SHA256 = '44158fb04c5c99dc8f281eb7a4461fa76dbaa3bdb9b8dec7d0b5a648c232dabc'


def axis_fingerprints(names):
    return [hashlib.sha256(name.encode()).hexdigest() for name in names]


def instrument_axis(runner, cycles):
    history = next(iter(runner.signal_history.values()))
    return sorted({name for cycle in cycles if cycle.has_rebalance
                   for name in history[cycle.cycle_idx].index})


def legacy_upgrade_allowed(manifest, enabled):
    kernel = Path(__file__).with_name('compact_kernel.cpp')
    return (enabled and manifest.get('version') == 'compact-v3'
            and manifest.get('code_signature') == LEGACY_CONTROL_CODE_SIGNATURE
            and hashlib.sha256(kernel.read_bytes()).hexdigest() == LEGACY_KERNEL_SHA256)


def validate_prefix(prior, current, previous_axis, current_axis, old_days):
    """Verify old universe identities and every previously used quote exactly."""
    if (len(previous_axis) != prior['opening'].shape[1]
            or len(set(previous_axis)) != len(previous_axis)):
        raise ValueError('Historical control instrument axis is invalid')
    lookup = {name:i for i,name in enumerate(current_axis)}
    if not set(previous_axis) <= set(lookup):
        raise ValueError('Historical control instruments changed')
    mapping = np.array([lookup[name] for name in previous_axis], dtype=np.int32)
    count = len(prior['cycle_ids'])
    for key in ('sizes','cycle_ids','rebalance'):
        if not np.array_equal(prior[key],current[key][:count],equal_nan=True):
            raise ValueError('Historical control decision or market data changed')
    old_universe = prior['universe']
    if np.any((old_universe < -1) | (old_universe >= len(previous_axis))):
        raise ValueError('Historical control universe index is invalid')
    expected = np.full_like(old_universe,-1)
    valid = old_universe >= 0
    expected[valid] = mapping[old_universe[valid]]
    actual = current['universe'][:count]
    if (not np.array_equal(expected,actual[:,:len(previous_axis)])
            or np.any(actual[:,len(previous_axis):] != -1)):
        raise ValueError('Historical control decision or market data changed')
    for key in ('opening','buy_ok','sell_ok'):
        if not np.array_equal(prior[key],current[key][:count,mapping],equal_nan=True):
            raise ValueError('Historical control decision or market data changed')
    if not np.array_equal(prior['marks'],current['marks'][:old_days,mapping],equal_nan=True):
        raise ValueError('Historical valuation inputs changed')
    return mapping


def remap_holdings(ids, mapping):
    if np.any((ids < -1) | (ids >= len(mapping))):
        raise ValueError('Historical control holding index is invalid')
    result = ids.copy()
    valid = result >= 0
    result[valid] = mapping[result[valid]]
    return result
