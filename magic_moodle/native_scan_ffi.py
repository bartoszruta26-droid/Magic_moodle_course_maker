"""Explicit experimental Rust FFI adapter, never selected automatically."""
from __future__ import annotations

import ctypes
from pathlib import Path

from .native_scan import MAX_BYTES, ScanError, NativeScanError


class RustFFIScan:
    """Load an operator-trusted library once; calls run inside Python's process."""

    def __init__(self, library: Path):
        try:
            path = Path(library).resolve(strict=True)
            if not path.is_file():
                raise OSError("Not a regular file.")
            self._library = ctypes.CDLL(str(path))
            abi = self._library.mm_scan_abi_version
            abi.argtypes = []
            abi.restype = ctypes.c_uint32
            if abi() != 1:
                raise NativeScanError("Unsupported Rust FFI ABI.")
            self._scan = self._library.mm_scan_v1
            self._scan.argtypes = [ctypes.c_char_p, ctypes.c_size_t]
            self._scan.restype = ctypes.c_int64
        except (OSError, AttributeError) as exc:
            raise NativeScanError("Rust FFI library unavailable.") from exc

    def __call__(self, data: bytes) -> dict[str, int]:
        if not isinstance(data, bytes):
            raise TypeError("Expected bytes.")
        if len(data) > MAX_BYTES:
            raise ScanError("too_large")
        count = self._scan(data, len(data))
        if count == -5:
            raise ScanError("invalid_utf8")
        if not 0 <= count <= len(data):
            raise NativeScanError("Rust FFI contract mismatch.")
        return {"abi": 1, "bytes": len(data), "newlines": count}
