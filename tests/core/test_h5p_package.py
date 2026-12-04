import json
import stat
import zipfile

import pytest

from magic_moodle.h5p_package import H5PError, inspect


def make_package(path, *, extra=(), meta=None, content=None):
    if meta is None:
        meta = {"title": "Synthetic", "mainLibrary": "H5P.MultiChoice",
                "preloadedDependencies": [{"machineName": "H5P.MultiChoice",
                                           "majorVersion": 1, "minorVersion": 16}]}
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("h5p.json", json.dumps(meta))
        archive.writestr("content/content.json", json.dumps(content or {"question": "Test"}))
        for name, value in extra:
            archive.writestr(name, value)
    return path


def test_reports_external_library_without_claiming_runtime(tmp_path):
    result = inspect(make_package(tmp_path / "test.h5p"))
    assert result["external_dependencies"] == [["H5P.MultiChoice", 1, 16]]
    assert result["runtime_verified"] is False
    assert result["publication_ready"] is False


@pytest.mark.parametrize("name", ["../escape", "/absolute", "content/../escape", "content\\file", "H5P.JSON"])
def test_unsafe_or_colliding_members_rejected(tmp_path, name):
    with pytest.raises(H5PError):
        inspect(make_package(tmp_path / "test.h5p", extra=[(name, "bad")]))


def test_bundled_library_matches_declared_dependency(tmp_path):
    library = {"machineName": "H5P.MultiChoice", "majorVersion": 1, "minorVersion": 16}
    result = inspect(make_package(tmp_path / "test.h5p", extra=[
        ("H5P.MultiChoice-1.16/library.json", json.dumps(library))]))
    assert result["external_dependencies"] == []
    assert not result["moodle_import_verified"]


def test_symlink_member_rejected(tmp_path):
    entry = zipfile.ZipInfo("content/link")
    entry.create_system = 3
    entry.external_attr = (stat.S_IFLNK | 0o777) << 16
    with pytest.raises(H5PError, match="Nonregular"):
        inspect(make_package(tmp_path / "test.h5p", extra=[(entry, "outside")]))


def test_main_library_must_be_declared(tmp_path):
    with pytest.raises(H5PError, match="mainLibrary"):
        inspect(make_package(tmp_path / "test.h5p", meta={"title": "Test", "mainLibrary": "H5P.MultiChoice"}))
