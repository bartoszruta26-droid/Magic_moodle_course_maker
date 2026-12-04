import json
from pathlib import Path

import pytest

from magic_moodle.draft_pipeline import prepare_draft


def fixture(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    (source / "course.md").write_text("## Moduł 1. Pilot\n### 1.1. Test\n", encoding="utf-8")
    (source / "1_1_test.md").write_text("# Test\n\nTreść **kontrolna**.\n", encoding="utf-8")
    gift = source / "questions.gift"
    gift.write_text("::p1::Dwa plus dwa? {=4 ~5}\n::p2::Wybierz A i B {~%50%A ~%50%B ~%0%C}\n", encoding="utf-8")
    resource = source / "fixture.txt"
    resource.write_bytes(b"fixture")
    return source / "course.md", gift, resource


def test_prepare_hidden_course_book_file_quiz(tmp_path):
    source, gift, resource = fixture(tmp_path)
    dest = tmp_path / "out"
    result = prepare_draft(source, dest, short_name="MM-PILOT-001", category_id=2,
                           source_sha="a" * 40, gift=gift, resource=resource)
    assert result["status"] == "prepared", result["errors"]
    assert result["visible"] == 0
    assert result["activity_types"] == {"book": 1, "file": 1, "quiz": 1}
    assert result["remote_writes"] == 0
    assert result["mbz_status"] == "not_generated"
    plan = json.loads((dest / "publish-plan.json").read_text())
    assert plan["course"]["visible"] == 0
    assert all(item["sectionnum"] == 1 for item in plan["activities"])
    assert "kontrolna" in str(plan["activities"])
    from xml.etree import ElementTree as ET
    questions = ET.parse(dest / "questions.xml").getroot().findall("question[@type='multichoice']")
    assert len(questions) == 2
    assert [a.get("fraction") for a in questions[1].findall("answer")] == ["50", "50", "0"]
    assert next(item for item in plan["activities"] if item["type"] == "file")["filename"] == "fixture.txt"
    with pytest.raises(ValueError, match="Destination"):
        prepare_draft(source, dest, short_name="MM-PILOT-001", category_id=2, source_sha="a" * 40)


def test_failed_preparation_leaves_no_partial_destination(tmp_path):
    source, gift, resource = fixture(tmp_path)
    gift.write_text("invalid gift", encoding="utf-8")
    dest = tmp_path / "out"
    with pytest.raises(ValueError):
        prepare_draft(source, dest, short_name="MM-PILOT-001", category_id=2,
                      source_sha="a" * 40, gift=gift)
    assert not dest.exists()
    assert not list(tmp_path.glob(".mm-draft-*"))


@pytest.mark.parametrize("weights", ["~%50%A ~%0%B", "~%100%A ~%50%B ~%0%C"])
def test_pilot_rejects_invalid_additive_weights(tmp_path, weights):
    source, gift, _ = fixture(tmp_path)
    gift.write_text("::p::Choose {" + weights + "}", encoding="utf-8")
    dest = tmp_path / "out"
    with pytest.raises(ValueError, match="fractions must sum to 100"):
        prepare_draft(source, dest, short_name="MM-PILOT-001", category_id=2,
                      source_sha="a" * 40, gift=gift)
    assert not dest.exists()


def test_prepare_selected_module_records_scope(tmp_path):
    source, gift, resource = fixture(tmp_path)
    source.write_text("## Moduł 1. Pilot\n### 1.1. Test\n## Moduł 2. Inny\n### 2.1. Brak\n", encoding="utf-8")
    dest = tmp_path / "selected"
    result = prepare_draft(source, dest, short_name="MM-PILOT-M1", category_id=2,
                           source_sha="a" * 40, module_numbers=(1,))
    assert result["status"] == "prepared"
    assert result["scope"] == "partial"
    assert result["selected_modules"] == [1]
    assert result["omitted_modules"] == [2]
    assert (dest / "course" / "course.md").read_text() == source.read_text()
    assert "nie pełny kurs" in (dest / "course" / "description.md").read_text()
