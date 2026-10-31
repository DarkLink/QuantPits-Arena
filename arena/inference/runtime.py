"""Optional feature-worker budget for native inference commands."""
import os


def qlib_resource_options():
    value=os.environ.get('ARENA_QLIB_WORKERS')
    if value is None:
        return {}
    try:
        workers=int(value)
    except ValueError:
        raise ValueError('ARENA_QLIB_WORKERS must be a positive integer') from None
    if workers<1:
        raise ValueError('ARENA_QLIB_WORKERS must be a positive integer')
    return {'kernels':workers}
