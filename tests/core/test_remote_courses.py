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
    result = apply_edit(fake, snap, {"action":"edit-basic", "cmid":8, "revision":"a"*64, "html":""}, tmp_path)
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
    op = {"action":"edit-basic", "cmid":8, "revision":"a"*64, "html":""}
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
            apply_edit(fake, snap, {"action":"edit-basic", "cmid":8, "revision":"a"*64, "html":""}, tmp_path, apply=True)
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


@pytest.fixture
def edit_cli(tmp_path, monkeypatch):
    import json
    from magic_moodle import remote_courses

    fake = Fake()
    snapshot = tmp_path / "snapshot.json"
    operation = tmp_path / "operation.json"
    result = tmp_path / "result.json"
    snapshot.write_text(json.dumps({**SNAP, "inventory_only": False}), encoding="utf-8")
    operation.write_text(json.dumps({"action": "edit-basic", "cmid": 8, "revision": "a"*64, "html": ""}), encoding="utf-8")
    monkeypatch.setattr(remote_courses.MoodleConfig, "from_env", lambda: None)
    monkeypatch.setattr(remote_courses, "MoodleClient", lambda config: fake)
    monkeypatch.setattr(remote_courses, "inspect_backup",
                        lambda backup: {"profile": "full", "courseid": 3, "site_sha256": SITE})
    monkeypatch.setattr("sys.argv", ["remote_courses", "edit", str(snapshot), str(operation),
                                   "--backup", str(tmp_path), "--apply", "--result", str(result)])
    return remote_courses, fake, result, result.with_name(result.name + ".pending")


def test_cli_pending_blocks_replay_before_remote_write(edit_cli):
    remote, fake, result, journal = edit_cli
    journal.write_text("unresolved", encoding="utf-8")
    with pytest.raises(MoodleAPIError, match="manual reconciliation"):
        remote.main()
    assert fake.calls == []
    assert journal.read_text(encoding="utf-8") == "unresolved"
    assert not result.exists()


def test_cli_lost_response_retains_pending_and_prevents_replay(edit_cli):
    import json
    remote, fake, result, journal = edit_cli
    original = fake.call

    def lost_response(name, params):
        if name == EDIT:
            assert journal.is_file()
            original(name, params)
            raise MoodleAPIError("connection lost after write")
        return original(name, params)

    fake.call = lost_response
    with pytest.raises(MoodleAPIError, match="connection lost"):
        remote.main()
    assert fake.changed
    assert not result.exists()
    assert json.loads(journal.read_text(encoding="utf-8"))["status"] == "outcome_unknown_until_readback"
    with pytest.raises(MoodleAPIError, match="manual reconciliation"):
        remote.main()
    assert fake.calls.count(EDIT) == 1


def test_cli_report_failure_preserves_pending(edit_cli, monkeypatch):
    remote, fake, result, journal = edit_cli

    def fail_report(path, content, **kwargs):
        raise OSError("report write failed")

    monkeypatch.setattr(remote, "atomic_write_text", fail_report)
    with pytest.raises(OSError, match="report write failed"):
        remote.main()
    assert journal.is_file()
    assert not result.exists()
    with pytest.raises(MoodleAPIError, match="manual reconciliation"):
        remote.main()
    assert fake.calls.count(EDIT) == 1


def test_cli_success_writes_report_then_removes_pending(edit_cli):
    import json
    remote, fake, result, journal = edit_cli
    assert remote.main() == 0
    assert json.loads(result.read_text(encoding="utf-8"))["status"] == "applied-readback"
    assert not journal.exists()
    assert fake.calls.count(EDIT) == 1


@pytest.mark.parametrize("apply", [False, True])
def test_missing_html_never_writes_or_prepares(tmp_path, apply):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    with pytest.raises(MoodleAPIError, match="Explicit html"):
        apply_edit(fake, snap, {"action": "edit-basic", "cmid": 8, "revision": "a"*64},
                   tmp_path, apply=apply)
    assert EDIT not in fake.calls



def test_result_created_during_journal_acquisition_blocks_replay(edit_cli, monkeypatch):
    remote, fake, result, journal = edit_cli
    original = remote.os.open

    def race(path, flags, mode=0o777, *args, **kwargs):
        if path == journal:
            result.write_text("completed by another worker", encoding="utf-8")
        return original(path, flags, mode, *args, **kwargs)

    monkeypatch.setattr(remote.os, "open", race)
    with pytest.raises(MoodleAPIError, match="Result appeared"):
        remote.main()
    assert fake.calls == []
    assert result.read_text(encoding="utf-8") == "completed by another worker"
    assert not journal.exists()


