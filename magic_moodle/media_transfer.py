"""Read authorized Moodle attachments in bounded chunks; never mutate the server."""
from __future__ import annotations

import base64
import hashlib
import re
from .moodle_api import MoodleAPIError
from .media_inventory import inventory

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
