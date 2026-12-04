import hashlib
import json
import zipfile

import pytest

from magic_moodle.backup_inspect import inspect_backup


def fixture(tmp_path, *, manifest_id=3, native_id=3, extra=None):
    archive = tmp_path / "course.mbz"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("moodle_backup.xml", f"<moodle_backup><information><original_course_id>{native_id}</original_course_id><settings><setting><name>users</name><value>0</value></setting></settings></information></moodle_backup>")
        z.writestr("course/course.xml", f'<course id="{native_id}"/>')
        z.writestr("files.xml", "<files/>")
        if extra:
            z.writestr(extra, "test")
    (tmp_path / "manifest.json").write_text(json.dumps({
        "format": "magic-moodle-native-backup-v1", "status": "native_created",
        "profile": "full", "users": False, "threshold_bytes": 100,
        "courseid": manifest_id, "archive": archive.name, "bytes": archive.stat().st_size,
        "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(), "excluded_resources": [],
    }))
    return tmp_path


def test_native_course_identity(tmp_path):
    assert inspect_backup(fixture(tmp_path))["courseid"] == 3


def test_native_course_identity_mismatch(tmp_path):
    with pytest.raises(ValueError, match="identity"):
        inspect_backup(fixture(tmp_path, native_id=4))


def test_unsafe_archive_path(tmp_path):
    with pytest.raises(ValueError, match="Unsafe"):
        inspect_backup(fixture(tmp_path, extra="../outside"))

def test_native_site_identity_mismatch(tmp_path):
    fixture(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["site_sha256"] = hashlib.sha256(b"https://example.invalid").hexdigest()
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="site identity"):
        inspect_backup(tmp_path)
