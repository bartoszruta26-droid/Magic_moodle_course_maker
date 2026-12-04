"""Offline, non-destructive comparison of two snapshots from one Moodle course."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .io_utils import atomic_write_text

def _index(snapshot):
    if snapshot.get("inventory_only") is not False or not isinstance(snapshot.get("activities"), list):
        raise ValueError("An editable course snapshot is required.")
    result = {}
    for item in snapshot["activities"]:
        cmid = item.get("cmid")
        if type(cmid) is not int or cmid <= 0 or cmid in result or not isinstance(item.get("revision"), str):
            raise ValueError("Invalid or duplicate activity identity.")
        result[cmid] = item
    return result

def compare_snapshots(before: dict, after: dict) -> dict:
    for key in ("courseid", "site_sha256"):
        if not before.get(key) or before.get(key) != after.get(key):
            raise ValueError("Snapshots belong to different courses or sites.")
    old, new = _index(before), _index(after)
    changed = []
    for cmid in sorted(old.keys() & new.keys()):
        fields = sorted(k for k in old[cmid].keys() | new[cmid].keys()
                        if k != "revision" and old[cmid].get(k) != new[cmid].get(k))
        if fields or old[cmid]["revision"] != new[cmid]["revision"]:
            changed.append({"cmid": cmid, "name": new[cmid].get("name"), "fields": fields,
                            "before_revision": old[cmid]["revision"], "after_revision": new[cmid]["revision"]})
    return {"courseid": before["courseid"], "site_sha256": before["site_sha256"],
            "added": sorted(new.keys() - old.keys()), "removed": sorted(old.keys() - new.keys()),
            "changed": changed, "sections_changed": before.get("sections") != after.get("sections"),
            "writes": 0}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists() or args.output.is_symlink():
        parser.error("Choose a new report path.")
    report = compare_snapshots(*[json.loads(p.read_text(encoding="utf-8")) for p in (args.before, args.after)])
    atomic_write_text(args.output, json.dumps(report, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
