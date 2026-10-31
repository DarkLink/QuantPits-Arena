"""Durable local writes and exclusive operation locks."""
import contextlib
import fcntl
import os
import pickle
import shutil
import tempfile
from pathlib import Path


def clone_run_tree(source, destination):
    """Clone mutable state; share only control batches replaced by atomic rename.

    run_compact never edits these batch archives in place. A subsequent append
    installs a new inode, leaving prior generations unchanged. Checkpoints,
    reports, manifests and all other files retain ordinary copy semantics.
    """
    def copy_file(src, dst):
        path=Path(src)
        if (path.parent.name=='compact' and path.parent.parent.name=='monkey'
                and path.name.startswith('batch_') and path.suffix=='.npz'
                and not path.is_symlink()):
            try:
                os.link(src,dst)
                return dst
            except OSError:
                pass  # Cross-device or unsupported links retain the copy fallback.
        return shutil.copy2(src,dst)
    return shutil.copytree(source,destination,copy_function=copy_file)


def atomic_write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=f'.{path.name}.', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def atomic_pickle(path, value):
    atomic_write(path, pickle.dumps(value, protocol=pickle.HIGHEST_PROTOCOL))


@contextlib.contextmanager
def operation_lock(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError('Another operation holds this evaluation lock') from None
        try:
            yield
        finally:
            fcntl.flock(stream, fcntl.LOCK_UN)
