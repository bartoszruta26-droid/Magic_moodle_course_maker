from pathlib import Path
import os
import sys
import subprocess

import pytest

from magic_moodle import native_scan
from magic_moodle.native_scan import MAX_BYTES, NativeScanError, ScanError, scan


def test_reference_and_auto_are_identical():
    data = "Żółć\r\n😀\n".encode()
    assert scan(data) == scan(data, backend="auto")
    assert scan(data) == {"abi": 1, "bytes": len(data), "newlines": 2}


@pytest.mark.parametrize("data", [b"\xff", b"\xc0\x80", b"\xed\xa0\x80", b"\xe2\x82"])
def test_invalid_utf8(data):
    with pytest.raises(ScanError, match="invalid_utf8"):
        scan(data)


def test_limits_and_explicit_failure(tmp_path):
    with pytest.raises(ScanError, match="too_large"):
        scan(b"x" * (MAX_BYTES + 1))
    with pytest.raises(NativeScanError, match="unavailable"):
        scan(b"", backend="rust", executable=tmp_path / "missing")
    with pytest.raises(ValueError):
        scan(b"", backend="unknown")


@pytest.mark.parametrize("output", [
    b'{"abi":1,"bytes":3,"newlines":1}',
    b'{"abi":1,"bytes":3,"newlines":true}',
    b'{"abi":1,"abi":1,"bytes":3,"newlines":1}',
    b'{"abi":2,"bytes":3,"newlines":1}',
    b'{"abi":1,"bytes":4,"newlines":1}',
    b'{"abi":1,"bytes":3,"newlines":4}',
    b'not-json',
])
def test_adapter_contract(tmp_path, monkeypatch, output):
    binary = tmp_path / "mm-scan"
    binary.touch()
    def run(args, **kw):
        assert args == [str(binary.resolve()), "--scan-v1"]
        assert kw["input"] == b"a\nb"
        return subprocess.CompletedProcess(args, 0, output, b"")
    monkeypatch.setattr(native_scan, "_run_scan_process", run)
    if output == b'{"abi":1,"bytes":3,"newlines":1}':
        assert scan(b"a\nb", backend="rust", executable=binary) == scan(b"a\nb")
    else:
        with pytest.raises(NativeScanError):
            scan(b"a\nb", backend="rust", executable=binary)


def test_timeout_never_silently_falls_back(tmp_path, monkeypatch):
    binary = tmp_path / "mm-scan"
    binary.touch()
    def run(*args, **kwargs):
        raise subprocess.TimeoutExpired(args[0], 1)
    monkeypatch.setattr(native_scan, "_run_scan_process", run)
    with pytest.raises(NativeScanError, match="timed out"):
        scan(b"x", backend="rust", executable=binary)


@pytest.mark.parametrize("timeout", [True, False, None, "1", float("nan"), float("inf"), 0, 61])
def test_invalid_timeout_is_rejected_before_process(tmp_path, monkeypatch, timeout):
    binary = tmp_path / "mm-scan"
    binary.touch()
    def unexpected(*args, **kwargs):
        pytest.fail("Invalid timeout must not launch a process")
    monkeypatch.setattr(native_scan, "_run_scan_process", unexpected)
    with pytest.raises(ValueError, match="Invalid process timeout"):
        scan(b"x", backend="rust", executable=binary, timeout=timeout)


@pytest.mark.parametrize("code,out,err,expected", [
    (4, b"", b"too_large\n", ScanError),
    (5, b"", b"invalid_utf8\n", ScanError),
    (4, b"", b"invalid_utf8\n", NativeScanError),
    (5, b"unexpected", b"invalid_utf8\n", NativeScanError),
    (5, b"", b"", NativeScanError),
    (0, b'{"abi":1,"bytes":3,"newlines":1}', b"warning", NativeScanError),
    (0, b'{"abi":1,"bytes":3,"newlines":1}', b" " * 1025, NativeScanError),
])
def test_native_scan_receipt_errors(tmp_path, monkeypatch, code, out, err, expected):
    binary = tmp_path / "mm-scan"
    binary.touch()
    monkeypatch.setattr(native_scan, "_run_scan_process",
                        lambda *a, **k: subprocess.CompletedProcess(a[0], code, out, err))
    with pytest.raises(expected):
        scan(b"a\nb", backend="rust", executable=binary)


@pytest.mark.skipif(os.name != "posix", reason="POSIX bounded pipe transport")
@pytest.mark.parametrize("stream", ["stdout", "stderr"])
def test_real_process_rejects_excess_output(stream):
    code = "import sys; sys." + stream + ".buffer.write(b'x' * 1000000)"
    with pytest.raises(NativeScanError, match="response size"):
        native_scan._run_scan_process([sys.executable, "-c", code], input=b"", timeout=5)


@pytest.mark.skipif(os.name != "posix", reason="POSIX bounded pipe transport")
def test_real_process_drains_both_streams_with_full_input():
    code = ("import sys; data = sys.stdin.buffer.read(); "
            "sys.stdout.buffer.write(str(len(data)).encode()); "
            "sys.stderr.buffer.write(b'x' * 1024)")
    result = native_scan._run_scan_process([sys.executable, "-c", code],
                                          input=b"x" * (1024 * 1024), timeout=5)
    assert result.returncode == 0
    assert result.stdout == b"1048576"
    assert result.stderr == b"x" * 1024


@pytest.mark.skipif(os.name != "posix", reason="POSIX bounded pipe transport")
def test_real_process_timeout():
    with pytest.raises(subprocess.TimeoutExpired):
        native_scan._run_scan_process(
            [sys.executable, "-c", "import time; time.sleep(10)"], input=b"", timeout=0.2)
