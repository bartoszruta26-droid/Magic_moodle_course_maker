"""Offline content-addressed attachment synchronization plan."""
from __future__ import annotations
from pathlib import Path
import re
import argparse
import json
from .io_utils import atomic_write_text
from .media_inventory import inventory, verify_local_file

def plan_media(snapshot: dict, cache: Path) -> dict:
    if type(snapshot.get("courseid")) is not int or snapshot["courseid"] <= 1:
        raise ValueError("Invalid course ID.")
    if not isinstance(snapshot.get("site_sha256"), str) or not re.fullmatch(r"[a-f0-9]{64}", snapshot["site_sha256"]):
        raise ValueError("Invalid site identity.")
    if cache.is_symlink() or not cache.is_dir():
        raise ValueError("Expected an existing private cache directory.")
    grouped = {}
    seen = set()
    for entry in inventory(snapshot):
        digest, size = entry["sha1"], entry["bytes"]
        if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{40}", digest) or type(size) is not int or size < 0:
            raise ValueError("Invalid attachment metadata.")
        identity = tuple(entry[k] for k in ("cmid", "chapterid", "filepath", "filename"))
        if identity in seen:
            raise ValueError("Duplicate attachment identity.")
        seen.add(identity)
        group = grouped.setdefault(digest, {"sha1": digest, "bytes": size, "references": []})
        if group["bytes"] != size:
            raise ValueError("Conflicting sizes for the same content hash.")
        group["references"].append(entry)
    result = []
    for digest, group in sorted(grouped.items()):
        # Use only a validated hash as a local filename; never remote path components.
        path = cache / digest
        if path.is_symlink():
            state = "conflict"
        elif not path.exists():
            state = "missing"
        elif path.is_file() and verify_local_file(path, group)["matches"]:
            state = "verified"
        else:
            state = "conflict"
        result.append({**group, "cache_name": digest, "status": state})
    return {"courseid": snapshot["courseid"], "site_sha256": snapshot["site_sha256"],
            "files": result, "missing_bytes": sum(f["bytes"] for f in result if f["status"] == "missing"),
            "remote_writes": 0}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("cache", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    if args.report.exists() or args.report.is_symlink():
        parser.error("Choose a new report path.")
    report = plan_media(json.loads(args.snapshot.read_text(encoding="utf-8")), args.cache)
    atomic_write_text(args.report, json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if all(f["status"] != "conflict" for f in report["files"]) else 1

if __name__ == "__main__":
    raise SystemExit(main())
