from pathlib import Path

from arena.state import atomic_write, clone_run_tree


def test_control_append_and_mutable_files_leave_archived_generation_unchanged(tmp_path):
    source=tmp_path/'source';batch=Path('monkey/compact/batch_00000000_01000.npz')
    (source/batch).parent.mkdir(parents=True)
    atomic_write(source/batch,b'original control batch')
    (source/'state.txt').write_text('original state')
    staged=tmp_path/'staged';clone_run_tree(source,staged)
    assert (source/batch).stat().st_ino==(staged/batch).stat().st_ino
    assert (source/'state.txt').stat().st_ino!=(staged/'state.txt').stat().st_ino
    atomic_write(staged/batch,b'extended control batch')
    (staged/'state.txt').write_text('extended state')
    assert (source/batch).read_bytes()==b'original control batch'
    assert (source/'state.txt').read_text()=='original state'
    ready=tmp_path/'ready';clone_run_tree(staged,ready)
    atomic_write(ready/batch,b'next control append')
    assert (staged/batch).read_bytes()==b'extended control batch'


def test_run_clone_falls_back_when_hard_links_are_unavailable(tmp_path,monkeypatch):
    source=tmp_path/'source';batch=Path('monkey/compact/batch_00000000_01000.npz')
    (source/batch).parent.mkdir(parents=True);(source/batch).write_bytes(b'control data')
    def unsupported(*args):raise OSError('simulated unsupported hard link')
    monkeypatch.setattr('arena.state.os.link',unsupported)
    target=tmp_path/'target';clone_run_tree(source,target)
    assert (target/batch).read_bytes()==b'control data'
    assert (source/batch).stat().st_ino!=(target/batch).stat().st_ino
