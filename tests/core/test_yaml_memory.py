import sys
import pytest
import yaml

from magic_moodle.yaml_memory import measure, worker


@pytest.mark.skipif(sys.platform not in {"linux", "darwin"}, reason="ru_maxrss units supported on Linux and macOS")
def test_worker_measures_peak_and_safe_result(tmp_path):
    path = tmp_path / "sample.yaml"
    path.write_text("a: Żółć", encoding="utf-8")
    result = worker(path, "SafeLoader")
    assert result["peak_rss_bytes"] >= result["preparse_peak_rss_bytes"] > 0
    assert result["peak_growth_bytes"] >= 0
    assert len(result["result_sha256"]) == 64
    with pytest.raises(ValueError):
        worker(path, "UnsafeLoader")


@pytest.mark.skipif(sys.platform not in {"linux", "darwin"} or not hasattr(yaml, "CSafeLoader"),
                    reason="requires native safe loader and known RSS units")
def test_fresh_process_comparison():
    result = measure(3, repetitions=3)
    assert result["candidate_reference_ratio"] > 0
    assert all(len(rows) == 3 for rows in result["samples"].values())


def test_invalid_measurement():
    with pytest.raises(ValueError):
        measure(0)
