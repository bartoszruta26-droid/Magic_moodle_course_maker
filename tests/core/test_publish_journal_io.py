import os
import stat

import pytest

from magic_moodle.io_utils import atomic_write_text


@pytest.mark.skipif(os.name != "posix", reason="POSIX directory fsync")
@pytest.mark.parametrize("replace", [True, False])
def test_atomic_write_syncs_file_and_directory(tmp_path, monkeypatch, replace):
    real_fsync = os.fsync
    observed = []

    def spy(fd):
        observed.append(stat.S_ISDIR(os.fstat(fd).st_mode))
        real_fsync(fd)

    monkeypatch.setattr(os, "fsync", spy)
    path = tmp_path / "journal.json"
    atomic_write_text(path, "receipt", replace=replace, sync_directory=True)
    assert path.read_text() == "receipt"
    assert observed == [False, True]
