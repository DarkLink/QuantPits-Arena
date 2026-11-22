"""Continue a published quote vintage across bounded source rounding drift."""
from copy import deepcopy
import numpy as np


def continue_market_vintage(previous, current, cutoff, added_instruments=()):
    """Keep exact historical quotes; accept only unchanged economic observations.

    Refreshed float32 adjusted prices and factors can change their quotient by
    a few rounding units. Both a two-float32-epsilon relative bound and equality
    at two decimal places are required. The new representation never replaces
    a published historical quote, and the control executor still checks its
    historical inputs with exact equality.
    """
    old = previous._cache
    if not old or any(date > cutoff for _, date in old):
        raise ValueError('Published market vintage has an invalid cutoff')
    first = min(date for _, date in old)
    old_names = {key[0] for key in old}
    added_names = set(added_instruments)
    if added_names & old_names or {key[0] for key in current._cache} != old_names | added_names:
        raise ValueError('Market continuation instrument scope changed')
    historical = {key for key in current._cache if key[0] in old_names and first <= key[1] <= cutoff}
    padding = historical - set(old)
    if set(old) - historical or any(
        current._tradable_cache.get(key) or
        not all(np.isnan(float(current._cache[key][field]))
                for field in ('real_open','real_close','adj_open','adj_close'))
        for key in padding
    ):
        raise ValueError('Historical market coverage changed')
    if previous.metadata_coverage != current.metadata_coverage:
        raise ValueError('Historical market metadata coverage changed')
    if previous.direction_status != current.direction_status or previous.events != current.events:
        raise ValueError('Historical execution metadata changed')
    changed = 0
    maximum = 0.
    for key, before in old.items():
        after = current._cache[key]
        if previous._tradable_cache.get(key) != current._tradable_cache.get(key):
            raise ValueError('Historical market tradability changed')
        for field in ('real_open', 'real_close'):
            a, b = float(before[field]), float(after[field])
            if a == b or (np.isnan(a) and np.isnan(b)):
                continue
            if not (np.isfinite(a) and np.isfinite(b) and a > 0 and b > 0):
                raise ValueError('Historical quote validity changed')
            relative = abs(b - a) / a
            if relative > 2 * np.finfo(np.float32).eps or np.rint(a * 100) != np.rint(b * 100):
                raise ValueError('Historical price revision exceeds source rounding bounds')
            changed += 1
            maximum = max(maximum, relative)
    continued = deepcopy(current)
    # A refreshed source can add unquoted rows with a factor but no prices.
    # Keep the published absence, including its last-valid-quote behavior.
    for key in padding:
        del continued._cache[key]
        continued._tradable_cache.pop(key, None)
    continued._cache.update(deepcopy(old))
    continued._tradable_cache.update(deepcopy(previous._tradable_cache))
    continued._reindex()
    continued.snapshot_frozen = True
    record = dict(policy='published_history_plus_new_sessions', cutoff=cutoff,
                  historical_rows=len(old), changed_source_quotes=changed,
                  max_relative_source_drift=maximum)
    if padding:
        record['ignored_empty_history_rows'] = len(padding)
    if added_names:
        record['added_instruments'] = len(added_names)
    return continued, record
