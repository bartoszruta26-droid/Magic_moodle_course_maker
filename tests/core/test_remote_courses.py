import hashlib
from unittest.mock import patch
import pytest
from magic_moodle.moodle_api import MoodleAPIError
from magic_moodle.remote_courses import read_snapshot, apply_edit, READ, EDIT

SITE = hashlib.sha256(b"https://example.invalid").hexdigest()
SNAP = {"courseid": 3, "site_sha256": SITE, "activities": [{"cmid": 8, "editable": True, "revision": "a"*64}]}

class Fake:
    def __init__(self):
        self.calls = []
    def site_info(self):
        return {"siteurl": "https://example.invalid", "functions": [{"name": READ}, {"name": EDIT}]}
    def call(self, name, params):
        import json
        self.calls.append(name)
        return {"snapshot": json.dumps(SNAP)} if name == READ else {"cmid": 8, "chapterid": 9}

def test_read_and_dry_run_never_write(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    result = apply_edit(fake, snap, {"action":"edit-basic", "cmid":8, "revision":"a"*64}, tmp_path)
    assert result["writes"] == 0
    assert EDIT not in fake.calls

def test_conflicting_revision_blocks_write(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    with pytest.raises(MoodleAPIError, match="changed"):
        apply_edit(fake, snap, {"action":"edit-basic", "cmid":8, "revision":"b"*64}, tmp_path, apply=True)
    assert EDIT not in fake.calls

def test_full_backup_required_for_write(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    op = {"action":"edit-basic", "cmid":8, "revision":"a"*64}
    with patch("magic_moodle.remote_courses.inspect_backup", return_value={"profile":"compact"}):
        with pytest.raises(MoodleAPIError, match="full archive"):
            apply_edit(fake, snap, op, tmp_path, apply=True)
    assert EDIT not in fake.calls
    with patch("magic_moodle.remote_courses.inspect_backup", return_value={"profile":"full", "courseid":3, "site_sha256":SITE}):
        assert apply_edit(fake, snap, op, tmp_path, apply=True)["status"] == "applied-readback"
    assert fake.calls.count(EDIT) == 1