def test_site_change_before_write_is_blocked(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    original = fake.site_info
    calls = 0

    def switched():
        nonlocal calls
        calls += 1
        site = original()
        if calls == 2:
            site["siteurl"] = "https://other.invalid"
        return site

    fake.site_info = switched
    op = {"action": "edit-basic", "cmid": 8, "revision": "a"*64, "html": ""}
    with patch("magic_moodle.remote_courses.inspect_backup", return_value={"profile": "full", "courseid": 3, "site_sha256": SITE}):
        with pytest.raises(MoodleAPIError, match="identity changed before edit"):
            apply_edit(fake, snap, op, tmp_path, apply=True)
    assert EDIT not in fake.calls


@pytest.mark.parametrize("change", ["site", "type", "revision"])
def test_mismatched_readback_never_confirms_write(tmp_path, change):
    import json
    fake = Fake()
    snap = read_snapshot(fake, 3)
    original_call, original_site = fake.call, fake.site_info
    other = "https://other.invalid"

    def site():
        value = original_site()
        if fake.changed and change == "site":
            value["siteurl"] = other
        return value

    def call(name, params):
        result = original_call(name, params)
        if name == READ and fake.changed:
            value = json.loads(result["snapshot"])
            if change == "site":
                value["site_sha256"] = hashlib.sha256(other.encode()).hexdigest()
            elif change == "type":
                value["activities"][0]["type"] = "label"
            else:
                value["activities"][0]["revision"] = None
            result["snapshot"] = json.dumps(value)
        return result

    fake.site_info, fake.call = site, call
    op = {"action": "edit-basic", "cmid": 8, "revision": "a"*64, "html": ""}
    with patch("magic_moodle.remote_courses.inspect_backup", return_value={"profile": "full", "courseid": 3, "site_sha256": SITE}):
        with pytest.raises(MoodleAPIError, match="cannot be reconciled"):
            apply_edit(fake, snap, op, tmp_path, apply=True)
    assert fake.calls.count(EDIT) == 1


@pytest.mark.parametrize("override", [
    {"section": True}, {"section": -1}, {"name": ""}, {"idnumber": "bad"},
    {"type": "quiz"}, {"cmid": 8},
])
def test_invalid_add_basic_rejected_even_in_dry_run(tmp_path, override):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    op = {"action": "add-basic", "section": 1, "type": "page",
          "name": "Nowa strona", "idnumber": "mm-new", "html": "", **override}
    with pytest.raises(MoodleAPIError, match="New material requires"):
        apply_edit(fake, snap, op, tmp_path)
    assert EDIT not in fake.calls


def test_add_basic_conflicting_id_rejected(tmp_path):
    import json
    fake = Fake()
    original = fake.call

    def call(name, params):
        result = original(name, params)
        if name == READ:
            value = json.loads(result["snapshot"])
            value["activities"][0]["idnumber"] = "mm-existing"
            result["snapshot"] = json.dumps(value)
        return result

    fake.call = call
    snap = read_snapshot(fake, 3)
    op = {"action": "add-basic", "section": 1, "type": "page",
          "name": "Nowa strona", "idnumber": "mm-existing", "html": ""}
    with pytest.raises(MoodleAPIError, match="conflicts"):
        apply_edit(fake, snap, op, tmp_path)
    assert EDIT not in fake.calls


def test_chapter_action_on_page_rejected(tmp_path):
    fake = Fake()
    snap = read_snapshot(fake, 3)
    op = {"action": "append-chapter", "cmid": 8, "revision": "a"*64,
          "title": "Rozdział", "html": ""}
    with pytest.raises(MoodleAPIError, match="Book and valid"):
        apply_edit(fake, snap, op, tmp_path)
    assert EDIT not in fake.calls


def test_cli_report_collision_keeps_existing_result_and_pending(edit_cli, monkeypatch):
    remote, fake, result, journal = edit_cli
    original = remote.atomic_write_text

    def collision(path, content, **kwargs):
        result.write_text("other result", encoding="utf-8")
        return original(path, content, **kwargs)

    monkeypatch.setattr(remote, "atomic_write_text", collision)
    with pytest.raises(FileExistsError):
        remote.main()
    assert result.read_text(encoding="utf-8") == "other result"
    assert journal.is_file()
    assert fake.calls.count(EDIT) == 1
    assert not list(result.parent.glob(f".{result.name}.*.tmp"))


def test_exclusive_atomic_write_preserves_symlink_and_target(tmp_path):
    from magic_moodle.io_utils import atomic_write_text

    original = tmp_path / "original"
    original.write_text("unchanged", encoding="utf-8")
    alias = tmp_path / "alias"
    alias.symlink_to(original)
    with pytest.raises(FileExistsError):
        atomic_write_text(alias, "new", replace=False)
    assert alias.is_symlink()
    assert original.read_text(encoding="utf-8") == "unchanged"
    assert not list(tmp_path.glob(".alias.*.tmp"))


@pytest.mark.parametrize("case", ["unordered", "oversized", "wrong-course-type"])
def test_snapshot_rejects_malformed_page(case):
    import json

    class Malformed(Fake):
        def call(self, name, params):
            page = {**SNAP}
            if case == "unordered":
                page["activities"] = [{"cmid": 9}, {"cmid": 8}]
            elif case == "oversized":
                page["activities"] = [{"cmid": i} for i in range(1, 4)]
            else:
                page["courseid"] = 3.0
            return {"snapshot": json.dumps(page)}

    with pytest.raises(MoodleAPIError, match="snapshot|Snapshot"):
        read_snapshot(Malformed(), 3, page_size=2)
