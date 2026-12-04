"""Read existing course content and apply one approved revision-bound edit."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re

from .backup_inspect import inspect_backup
from .io_utils import atomic_write_text
from .moodle_api import MoodleAPIError, MoodleClient, MoodleConfig
from .markdown import render_markdown

READ = "local_magicmoodle_course_snapshot"
EDIT = "local_magicmoodle_edit_course_content"


def read_snapshot(client: MoodleClient, courseid: int, *, page_size: int = 20) -> dict:
    if type(courseid) is not int or courseid <= 1:
        raise MoodleAPIError("Explicit non-site course ID required.")
    site = client.site_info()
    url = site.get("siteurl") or site.get("wwwroot")
    if not isinstance(url, str) or not url:
        raise MoodleAPIError("Missing server identity.")
    functions = {item.get("name") for item in site.get("functions", []) if isinstance(item, dict)}
    expected_site = hashlib.sha256(url.rstrip("/").encode()).hexdigest()
    if READ not in functions:
        if "core_course_get_contents" not in functions:
            raise MoodleAPIError("No authorized course read function.")
        sections = client.call("core_course_get_contents", {"courseid": courseid})
        if not isinstance(sections, list):
            raise MoodleAPIError("Unexpected standard course inventory.")
        return {"courseid": courseid, "site_sha256": expected_site, "inventory_only": True,
                "sections": [{"section": sec.get("section"), "name": sec.get("name"),
                              "modules": [{"cmid": mod.get("id"), "name": mod.get("name"), "type": mod.get("modname")}
                                          for mod in sec.get("modules", [])]} for sec in sections]}
    if type(page_size) is not int or not 1 <= page_size <= 100:
        raise MoodleAPIError("Invalid snapshot page size.")
    cursor = 0
    snapshot = None
    ids = set()
    for _ in range(1000):
        result = client.call(READ, {"courseid": courseid, "aftercmid": cursor, "limit": page_size})
        try:
            page = json.loads(result["snapshot"])
        except (KeyError, TypeError, ValueError) as exc:
            raise MoodleAPIError("Invalid snapshot response.") from exc
        if (not isinstance(page, dict) or type(page.get("courseid")) is not int
                or page["courseid"] != courseid or page.get("site_sha256") != expected_site
                or not isinstance(page.get("activities"), list)):
            raise MoodleAPIError("Course snapshot identity mismatch.")
        activities = page["activities"]
        if len(activities) > page_size:
            raise MoodleAPIError("Snapshot page exceeds requested activity limit.")
        last_id = cursor
        for activity in activities:
            cmid = activity.get("cmid") if isinstance(activity, dict) else None
            if type(cmid) is not int or cmid <= last_id or cmid in ids:
                raise MoodleAPIError("Invalid, unordered or repeated snapshot activity ID.")
            ids.add(cmid)
            last_id = cmid
        if snapshot is None:
            snapshot = {**page, "activities": []}
        elif any(page.get(k) != snapshot.get(k) for k in ("shortname", "fullname", "visible", "sections")):
            raise MoodleAPIError("Course structure changed during snapshot read.")
        snapshot["activities"].extend(activities)
        next_cursor = page.get("next_aftercmid")
        if next_cursor is None:
            snapshot.pop("next_aftercmid", None)
            snapshot["inventory_only"] = False
            return snapshot
        if type(next_cursor) is not int or next_cursor <= cursor or not activities or next_cursor != max(a["cmid"] for a in activities):
            raise MoodleAPIError("Invalid snapshot cursor.")
        cursor = next_cursor
    raise MoodleAPIError("Snapshot page limit exceeded.")


def apply_edit(client: MoodleClient, snapshot: dict, operation: dict, backup: Path, *, apply: bool = False) -> dict:
    courseid = snapshot.get("courseid")
    if snapshot.get("inventory_only") is not False:
        raise MoodleAPIError("Inventory is not an editable snapshot.")
    live = read_snapshot(client, courseid)
    if live.get("inventory_only") or live["site_sha256"] != snapshot.get("site_sha256"):
        raise MoodleAPIError("Snapshot belongs to another site or editable read is unavailable.")
    action = operation.get("action")
    if action not in {"edit-basic", "add-basic", "edit-chapter", "append-chapter"}:
        raise MoodleAPIError("Unsupported operation.")
    if action == "add-basic":
        if (type(operation.get("cmid", 0)) is not int or operation.get("cmid", 0) != 0
                or type(operation.get("section")) is not int or operation["section"] < 0
                or not isinstance(operation.get("name"), str) or not operation["name"].strip()
                or not isinstance(operation.get("idnumber"), str)
                or re.fullmatch(r"mm-[a-zA-Z0-9_-]{1,90}", operation["idnumber"]) is None
                or operation.get("type") not in {"page", "label", "url"}):
            raise MoodleAPIError("New material requires section, type, name and unique mm- idnumber.")
        if any(a.get("idnumber") == operation["idnumber"] or
               (a.get("type") == operation["type"] and a.get("section") == operation["section"]
                and a.get("name") == operation["name"]) for a in live["activities"]):
            raise MoodleAPIError("New material conflicts with an existing activity; read again.")
    if action != "add-basic":
        cmid = operation.get("cmid")
        if (type(cmid) is not int or cmid < 1 or not isinstance(operation.get("revision"), str)
                or re.fullmatch(r"[a-f0-9]{64}", operation["revision"]) is None):
            raise MoodleAPIError("Explicit activity and expected revision are required.")
        prior = [a for a in snapshot["activities"] if a.get("cmid") == cmid]
        now = [a for a in live["activities"] if a.get("cmid") == cmid]
        if (len(prior) != 1 or len(now) != 1 or not prior[0].get("editable")
                or not prior[0].get("revision") or prior[0]["revision"] != now[0].get("revision")
                or operation.get("revision") != prior[0]["revision"]):
            raise MoodleAPIError("Remote content or identity changed; read and review again.")
    # Require explicit content, including an explicit empty string for clearing.
    kind = operation.get("type") if action == "add-basic" else prior[0].get("type")
    if action == "edit-basic" and kind not in {"page", "label", "url"}:
        raise MoodleAPIError("Unsupported editable basic material.")
    if action in {"edit-chapter", "append-chapter"}:
        if kind != "book" or not isinstance(operation.get("title"), str) or not operation["title"].strip() or len(operation["title"].strip()) > 255:
            raise MoodleAPIError("Book and valid chapter title required.")
        if action == "edit-chapter" and (type(operation.get("chapterid")) is not int or operation["chapterid"] < 1
                or not any(c.get("chapterid") == operation["chapterid"] for c in prior[0].get("chapters", []))):
            raise MoodleAPIError("Existing chapter ID required.")
    field = "externalurl" if kind == "url" and action in {"add-basic", "edit-basic"} else "html"
    if not isinstance(operation.get(field), str):
        raise MoodleAPIError(f"Explicit {field} string is required; omitted content cannot clear an activity.")
    if not apply:
        return {"status": "dry-run", "courseid": courseid, "action": action, "writes": 0}
    checked = inspect_backup(backup)
    if (checked["profile"] != "full" or checked.get("courseid") != courseid
            or checked.get("site_sha256") != live["site_sha256"]):
        raise MoodleAPIError("A verified full archive for this course and site is required.")
    site = client.site_info()
    url = site.get("siteurl") or site.get("wwwroot")
    if (not isinstance(url, str) or not url or
            hashlib.sha256(url.rstrip("/").encode()).hexdigest() != live["site_sha256"]):
        raise MoodleAPIError("Server identity changed before edit; do not write.")
    functions = {item.get("name") for item in site.get("functions", []) if isinstance(item, dict)}
    if EDIT not in functions:
        raise MoodleAPIError("Authorized edit function is unavailable.")
    result = client.call(EDIT, {"courseid": courseid, "operation": json.dumps(operation, ensure_ascii=False)})
    fresh = read_snapshot(client, courseid)
    if fresh.get("inventory_only") is not False or fresh.get("site_sha256") != live["site_sha256"]:
        raise MoodleAPIError("Write outcome cannot be reconciled; server identity changed; do not retry automatically.")
    matches = [a for a in fresh.get("activities", []) if isinstance(result, dict) and a.get("cmid") == result.get("cmid")]
    verified = len(matches) == 1
    if verified:
        target = matches[0]
        if action == "add-basic":
            verified = (target.get("type") == kind and
                        isinstance(operation.get("idnumber"), str) and bool(operation["idnumber"].strip()) and
                        target.get("idnumber") == operation["idnumber"])
        else:
            verified = (target.get("type") == kind and result.get("cmid") == operation.get("cmid") and
                        isinstance(target.get("revision"), str) and bool(target["revision"]) and
                        target["revision"] != operation.get("revision"))
        if action in {"edit-chapter", "append-chapter"}:
            verified = verified and any(c.get("chapterid") == result.get("chapterid") and c.get("title") == operation.get("title")
                                        and c.get("html") == operation.get("html", "")
                                        for c in target.get("chapters", []))
            if action == "edit-chapter":
                verified = verified and result.get("chapterid") == operation.get("chapterid")
        elif target.get("type") == "url":
            verified = verified and target.get("externalurl") == operation.get("externalurl")
        elif target.get("type") in {"page", "label"}:
            verified = verified and target.get("html") == operation.get("html", "")
        else:
            verified = False
    if not verified:
        raise MoodleAPIError("Write outcome cannot be reconciled; do not retry automatically.")
    return {"status": "applied-readback", "result": result, "snapshot": fresh}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    read = sub.add_parser("read")
    read.add_argument("courseid", type=int)
    read.add_argument("destination", type=Path)
    edit = sub.add_parser("edit")
    edit.add_argument("snapshot", type=Path)
    edit.add_argument("operation", type=Path)
    edit.add_argument("--markdown", type=Path)
    edit.add_argument("--backup", required=True, type=Path)
    edit.add_argument("--apply", action="store_true")
    edit.add_argument("--result", required=True, type=Path)
    args = parser.parse_args()
    client = MoodleClient(MoodleConfig.from_env())
    target = args.destination if args.command == "read" else args.result
    if target.exists() or target.is_symlink():
        parser.error("Choose a new private result path.")
    if args.command == "edit":
        journal = target.with_name(target.name + ".pending")
        if journal.exists() or journal.is_symlink():
            raise MoodleAPIError("Pending edit requires manual reconciliation; do not retry automatically.")
    if args.command == "read":
        result = read_snapshot(client, args.courseid)
    else:
        snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
        operation = json.loads(args.operation.read_text(encoding="utf-8"))
        if args.markdown:
            operation["html"] = render_markdown(args.markdown.read_text(encoding="utf-8"))
        if args.apply:
            # Persist the intent before a remote write. Never silently retry a lost response.
            try:
                fd = os.open(journal, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            except FileExistsError as exc:
                raise MoodleAPIError("Pending edit requires manual reconciliation; do not retry automatically.") from exc
            # Another process can finish and remove its journal after our
            # first result-path check but before we acquire this journal.
            # Recheck under exclusive ownership before any remote mutation.
            if target.exists() or target.is_symlink():
                os.close(fd)
                journal.unlink()
                raise MoodleAPIError("Result appeared before edit; do not replay the operation.")
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump({"courseid": snapshot.get("courseid"), "site_sha256": snapshot.get("site_sha256"),
                           "operation_sha256": hashlib.sha256(json.dumps(operation, sort_keys=True).encode()).hexdigest(),
                           "status": "outcome_unknown_until_readback"}, stream)
                stream.flush()
                os.fsync(stream.fileno())
        result = apply_edit(client, snapshot, operation, args.backup, apply=args.apply)
    atomic_write_text(target, json.dumps(result, ensure_ascii=False, indent=2), replace=False)
    if args.command == "edit" and args.apply:
        journal.unlink()
    print("Saved private result:", target)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
