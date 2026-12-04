import pytest
from magic_moodle.pipeline_baseline import measure


def test_pipeline_respects_pilot_question_limit():
    with pytest.raises(ValueError, match="quiz size"):
        measure(251, "a" * 40, 1)


def test_real_offline_pipeline_repeatability():
    report = measure(2, "a" * 40, 2)
    assert report["questions"] == 2
    assert len(report["wall"]["samples_ns"]) == 2
    assert report["p95_small_sample"]
    assert set(report["artifacts"]) == {"course.json", "publish-plan.json", "questions.xml"}
    assert report["scope"] == "offline_draft_only_no_MBZ_no_network"
