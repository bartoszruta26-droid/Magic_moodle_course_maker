"""Validated media provenance manifest, independent of provider or Moodle writes."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
import re

SHA256 = re.compile(r"[a-f0-9]{64}")
SHA = re.compile(r"[a-f0-9]{40}")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")
MIME = re.compile(r"(image|audio|video|application|text)/[A-Za-z0-9][A-Za-z0-9.+-]{0,127}")
REVIEW = {"pending", "approved", "rejected"}
MAX_BYTES = 512 * 1024 * 1024


def _text(value, label, limit=1024):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError("Invalid " + label)
    return value


def _relative(value):
    value = _text(value, "media path", 512)
    parts = value.split("/")
    if "\\" in value or "\x00" in value or any(p in {"", ".", ".."} for p in parts) or ":" in parts[0]:
        raise ValueError("Unsafe media path.")
    path = PurePosixPath(value)
    if path.is_absolute():
        raise ValueError("Absolute media path.")
    return path


def validate(manifest):
    if not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int or manifest["schema_version"] != 1:
        raise ValueError("Invalid media manifest schema.")
    rows = manifest.get("entries")
    if not isinstance(rows, list) or len(rows) > 10000:
        raise ValueError("Invalid media entry list.")
    ids, paths, errors = set(), set(), []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Media entry must be an object.")
        key = _text(row.get("id"), "stable ID", 128)
        if ID.fullmatch(key) is None or key in ids:
            raise ValueError("Invalid or duplicate media ID.")
        ids.add(key)
        path = _relative(row.get("path")).as_posix()
        if path.casefold() in paths:
            raise ValueError("Duplicate or case-colliding media path.")
        paths.add(path.casefold())
        _text(row.get("topic"), "topic", 128)
        _text(row.get("provider"), "provider", 256)
        if not isinstance(row.get("source_sha"), str) or SHA.fullmatch(row["source_sha"]) is None:
            raise ValueError("Invalid source SHA.")
        if not isinstance(row.get("sha256"), str) or SHA256.fullmatch(row["sha256"]) is None:
            raise ValueError("Invalid media SHA-256.")
        size = row.get("bytes")
        if type(size) is not int or not 1 <= size <= MAX_BYTES:
            raise ValueError("Invalid media size.")
        mime = row.get("mime")
        if not isinstance(mime, str) or MIME.fullmatch(mime) is None:
            raise ValueError("Invalid declared MIME.")
        license_value = _text(row.get("license"), "license", 512)
        review = row.get("review")
        if not isinstance(review, dict) or review.get("status") not in REVIEW:
            raise ValueError("Invalid review status.")
        status = review["status"]
        if status != "approved":
            errors.append({"id": key, "reason": "review_" + status})
        else:
            _text(review.get("evidence"), "review evidence", 2048)
        if license_value.casefold() in {"unknown", "none", "pending"}:
            errors.append({"id": key, "reason": "rights_unconfirmed"})
        if row.get("rights_verified") is not True:
            errors.append({"id": key, "reason": "rights_not_verified"})
        if mime.startswith("image/") and not str(row.get("alt", "") or "").strip():
            errors.append({"id": key, "reason": "missing_alt"})
        if mime.startswith(("audio/", "video/")) and not str(row.get("transcript", "") or "").strip():
            errors.append({"id": key, "reason": "missing_transcript_or_captions"})
    return {"entries": len(rows), "review_blockers": errors,
            "publication_ready": False, "reason": "metadata_validation_only"}


def verify_file(root, row):
    root = Path(root).resolve()
    relative = _relative(row["path"])
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("Symlink media path.")
    if not current.is_file() or not current.resolve().is_relative_to(root):
        raise ValueError("Missing or unsafe media file.")
    expected = row["bytes"]
    if current.stat().st_size != expected:
        raise ValueError("Media size differs from manifest.")
    digest = hashlib.sha256()
    count = 0
    with current.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            count += len(chunk)
            if count > expected:
                raise ValueError("Media size changed during read.")
            digest.update(chunk)
    if count != expected or digest.hexdigest() != row["sha256"]:
        raise ValueError("Media hash differs from manifest.")
    return {"id": row["id"], "bytes": count, "sha256": digest.hexdigest()}


def verify_manifest(root, manifest):
    result = validate(manifest)
    result["verified_files"] = [verify_file(root, row) for row in manifest["entries"]]
    result["reason"] = "metadata_and_bytes_verified_not_published"
    return result
