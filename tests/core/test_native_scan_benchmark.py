from magic_moodle import native_scan_benchmark as benchmark
import pytest


@pytest.mark.parametrize("size", [1, 7, 31, 1024])
def test_fixture_exact_utf8(size):
    data = benchmark.fixture(size)
    assert len(data) == size
    data.decode("utf-8")


def test_paired_sample_counts(monkeypatch, tmp_path):
    reference = benchmark.scan
    monkeypatch.setattr(benchmark, "scan", lambda data, **kw: reference(data))
    report = benchmark.measure(tmp_path / "fake", 1024, repetitions=3)
    assert report["semantic_match"]
    assert report["p95_small_sample"]
    assert report["rss_comparison"] is None
    assert len(report["variants"]["rust_cli"]["samples_ns"]) == 3


def test_reject_semantic_mismatch(monkeypatch, tmp_path):
    reference = benchmark.scan
    def bad(data, **kw):
        value = reference(data)
        if kw:
            value["newlines"] += 1
        return value
    monkeypatch.setattr(benchmark, "scan", bad)
    with pytest.raises(ValueError, match="semantic mismatch"):
        benchmark.measure(tmp_path / "fake", 1024, repetitions=1)


def test_ffi_samples_and_semantic_gate(monkeypatch, tmp_path):
    reference = benchmark.scan
    monkeypatch.setattr(benchmark, "scan", lambda data, **kw: reference(data))
    report = benchmark.measure(tmp_path / "fake", 1024, repetitions=3, ffi=reference)
    assert set(report["variants"]) == {"python", "rust_cli", "rust_ffi"}
    assert len(report["variants"]["rust_ffi"]["samples_ns"]) == 3
    assert report["ffi_median_speedup"] > 0
    assert report["ffi_p95_ratio"] > 0
    with pytest.raises(ValueError, match="semantic mismatch"):
        benchmark.measure(tmp_path / "fake", 1024, repetitions=1, ffi=lambda data: {})
