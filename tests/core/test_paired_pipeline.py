from magic_moodle import draft_pipeline, gift, moodle_publish
from magic_moodle.paired_pipeline import measure, parser_variant


def test_paired_pipeline_identical_parser_has_identical_outputs():
    result = measure(gift, "a" * 40, 2, repetitions=2)
    assert result["questions"] == 2
    assert result["paired_repetitions"] == 2
    assert len(result["variants"]["reference"]["wall"]["samples_ns"]) == 2
    assert result["p95_small_sample"]
    assert not result["time_threshold_met"]
    assert result["rss_comparison"] is None


def test_parser_bindings_restored_on_error():
    import pytest
    original = draft_pipeline.parse_gift
    original_publish = moodle_publish.parse_gift
    with pytest.raises(RuntimeError):
        with parser_variant(gift):
            raise RuntimeError("test")
    assert draft_pipeline.parse_gift is original
    assert moodle_publish.parse_gift is original_publish
