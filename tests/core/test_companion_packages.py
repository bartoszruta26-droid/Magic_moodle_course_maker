from pathlib import Path
import zipfile
import pytest
from magic_moodle.companion_packages import build, verify_zip

ROOT = Path(__file__).resolve().parents[2]


def test_real_companion_packages_are_repeatable(tmp_path):
    a = build(ROOT, tmp_path / "a")
    b = build(ROOT, tmp_path / "b")
    assert a == b
    assert a["publication"] is False
    assert a["moodle"]["component"] == "local_magicmoodle"
    assert "magicmoodle/version.php" in a["moodle"]["members"]
    assert ".codex-plugin/plugin.json" in a["chatgpt"]["members"]


def test_rejects_archive_with_extra_members(tmp_path):
    archive = tmp_path / "bad.zip"
    with zipfile.ZipFile(archive, "w") as out:
        out.writestr("../escape", "bad")
    with pytest.raises(ValueError):
        verify_zip(archive, {"safe": b"good"})


@pytest.mark.parametrize("name", ["../escape", "/absolute", "a//b", "a/./b", "C:/file", "a\\b"])
def test_rejects_noncanonical_archive_member_even_when_expected(tmp_path, name):
    import stat
    archive = tmp_path / "unsafe.zip"
    with zipfile.ZipFile(archive, "w") as out:
        info = zipfile.ZipInfo(name)
        info.create_system = 3
        info.external_attr = (stat.S_IFREG | 0o644) << 16
        out.writestr(info, b"content")
    with pytest.raises(ValueError, match="Unsafe archive member"):
        verify_zip(archive, {name: b"content"})


@pytest.mark.parametrize("symlink", [False, True])
def test_existing_manifest_blocks_package_build(tmp_path, symlink):
    manifest = tmp_path / "companion-manifest.json"
    original = tmp_path / "original"
    original.write_text("preserve")
    if symlink:
        manifest.symlink_to(original)
    else:
        manifest.write_text("preserve")
    with pytest.raises(FileExistsError):
        build(ROOT, tmp_path)
    assert manifest.read_text() == "preserve"
    assert original.read_text() == "preserve"
    assert not list(tmp_path.glob("*.zip"))
