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

def test_real_gift_fragment_offsets(binary):
    import json
    import subprocess
    from magic_moodle.gift import _extract_questions, GiftParseError

    fragments = ["Żółć {=A ~B}", r"prefix \{ {=X {inner} ~Y}", "{=😀}", 
                 "suffix {=A} text", r"{=A\}B ~C}", "} stray {=D}"]
    for fragment in fragments:
        data = fragment.encode()
        result = subprocess.run([str(binary.resolve()), "--gift-block-v1"],
                                input=data, capture_output=True, check=True, timeout=10)
        value = json.loads(result.stdout)
        assert value["abi"] == 1
        opening, closing = value["opening"], value["closing"]
        assert data[opening] == 123 and data[closing] == 125
        question = _extract_questions("::q::" + fragment)[0]
        if question[3] != "__CLOZE__":
            assert data[opening+1:closing].decode().strip() == question[3]
        else:
            assert data[closing+1:].decode().strip()
    for fragment in ("", "no block", "{not closed", r"{escaped\}"):
        with pytest.raises(GiftParseError):
            _extract_questions("::q::" + fragment)
        result = subprocess.run([str(binary.resolve()), "--gift-block-v1"],
                                input=fragment.encode(), capture_output=True, timeout=10)
        assert result.returncode == 6
