from __future__ import annotations

import json
from pathlib import Path

import pytest

from magic_moodle.application import (
    CourseDraftConflictError,
    CourseDraftNotFoundError,
    CourseDraftService,
    CourseDraftValidationError,
)


def make_course(root: Path) -> Path:
    root.mkdir(parents=True)
    (root / "course.yaml").write_text(
        "course:\n  full_name: Kurs bazowy\n  short_name: BASE\n"
        "description:\n  markdown_file: description.md\n",
        encoding="utf-8",
    )
    (root / "description.md").write_text("Opis bazowy", encoding="utf-8")
    section = root / "sections" / "01-intro"
    section.mkdir(parents=True)
    (section / "section.yaml").write_text(
        "id: intro\nname: Wprowadzenie\nmodules:\n"
        "  - type: page\n    ref: page.md\n    name: Strona bazowa\n",
        encoding="utf-8",
    )
    (section / "page.md").write_text("# Treść strony", encoding="utf-8")
    return root


def test_create_and_preview_draft_without_modifying_source(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    course_path = make_course(courses / "sample")
    original = (course_path / "course.yaml").read_text(encoding="utf-8")
    service = CourseDraftService(courses)

    draft = service.create("sample")
    updated = service.update(
        draft.draft_id,
        expected_revision=1,
        changes={
            "full_name": "Kurs po zmianie",
            "short_name": "UPDATED",
            "description": "Nowy opis",
            "section_names": {"intro": "Podstawy"},
            "activity_names": {"intro|page.md": "Strona po zmianie"},
        },
    )
    preview = service.preview(draft.draft_id)

    assert updated.revision == 2
    assert preview["draft"]["revision"] == 2
    assert preview["course"]["course"]["full_name"] == "Kurs po zmianie"
    assert preview["course"]["course"]["short_name"] == "UPDATED"
    assert preview["course"]["course"]["description"] == "Nowy opis"
    assert preview["course"]["sections"][0]["name"] == "Podstawy"
    assert preview["course"]["sections"][0]["activities"][0]["name"] == "Strona po zmianie"
    assert preview["validation"]["ok"] is True
    assert preview["source_modified"] is False
    assert (course_path / "course.yaml").read_text(encoding="utf-8") == original
    assert (course_path / "description.md").read_text(encoding="utf-8") == "Opis bazowy"


def test_draft_update_requires_current_revision(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    service.update(
        draft.draft_id,
        expected_revision=1,
        changes={"full_name": "Pierwsza zmiana"},
    )

    with pytest.raises(CourseDraftConflictError, match="Bieżąca rewizja: 2"):
        service.update(
            draft.draft_id,
            expected_revision=1,
            changes={"full_name": "Nadpisanie"},
        )


def test_preview_detects_source_course_change(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    course = make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    (course / "description.md").write_text("Zmiana poza wersją roboczą", encoding="utf-8")

    with pytest.raises(CourseDraftConflictError, match="Kurs źródłowy zmienił się"):
        service.preview(draft.draft_id)


@pytest.mark.parametrize(
    "changes",
    [
        {"unknown_field": "value"},
        {"full_name": ""},
        {"short_name": 123},
        {"section_names": ["not", "a", "mapping"]},
        {"activity_names": {"intro|missing.md": "Brak"}},
    ],
)
def test_draft_rejects_invalid_changes(tmp_path: Path, changes: dict) -> None:
    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")

    if "activity_names" in changes:
        with pytest.raises(CourseDraftValidationError, match="Nie znaleziono aktywności"):
            service.update(draft.draft_id, expected_revision=1, changes=changes)
    else:
        with pytest.raises(CourseDraftValidationError):
            service.update(draft.draft_id, expected_revision=1, changes=changes)


def test_draft_storage_is_json_and_does_not_write_course_files(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    course = make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    draft_file = courses / ".magic_moodle" / "drafts" / f"{draft.draft_id}.json"

    payload = json.loads(draft_file.read_text(encoding="utf-8"))
    assert payload["format"] == "magic-moodle-course-draft"
    assert payload["format_version"] == 1
    assert payload["course_id"] == "sample"
    assert (course / "course.yaml").is_file()


def test_get_rejects_unknown_or_malformed_draft_id(tmp_path: Path) -> None:
    service = CourseDraftService(tmp_path / "courses")
    with pytest.raises(CourseDraftNotFoundError):
        service.get("../outside")
    with pytest.raises(CourseDraftNotFoundError):
        service.get("00000000-0000-0000-0000-000000000000")


def test_get_rejects_corrupt_draft_document(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    path = courses / ".magic_moodle" / "drafts" / f"{draft.draft_id}.json"
    path.write_text("[]", encoding="utf-8")

    with pytest.raises(CourseDraftNotFoundError):
        service.get(draft.draft_id)


def test_update_rejects_boolean_revision(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")

    with pytest.raises(CourseDraftValidationError):
        service.update(draft.draft_id, expected_revision=True, changes={"full_name": "Niepoprawne"})


def test_draft_history_keeps_immutable_revisions_and_lists_by_course(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    make_course(courses / "sample")
    make_course(courses / "other")
    service = CourseDraftService(courses)

    first = service.create("sample")
    second = service.update(
        first.draft_id,
        expected_revision=1,
        changes={"full_name": "Kurs druga rewizja"},
    )
    third = service.update(
        first.draft_id,
        expected_revision=2,
        changes={"section_names": {"intro": "Zaawansowane"}},
    )
    other = service.create("other")

    history = service.history(first.draft_id)
    assert [item.revision for item in history] == [1, 2, 3]
    assert history[0].changes == {}
    assert history[1].changes["full_name"] == "Kurs druga rewizja"
    assert history[2].changes["section_names"]["intro"] == "Zaawansowane"
    assert [item.draft_id for item in service.list_for_course("sample")] == [first.draft_id]
    assert [item.draft_id for item in service.list_for_course("other")] == [other.draft_id]
    assert second.revision == 2
    assert third.revision == 3


def test_restore_prior_revision_creates_new_revision_and_reverts_overlay(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    course = make_course(courses / "sample")
    original_course_yaml = (course / "course.yaml").read_text(encoding="utf-8")
    service = CourseDraftService(courses)
    first = service.create("sample")
    second = service.update(
        first.draft_id,
        expected_revision=1,
        changes={
            "full_name": "Kurs zmieniony",
            "description": "Nowy opis",
            "section_names": {"intro": "Nowa sekcja"},
            "activity_names": {"intro|page.md": "Nowa aktywność"},
        },
    )
    third = service.update(
        first.draft_id,
        expected_revision=2,
        changes={"full_name": "Kurs trzeciej rewizji"},
    )

    restored = service.restore(
        first.draft_id,
        expected_revision=third.revision,
        target_revision=1,
    )
    preview = service.preview(first.draft_id)

    assert restored.revision == 4
    assert preview["course"]["course"]["full_name"] == "Kurs bazowy"
    assert preview["course"]["course"]["short_name"] == "BASE"
    assert preview["course"]["course"]["description"] == "Opis bazowy"
    assert preview["course"]["sections"][0]["name"] == "Wprowadzenie"
    assert preview["course"]["sections"][0]["activities"][0]["name"] == "Strona bazowa"
    assert (course / "course.yaml").read_text(encoding="utf-8") == original_course_yaml
    assert [item.revision for item in service.history(first.draft_id)] == [1, 2, 3, 4]
    assert second.revision == 2


def test_restore_requires_current_revision_and_existing_snapshot(tmp_path: Path) -> None:
    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    service.update(draft.draft_id, expected_revision=1, changes={"full_name": "Zmiana"})

    with pytest.raises(CourseDraftConflictError):
        service.restore(draft.draft_id, expected_revision=1, target_revision=1)
    with pytest.raises(CourseDraftNotFoundError):
        service.restore(draft.draft_id, expected_revision=2, target_revision=99)


def test_independent_services_cannot_overwrite_same_revision(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier

    courses = tmp_path / "courses"
    make_course(courses / "sample")
    first = CourseDraftService(courses)
    draft = first.create("sample")
    barrier = Barrier(2)

    def update(name):
        service = CourseDraftService(courses)
        barrier.wait(timeout=5)
        try:
            return service.update(draft.draft_id, expected_revision=1,
                                  changes={"full_name": name})
        except CourseDraftConflictError:
            return None

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(update, ["A", "B"]))
    winners = [item for item in results if item is not None]
    assert len(winners) == 1
    assert first.get(draft.draft_id) == winners[0]
    assert first.history(draft.draft_id) == [draft, winners[0]]


def test_writer_lock_is_shared_with_another_process(tmp_path):
    import subprocess
    import sys

    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    script = (
        "import sys; from magic_moodle.application import "
        "CourseDraftService, CourseDraftConflictError\n"
        "try:\n"
        " CourseDraftService(sys.argv[1]).update(sys.argv[2], expected_revision=1, "
        "changes={'full_name': 'child'})\n"
        "except CourseDraftConflictError:\n"
        " sys.exit(0)\n"
        "sys.exit(1)\n"
    )
    with service._write_lock():
        completed = subprocess.run([sys.executable, "-c", script, str(courses), draft.draft_id],
                                   capture_output=True, timeout=15)
        assert completed.returncode == 0, completed.stderr.decode()
    assert service.get(draft.draft_id) == draft
    assert service.update(draft.draft_id, expected_revision=1,
                          changes={"full_name": "parent"}).revision == 2


def test_interrupted_current_write_preserves_orphan_snapshot(tmp_path, monkeypatch):
    from magic_moodle.application import drafts as implementation

    courses = tmp_path / "courses"
    make_course(courses / "sample")
    service = CourseDraftService(courses)
    draft = service.create("sample")
    current = service._draft_path(draft.draft_id)
    real_write = implementation.atomic_write_text

    def fail_current(path, content, **kwargs):
        if path == current:
            raise OSError("simulated failure")
        return real_write(path, content, **kwargs)

    monkeypatch.setattr(implementation, "atomic_write_text", fail_current)
    with pytest.raises(OSError):
        service.update(draft.draft_id, expected_revision=1, changes={"full_name": "first"})
    orphan = service._snapshot_path(draft.draft_id, 2)
    original = orphan.read_bytes()
    monkeypatch.setattr(implementation, "atomic_write_text", real_write)
    with pytest.raises(CourseDraftConflictError, match="uzgodnienie historii"):
        service.update(draft.draft_id, expected_revision=1, changes={"full_name": "second"})
    assert orphan.read_bytes() == original
    assert service.get(draft.draft_id) == draft
