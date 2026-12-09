"""Atomic UTF-8 text writes for generated course artifacts."""
from __future__ import annotations

import os
import tempfile
from pathlib import Path


def atomic_write_text(destination: str | Path, content: str, *, replace: bool = True,
                      sync_directory: bool = False) -> Path:
    """Publish fsynced text atomically; optionally refuse an existing destination."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            prefix=f".{path.name}.",
            suffix=".tmp",
            dir=path.parent,
            delete=False,
        ) as stream:
            temporary = Path(stream.name)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        if replace:
            os.replace(temporary, path)
            temporary = None
        else:
            # Same-directory hard link publishes a complete file exclusively.
            # No exists-then-replace race; unsupported filesystems fail closed.
            os.link(temporary, path)
        if sync_directory and os.name == "posix":
            # The rename/link must also reach the containing directory.
            fd = os.open(path.parent, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        return path
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass
