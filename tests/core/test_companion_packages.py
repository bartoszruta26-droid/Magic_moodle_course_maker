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
