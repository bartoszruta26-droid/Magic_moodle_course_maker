"""Explicit experimental scan adapter. Never changes the production GIFT parser."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess

MAX_BYTES = 16 * 1024 * 1024


class ScanError(ValueError):
    """Invalid input to the scan contract."""


class NativeScanError(RuntimeError):
    """Unavailable or invalid experimental native executable."""


def reference_scan(data: bytes) -> dict[str, int]:
    if not isinstance(data, bytes):
        raise TypeError("Expected bytes.")
    if len(data) > MAX_BYTES:
        raise ScanError("too_large")
    try:
        data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ScanError("invalid_utf8") from exc
    return {"abi": 1, "bytes": len(data), "newlines": data.count(b"\n")}


def scan(data: bytes, *, backend: str = "python", executable: Path | None = None,
         timeout: float = 10.0) -> dict[str, int]:
    """Run a bounded, explicitly selected kernel, not an automatic migration.

    auto intentionally uses the reference until independent acceptance.
    rust is an opt-in experimental process using an operator-chosen binary.
    """
    if backend not in ("python", "auto", "rust"):
        raise ValueError("Unsupported scan backend.")
    if backend in ("python", "auto"):
        return reference_scan(data)
    if not isinstance(data, bytes):
        raise TypeError("Expected bytes.")
    if len(data) > MAX_BYTES:
        raise ScanError("too_large")
    if executable is None or not executable.is_file():
        raise NativeScanError("Rust executable unavailable.")
    if type(timeout) not in (int, float) or not 0 < timeout <= 60:
        raise ValueError("Invalid process timeout.")
    try:
        result = subprocess.run([str(executable.resolve()), "--scan-v1"],
                                input=data, capture_output=True, timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise NativeScanError("Rust scan process unavailable or timed out.") from exc
    if len(result.stdout) > 1024 or len(result.stderr) > 1024:
        raise NativeScanError("Unexpected Rust scan response size.")
    if result.returncode in (4, 5):
        expected = b"too_large" if result.returncode == 4 else b"invalid_utf8"
        if result.stdout.strip() or result.stderr.strip() != expected:
            raise NativeScanError("Malformed Rust scan error receipt.")
        raise ScanError(expected.decode("ascii"))
    if result.returncode != 0:
        raise NativeScanError("Rust scan failed.")
    if result.stderr.strip():
        raise NativeScanError("Malformed Rust scan success receipt.")
    try:
        def unique_object(pairs):
            obj = {}
            for key, value in pairs:
                if key in obj:
                    raise ValueError("Duplicate response key.")
                obj[key] = value
            return obj
        value = json.loads(result.stdout, object_pairs_hook=unique_object)
    except (UnicodeError, ValueError) as exc:
        raise NativeScanError("Invalid Rust scan response.") from exc
    if (not isinstance(value, dict) or set(value) != {"abi", "bytes", "newlines"}
            or any(type(v) is not int for v in value.values())
            or value["abi"] != 1 or value["bytes"] != len(data)
            or not 0 <= value["newlines"] <= len(data)):
        raise NativeScanError("Rust scan contract mismatch.")
    return value
