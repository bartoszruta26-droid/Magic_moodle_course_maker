import hashlib
from unittest.mock import patch
import pytest
from magic_moodle.moodle_api import MoodleAPIError
from magic_moodle.remote_courses import read_snapshot, apply_edit, READ, EDIT

SITE = hashlib.sha256(b"https://example.invalid").hexdigest()
SNAP = {"courseid": 3, "site_sha256": SITE, "activities": [{"cmid": 8, "editable": True, "revision": "a"*64, "type": "page", "html": ""}]}

class Fake:
    def __init__(self):
        self.calls = []
        self.changed = False
    def site_info(self):
        return {"siteurl": "https://example.invalid", "functions": [{"name": READ}, {"name": EDIT}]}
    def call(self, name, params):
        import json
        self.calls.append(name)
        if name == READ:
            snapshot = {**SNAP, "activities": [{**SNAP["activities"][0], "revision": "b"*64 if self.changed else "a"*64}]}
            return {"snapshot": json.dumps(snapshot)}
        self.changed = True
        return {"cmid": 8, "chapterid": 9}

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

def test_unchanged_readback_is_not_success(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    original = fake.call
    def unchanged(name, params):
        result = original(name, params)
        fake.changed = False
        return result
    fake.call = unchanged
    with patch("magic_moodle.remote_courses.inspect_backup", return_value={"profile":"full", "courseid":3, "site_sha256":SITE}):
        with pytest.raises(MoodleAPIError, match="cannot be reconciled"):
            apply_edit(fake, snap, {"action":"edit-basic", "cmid":8, "revision":"a"*64}, tmp_path, apply=True)
    assert fake.calls.count(EDIT) == 1

def test_snapshot_cursor_pages():
    import json
    class Paged(Fake):
        def call(self, name, params):
            cursor = params["aftercmid"]
            page = {**SNAP, "activities": [{"cmid": 8 if cursor == 0 else 10}],
                    "next_aftercmid": 8 if cursor == 0 else None}
            return {"snapshot": json.dumps(page)}
    assert [a["cmid"] for a in read_snapshot(Paged(), 3)["activities"]] == [8, 10]

def test_snapshot_repeated_cursor_rejected():
    import json
    class Repeated(Fake):
        def call(self, name, params):
            return {"snapshot": json.dumps({**SNAP, "next_aftercmid": 8})}
    with pytest.raises(MoodleAPIError, match="repeated"):
        read_snapshot(Repeated(), 3)

def test_wrong_html_readback_fails(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    with patch("magic_moodle.remote_courses.inspect_backup", return_value={"profile":"full", "courseid":3, "site_sha256":SITE}):
        with pytest.raises(MoodleAPIError, match="cannot be reconciled"):
            apply_edit(fake, snap, {"action":"edit-basic", "cmid":8, "revision":"a"*64, "html":"unexpected"}, tmp_path, apply=True)
    assert fake.calls.count(EDIT) == 1
