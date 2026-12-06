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


def test_native_success_receipt_rejects_duplicate_keys_and_stderr(tmp_path, monkeypatch):
    import subprocess
    import pytest
    from magic_moodle.native_scan_experiment import native_scan
    binary = tmp_path / "scan"
    binary.touch()
    for output, stderr in [
        (b'{"abi":1,"abi":1,"bytes":1,"newlines":0}', b""),
        (b'{"abi":1,"bytes":1,"newlines":0}', b"unexpected"),
        (b" " * 1025, b""),
    ]:
        monkeypatch.setattr(subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, 0, output, stderr))
        with pytest.raises(ValueError):
            native_scan(binary, b"x")


def test_reference_backend_cannot_be_overridden():
    with pytest.raises(ValueError, match="Reference backend"):
        measure({"python": python_scan}, 1024)


def test_multiple_ffi_variants_have_paired_samples():
    row = measure({"cpp_ffi": python_scan, "asm_ffi": python_scan}, 1024)
    assert set(row["timings"]) == {"python", "cpp_ffi", "asm_ffi"}
    assert all(len(value["samples_ns"]) == 30 for value in row["timings"].values())
