import pytest

from magic_moodle.performance_baseline import WORKLOADS, measure

SHA = "a" * 40


@pytest.mark.parametrize("kind", WORKLOADS)
def test_reference_is_repeatable(kind):
    result = measure(kind, 3, SHA, warmups=1, repetitions=2)
    assert result["source_sha"] == SHA
    assert result["network_used"] is False
    assert result["wall"]["p95_small_sample_estimate"]
    assert len(result["cpu"]["samples_ns"]) == 2
    assert len(result["result_sha256"]) == 64
    assert result["result_sha256"] == measure(kind, 3, SHA, warmups=0, repetitions=1)["result_sha256"]


def test_reject_invalid_measurement():
    with pytest.raises(ValueError):
        measure("gift", 0, SHA)
    with pytest.raises(ValueError):
        measure("gift", 1, "short")
    with pytest.raises(ValueError):
        measure("gift", 1, SHA, repetitions=0)
