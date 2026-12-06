import os
from pathlib import Path

import pytest

from magic_moodle.native_scan import MAX_BYTES, NativeScanError, ScanError, reference_scan
from magic_moodle.native_scan_ffi import RustFFIScan


def test_missing_library(tmp_path):
    with pytest.raises(NativeScanError, match="unavailable"):
        RustFFIScan(tmp_path / "missing.so")


def test_real_ffi():
    path = os.environ.get("MM_RUST_FFI")
    if not path:
        pytest.skip("Explicit experimental shared library not provided.")
    scan = RustFFIScan(Path(path))
    for data in (b"", b"\x00\n", "Żółć😀\r\n".encode(), b"\n" * MAX_BYTES):
        assert scan(data) == reference_scan(data)
    for data in (b"\xff", b"\xc0\x80", b"\xed\xa0\x80", b"\xe2\x82"):
        with pytest.raises(ScanError, match="invalid_utf8"):
            scan(data)
    with pytest.raises(ScanError, match="too_large"):
        scan(b"x" * (MAX_BYTES + 1))
    with pytest.raises(TypeError):
        scan("not bytes")
