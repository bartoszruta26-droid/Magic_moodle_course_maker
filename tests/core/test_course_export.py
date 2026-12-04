from __future__ import annotations

import json
from pathlib import Path

from magic_moodle.course_export import FORMAT, course_manifest, export_course_json, to_course_json
from magic_moodle.loader import load_course


def _course(tmp_path: Path):
    (tmp_path / "sections" / "01").mkdir(parents=True)
    (tmp_path / "course.yaml").write_text(
        "course:\n  full_name: Kurs testowy\n  short_name: TEST\n"
        "description:\n  markdown_file: description.md\n",
        encoding="utf-8",
    )
    (tmp_path / "description.md").write_text("Opis kursu", encoding="utf-8")
    (tmp_path / "sections" / "01" / "section.yaml").write_text(
        "id: s1\nname: Sekcja 1\nmodules:\n"
        "  - type: page\n    ref: page.md\n    name: Strona\n",
        encoding="utf-8",
    )
    (tmp_path / "sections" / "01" / "page.md").write_text("# Treść", encoding="utf-8")
    return load_course(tmp_path)


def test_manifest_contains_sections_activities_and_content(tmp_path):
    course = _course(tmp_path)
    manifest = course_manifest(course)
    assert manifest["format"] == FORMAT
    assert manifest["statistics"]["section_count"] == 1
    assert manifest["statistics"]["activity_count"] == 1
    activity = manifest["sections"][0]["activities"][0]
    assert activity["type"] == "page"
    assert activity["content"]["page.md"] == "# Treść"
    assert manifest["compatibility"]["moodle_importable"] is False
    assert str(tmp_path) not in to_course_json(course)


def test_export_is_valid_utf8_json_and_creates_parent(tmp_path):
    destination = tmp_path / "nested" / "manifest.json"
    export_course_json(_course(tmp_path), destination)
    data = json.loads(destination.read_text(encoding="utf-8"))
    assert data["course"]["full_name"] == "Kurs testowy"
    assert data["course"]["description"] == "Opis kursu"


def test_manifest_rejects_unserializable_metadata(tmp_path):
    course = _course(tmp_path)
    # Replace the metadata with a value that YAML cannot normally produce.
    from dataclasses import replace
    broken = replace(course, metadata={"custom": object()})
    import pytest
    with pytest.raises(TypeError, match="Nieobsługiwany typ"):
        course_manifest(broken)



def test_manifest_rejects_non_finite_json_numbers(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path)
    invalid = replace(course, metadata={"custom": float("nan")})
    with pytest.raises(ValueError, match="NaN"):
        to_course_json(invalid)


def test_export_replaces_destination_without_leaving_temporary_files(tmp_path):
    destination = tmp_path / "generated" / "manifest.json"
    destination.parent.mkdir()
    destination.write_text("old", encoding="utf-8")
    export_course_json(_course(tmp_path), destination)
    assert json.loads(destination.read_text(encoding="utf-8"))["course"]["short_name"] == "TEST"
    assert list(destination.parent.glob(".manifest.json.*.tmp")) == []

def test_equivalent_course_mappings_export_identical_bytes(tmp_path):
    from dataclasses import replace

    course = _course(tmp_path)
    section = course.sections[0]
    activity = section.activities[0]
    first = replace(activity, config={"z": {"beta": 2, "alpha": 1}, "a": True})
    second = replace(activity, config={"a": True, "z": {"alpha": 1, "beta": 2}})
    left = replace(
        course,
        metadata={"z": ["second", "first"], "a": 0},
        sections=(replace(section, activities=(first,)),),
    )
    right = replace(
        course,
        metadata={"a": 0, "z": ["second", "first"]},
        sections=(replace(section, activities=(second,)),),
    )
    assert to_course_json(left) == to_course_json(right)
    assert course_manifest(left)["course"]["metadata"]["z"] == ["second", "first"]


def test_manifest_refuses_colliding_json_keys_without_changing_destination(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path)
    invalid = replace(course, metadata={"nested": {1: "liczba", "1": "tekst"}})
    destination = tmp_path / "manifest.json"
    old = to_course_json(course)
    destination.write_text(old, encoding="utf-8")
    with pytest.raises(ValueError, match="Powtórzony klucz"):
        export_course_json(invalid, destination)
    assert destination.read_text(encoding="utf-8") == old
    assert list(tmp_path.glob(".manifest.json.*.tmp")) == []

def test_identical_reexport_preserves_file_identity_and_timestamp(tmp_path):
    import os

    course = _course(tmp_path)
    destination = tmp_path / "manifest.json"
    assert export_course_json(course, destination) == destination
    os.utime(destination, ns=(1_000_000_000, 1_000_000_000))
    before = destination.stat()
    assert export_course_json(course, destination) == destination
    after = destination.stat()
    assert after.st_ino == before.st_ino
    assert after.st_mtime_ns == before.st_mtime_ns
    assert destination.read_text(encoding="utf-8") == to_course_json(course)


def test_same_size_but_changed_manifest_is_replaced(tmp_path):
    course = _course(tmp_path)
    destination = tmp_path / "manifest.json"
    current = to_course_json(course).encode("utf-8")
    initial = current.replace(b"TEST", b"FAKE")
    assert len(current) == len(initial) and current != initial
    destination.write_bytes(initial)
    assert export_course_json(course, destination) == destination
    assert destination.read_bytes() == current


def test_identical_symlink_target_does_not_count_as_export(tmp_path):
    course = _course(tmp_path)
    target = tmp_path / "untouched.json"
    destination = tmp_path / "manifest.json"
    current = to_course_json(course).encode("utf-8")
    target.write_bytes(current)
    before = target.stat()
    destination.symlink_to(target)
    assert export_course_json(course, destination) == destination
    assert not destination.is_symlink()
    assert destination.read_bytes() == target.read_bytes() == current
    assert target.stat().st_ino == before.st_ino
