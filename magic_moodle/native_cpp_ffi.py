"""Opt-in ctypes adapter for the experimental C++/ASM scanner."""
from __future__ import annotations

import ctypes
from pathlib import Path

MAX_BYTES = 16 * 1024 * 1024


class CppFFIScan:
    def __init__(self, library: Path, *, asm: bool = False):
        if type(asm) is not bool:
            raise TypeError("Expected boolean ASM selection.")
        self._asm = asm
        path = Path(library).resolve(strict=True)
        if not path.is_file():
            raise ValueError("Expected regular shared library.")
        self._lib = ctypes.CDLL(str(path))
        abi = self._lib.mm_cpp_scan_abi_version
        abi.argtypes = []
        abi.restype = ctypes.c_uint32
        if abi() != 1:
            raise ValueError("Unsupported C++ scanner ABI.")
        available = self._lib.mm_cpp_scan_asm_available
        available.argtypes = []
        available.restype = ctypes.c_int32
        capability = available()
        if capability not in (0, 1):
            raise ValueError("Invalid ASM capability receipt.")
        if asm and capability != 1:
            raise ValueError("ASM unavailable.")
        self._scan = self._lib.mm_cpp_scan_v1
        self._scan.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_int32]
        self._scan.restype = ctypes.c_int64

    def __call__(self, data: bytes):
        if not isinstance(data, bytes):
            raise TypeError("Expected bytes.")
        if len(data) > MAX_BYTES:
            return ("too_large", None)
        count = self._scan(data, len(data), int(self._asm))
        if count == -5:
            return ("invalid_utf8", None)
        if not 0 <= count <= len(data):
            raise ValueError("C++ scanner ABI mismatch.")
        return ("ok", {"abi": 1, "bytes": len(data), "newlines": count})
