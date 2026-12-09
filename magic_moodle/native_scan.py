"""Explicit experimental scan adapter. Never changes the production GIFT parser."""
from __future__ import annotations

import json
import os
import selectors
import signal
import tempfile
import time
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


def _run_scan_process(args, *, input, timeout, capture_output=True, check=False):
    """Bound captured output on POSIX; retain legacy Windows compatibility.

    A temporary input file avoids blocking on stdin while the two output
    pipes are drained. Each stream has a strict 1024-byte limit. This is
    resource control for a trusted executable, not a sandbox.
    """
    if os.name != "posix":
        return subprocess.run(args, input=input, timeout=timeout,
                              capture_output=capture_output, check=check)
    deadline = time.monotonic() + timeout
    with tempfile.TemporaryFile() as source:
        source.write(input)
        source.seek(0)
        with subprocess.Popen(args, stdin=source, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, start_new_session=True) as process:
            buffers = {"stdout": bytearray(), "stderr": bytearray()}
            try:
                with selectors.DefaultSelector() as selector:
                    selector.register(process.stdout, selectors.EVENT_READ, "stdout")
                    selector.register(process.stderr, selectors.EVENT_READ, "stderr")
                    while selector.get_map():
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            raise subprocess.TimeoutExpired(args, timeout)
                        for key, _ in selector.select(remaining):
                            buf = buffers[key.data]
                            block = os.read(key.fd, 1025 - len(buf))
                            if not block:
                                selector.unregister(key.fileobj)
                                continue
                            buf.extend(block)
                            if len(buf) > 1024:
                                raise NativeScanError("Unexpected Rust scan response size.")
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(args, timeout)
                code = process.wait(timeout=remaining)
                return subprocess.CompletedProcess(args, code, bytes(buffers["stdout"]),
                                                   bytes(buffers["stderr"]))
            except BaseException:
                # The child has its own process group. Terminate it even if
                # its leader exited but a descendant kept an output pipe open.
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()
                raise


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
        result = _run_scan_process([str(executable.resolve()), "--scan-v1"],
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
