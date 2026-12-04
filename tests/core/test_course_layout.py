from pathlib import Path
from magic_moodle.course_layout import audit_layout
from magic_moodle.loader import load_course
from magic_moodle.moodle_publish import build_publish_plan

ROOT = Path(__file__).resolve().parents[2]

def test_basic_template_loads_but_publication_is_blocked():
    root = ROOT / "courses/_templates/basic-course"
    result = audit_layout(root)
    assert result["status"] == "template", result
    assert result["activities"] == 1
    assert not result["errors"]
    plan = build_publish_plan(load_course(root), 1)
    assert plan.course["visible"] == 0
    assert any("szablonem" in warning for warning in plan.warnings)

def test_source_only_detected(tmp_path):
    (tmp_path / "course.md").write_text("# Outline")
    assert audit_layout(tmp_path)["status"] == "source-only"

def test_legacy_empty_configuration_detected(tmp_path):
    (tmp_path / "course.yaml").touch()
    assert audit_layout(tmp_path)["status"] == "incomplete"

def test_prepared_legacy_courses_remain_blocked():
    for name in ("01-prawda-i-natura", "02-wiara-i-rozum"):
        course = load_course(ROOT / "courses" / name)
        assert build_publish_plan(course, 1).warnings
        assert course.metadata["course"]["visible"] == 0
