import pytest
from magic_moodle.native_scan_experiment import MAX_BYTES, compare, python_scan, measure


def test_reference_contract():
    data = "Żółć😀\n".encode()
    assert python_scan(data) == ("ok", {"abi": 1, "bytes": len(data), "newlines": 1})
    assert python_scan(b"\xff") == ("invalid_utf8", None)
    assert python_scan(b"a" * (MAX_BYTES + 1)) == ("too_large", None)


def test_differential_checks_detect_semantic_mismatch():
    assert compare({"reference": python_scan}) >= 100
    with pytest.raises(ValueError, match="semantic mismatch"):
        compare({"bad": lambda data: ("invalid_utf8", None)})


def test_paired_measurement_has_same_result():
    row = measure({"reference": python_scan}, 1024)
    assert row["input_bytes"] == 1024
    assert row["paired_repetitions"] == 30
    assert set(row["timings"]) == {"python", "reference"}
