"""Read authorized Moodle attachments in bounded chunks; never mutate the server."""
from __future__ import annotations

import argparse
import base64
import hashlib
import re
import os
import json
from pathlib import Path
from .moodle_api import MoodleAPIError, MoodleClient, MoodleConfig
from .media_inventory import inventory, verify_local_file

READ = "local_magicmoodle_read_media_chunk"
MAX_CHUNK = 512 * 1024

def select_attachment(client, snapshot: dict, *, cmid: int, chapterid: int, filepath: str, filename: str) -> dict:
    site = client.site_info()
    url = site.get("siteurl") or site.get("wwwroot")
    if not isinstance(url, str) or hashlib.sha256(url.rstrip("/").encode()).hexdigest() != snapshot.get("site_sha256"):
        raise MoodleAPIError("Snapshot belongs to another Moodle site.")
    if READ not in {f.get("name") for f in site.get("functions", []) if isinstance(f, dict)}:
        raise MoodleAPIError("Authorized attachment read endpoint unavailable.")
    courseid = snapshot.get("courseid")
    if type(courseid) is not int or courseid <= 1:
        raise MoodleAPIError("Invalid course identity.")
    matches = [f for f in inventory(snapshot) if f["cmid"] == cmid and (f["chapterid"] or 0) == chapterid
               and f["filepath"] == filepath and f["filename"] == filename]
    if len(matches) != 1:
        raise MoodleAPIError("Attachment identity missing or ambiguous.")
    expected = matches[0]
    if type(expected["bytes"]) is not int or expected["bytes"] < 0 or not isinstance(expected["sha1"], str) or not re.fullmatch(r"[a-f0-9]{40}", expected["sha1"]):
        raise MoodleAPIError("Invalid attachment metadata.")
    return {**expected, "courseid": courseid, "chapterid": chapterid, "site_sha256": snapshot["site_sha256"]}

def read_chunk(client, expected: dict, offset: int, chunk_size: int = MAX_CHUNK) -> bytes:
    if type(offset) is not int or not 0 <= offset <= expected["bytes"] or type(chunk_size) is not int or not 1 <= chunk_size <= MAX_CHUNK:
        raise MoodleAPIError("Invalid attachment range.")
    params = {k: expected[k] for k in ("courseid", "cmid", "chapterid", "filepath", "filename", "sha1")}
    result = client.call(READ, {**params, "offset": offset, "length": chunk_size})
    if not isinstance(result, dict) or result.get("sha1") != expected["sha1"] or result.get("total") != expected["bytes"] or result.get("offset") != offset:
        raise MoodleAPIError("Attachment identity changed during transfer.")
    try:
        data = base64.b64decode(result["data"], validate=True)
    except (KeyError, TypeError, ValueError) as exc:
        raise MoodleAPIError("Invalid attachment chunk encoding.") from exc
    if len(data) != min(chunk_size, expected["bytes"] - offset) or result.get("eof") not in (True, False, 0, 1) or bool(result["eof"]) != (offset + len(data) == expected["bytes"]):
        raise MoodleAPIError("Incomplete or inconsistent attachment chunk.")
    return data

def download_attachment(client, expected: dict, destination: Path, *, resume: bool = False, chunk_size: int = MAX_CHUNK) -> dict:
    """Keep partial bytes private and publish only after whole-file hash validation."""
    if not destination.parent.is_dir() or destination.exists() or destination.is_symlink():
        raise ValueError("Choose a new file in an existing private directory.")
    part = destination.with_name(destination.name + ".part")
    journal = destination.with_name(destination.name + ".part.json")
    lock = destination.with_name(destination.name + ".lock")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(lock, flags, 0o600)
    os.close(fd)
    try:
        if resume:
            if journal.is_symlink() or part.is_symlink() or not part.is_file() or not journal.is_file():
                raise ValueError("No matching private partial transfer.")
            if journal.stat().st_size > 16384 or json.loads(journal.read_text(encoding="utf-8")) != expected:
                raise ValueError("Partial transfer identity mismatch.")
        else:
            if part.exists() or part.is_symlink() or journal.exists() or journal.is_symlink():
                raise ValueError("Partial transfer already exists; explicitly resume.")
            with os.fdopen(os.open(journal, flags, 0o600), "w", encoding="utf-8") as stream:
                json.dump(expected, stream)
                stream.flush()
                os.fsync(stream.fileno())
            os.close(os.open(part, flags, 0o600))
        offset = part.stat().st_size
        if offset > expected["bytes"]:
            raise ValueError("Partial transfer larger than expected file.")
        with part.open("ab") as stream:
            # Empty files still require an authorized server response.
            if expected["bytes"] == 0:
                read_chunk(client, expected, 0, chunk_size)
            while offset < expected["bytes"]:
                data = read_chunk(client, expected, offset, chunk_size)
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
                offset += len(data)
        receipt = verify_local_file(part, expected)
        if not receipt["matches"]:
            raise MoodleAPIError("Complete attachment hash mismatch; partial file retained for review.")
        os.link(part, destination)  # Atomic no-overwrite publication on the same filesystem.
        part.unlink()
        journal.unlink()
        return {**receipt, "status": "verified", "remote_writes": 0}
    finally:
        lock.unlink()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--cmid", required=True, type=int)
    parser.add_argument("--chapterid", type=int, default=0)
    parser.add_argument("--filepath", default="/")
    parser.add_argument("--filename", required=True)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    client = MoodleClient(MoodleConfig.from_env())
    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
    expected = select_attachment(client, snapshot, cmid=args.cmid, chapterid=args.chapterid,
                                 filepath=args.filepath, filename=args.filename)
    result = download_attachment(client, expected, args.destination, resume=args.resume)
    print(json.dumps(result, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
