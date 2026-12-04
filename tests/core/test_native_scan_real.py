"""Run against the actual compiled executable when explicitly provided by CI."""
import os
from pathlib import Path
import random

import pytest

from magic_moodle.native_scan import MAX_BYTES, ScanError, scan


@pytest.fixture
def binary():
    value = os.environ.get("MM_RUST_SCAN")
    if not value:
        pytest.skip("No explicitly configured Rust test executable")
    path = Path(value)
    assert path.is_file(), "Configured Rust test executable missing"
    return path


def test_real_differential(binary):
    rng = random.Random(20261204)
    alphabet = "abcŻółć😀\n\r\x00{}\\"
    valid = [b"", b"\n" * MAX_BYTES, "::Żółć:: {=A ~B}".encode()]
    valid += ["".join(rng.choices(alphabet, k=n)).encode() for n in range(128)]
    for data in valid:
        assert scan(data, backend="rust", executable=binary) == scan(data)
    for data in [b"\xff", b"\xc0\x80", b"\xed\xa0\x80", b"\xe2\x82",
                 b"x" * (MAX_BYTES + 1)]:
        with pytest.raises(ScanError) as ref:
            scan(data)
        with pytest.raises(ScanError) as native:
            scan(data, backend="rust", executable=binary)
        assert str(ref.value) == str(native.value)
