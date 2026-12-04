"""Compare attachment metadata without downloading or deleting course materials."""
from __future__ import annotations
from pathlib import Path
import hashlib
import re

def verify_local_file(path: Path, expected: dict) -> dict:
    size, digest = expected.get("bytes"), expected.get("sha1")
    if type(size) is not int or size < 0 or not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{40}", digest):
        raise ValueError("Invalid expected file metadata.")
    if path.is_symlink() or not path.is_file():
        raise ValueError("Expected a regular local file, not a symlink.")
    sha1, sha256 = hashlib.sha1(), hashlib.sha256()
    count = 0
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            count += len(chunk)
            sha1.update(chunk)
            sha256.update(chunk)
    return {"bytes": count, "sha1": sha1.hexdigest(), "sha256": sha256.hexdigest(),
            "matches": count == size and sha1.hexdigest() == digest}

def inventory(snapshot: dict) -> list:
    if snapshot.get("inventory_only") is not False:
        raise ValueError("Editable snapshot required.")
    files = []
    for activity in snapshot["activities"]:
        for chapter in [activity, *activity.get("chapters", [])]:
            for entry in chapter.get("files", []):
                files.append({"cmid": activity["cmid"], "chapterid": chapter.get("chapterid"),
                              **{k: entry.get(k) for k in ("filename", "filepath", "bytes", "sha1")}})
    return files
