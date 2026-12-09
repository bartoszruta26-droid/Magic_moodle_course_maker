"""Shared provenance and exclusive publication for native experiment reports."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path


def binary_digest(path: Path) -> str:
    """Hash a regular file in bounded chunks."""
    path = Path(path).resolve(strict=True)
    if not path.is_file():
        raise ValueError("Expected a regular native artifact.")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def publish_report(path: Path, report: dict) -> None:
    """Publish a complete report exclusively; never replace existing evidence."""
    path = Path(path)
    body = json.dumps(report, indent=2, allow_nan=False) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="",
                                         dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
