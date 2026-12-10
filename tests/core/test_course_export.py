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

def test_failed_atomic_reexport_preserves_previous_manifest_and_allows_retry(tmp_path, monkeypatch):
    from dataclasses import replace
    import pytest
    from magic_moodle import io_utils

    original = _course(tmp_path)
    updated = replace(original, description="Nowa treść bez zmiany struktury")
    destination = tmp_path / "generated" / "manifest.json"
    export_course_json(original, destination)
    previous = destination.read_bytes()
    expected = to_course_json(updated).encode("utf-8")
    assert previous != expected
    observed_calls = []

    def fail_before_replace(source, target):
        source, target = Path(source), Path(target)
        assert target == destination
        assert source.parent == destination.parent
        assert source.read_bytes() == expected
        assert target.read_bytes() == previous
        observed_calls.append(source)
        raise OSError("synthetic atomic replacement failure")

    with monkeypatch.context() as patch:
        patch.setattr(io_utils.os, "replace", fail_before_replace)
        with pytest.raises(OSError, match="synthetic atomic replacement failure"):
            export_course_json(updated, destination)

    assert len(observed_calls) == 1
    assert destination.read_bytes() == previous
    assert list(destination.parent.iterdir()) == [destination]

    export_course_json(updated, destination)
    assert destination.read_bytes() == expected
    assert list(destination.parent.iterdir()) == [destination]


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


def test_mixed_book_quiz_and_file_export_preserves_order_and_bytes(tmp_path):
    import base64

    root = tmp_path / "source"
    section = root / "sections" / "01"
    book = section / "book"
    quiz = section / "quiz"
    book.mkdir(parents=True)
    quiz.mkdir()
    (root / "course.yaml").write_text(
        "course:\n  full_name: Przykładowy kurs\n  short_name: MIXED\n",
        encoding="utf-8",
    )
    (section / "section.yaml").write_text(
        "id: s1\nname: Kurs mieszany\nmodules:\n"
        "  - type: book\n    ref: book\n    name: Książka\n"
        "  - type: quiz\n    ref: quiz\n    name: Próba\n"
        "  - type: file\n    ref: karta.bin\n    name: Załącznik\n",
        encoding="utf-8",
    )
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n"
        "    - title: Najpierw\n      content_file: z.md\n"
        "    - title: Następnie\n      content_file: a.md\n      subchapter: true\n",
        encoding="utf-8",
    )
    (book / "z.md").write_text("Pierwsza treść\n", encoding="utf-8")
    (book / "a.md").write_text("Treść dodatkowa\n", encoding="utf-8")
    (quiz / "quiz.yaml").write_text("questions_file: synth.gift\n", encoding="utf-8")
    fictional_questions = "::seed::Czy to fikcja? {=Tak ~Nie}\n"
    (quiz / "synth.gift").write_text(fictional_questions, encoding="utf-8")
    binary = bytes([0, 10, 255, 88])
    (section / "karta.bin").write_bytes(binary)

    course = load_course(root)
    destination = tmp_path / "exports" / "manifest.json"
    export_course_json(course, destination)
    manifest = json.loads(destination.read_text(encoding="utf-8"))
    chapter_book, question_quiz, binary_resource = manifest["sections"][0]["activities"]
    assert [(a["type"], a["ref"]) for a in (chapter_book, question_quiz, binary_resource)] == [
        ("book", "book"), ("quiz", "quiz"), ("file", "karta.bin"),
    ]
    assert [c["content_file"] for c in chapter_book["resource"]["chapters"]] == ["z.md", "a.md"]
    assert [c.get("subchapter", False) for c in chapter_book["resource"]["chapters"]] == [False, True]
    assert chapter_book["content"] == {"z.md": "Pierwsza treść\n", "a.md": "Treść dodatkowa\n"}
    assert question_quiz["resource"]["questions_file"] == "synth.gift"
    assert question_quiz["content"]["synth.gift"] == fictional_questions
    assert "synth.gift" not in chapter_book["content"]
    assert base64.b64decode(binary_resource["content"]["karta.bin"], validate=True) == binary
    assert manifest["compatibility"]["moodle_importable"] is False
    assert str(root) not in destination.read_text(encoding="utf-8")


def _source_with_file_activity(root: Path, kind: str) -> Path:
    section = root / "sections" / "01"
    section.mkdir(parents=True)
    (root / "course.yaml").write_text(
        "course:\n  full_name: Przykładowy kurs\n  short_name: FIXTURE\n", encoding="utf-8"
    )
    ref = {"book": "book", "quiz": "quiz", "file": "attachment.bin", "assignment": "assignment", "glossary": "glossary"}[kind]
    (section / "section.yaml").write_text(
        f"id: s1\nname: Sekcja\nmodules:\n  - type: {kind}\n    ref: {ref}\n    name: Próbna aktywność\n",
        encoding="utf-8",
    )
    return section / ref


def test_export_rejects_missing_second_book_chapter_and_leaves_existing_file(tmp_path):
    import pytest

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n"
        "    - title: Jeden\n      content_file: first.md\n"
        "    - title: Dwa\n      content_file: second.md\n",
        encoding="utf-8",
    )
    (book / "first.md").write_text("Pierwszy", encoding="utf-8")
    output = tmp_path / "existing.json"
    output.write_bytes(b"previous output")
    with pytest.raises(ValueError, match="brak treści rozdziału nr 2"):
        export_course_json(load_course(source), output)
    assert output.read_bytes() == b"previous output"


def test_export_rejects_missing_question_file_without_creating_output(tmp_path):
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: missing.gift\n", encoding="utf-8")
    output = tmp_path / "new" / "course.json"
    with pytest.raises(ValueError, match="brak pliku pytań"):
        export_course_json(load_course(source), output)
    assert not output.exists()
    assert not output.parent.exists()


def test_export_distinguishes_empty_attachment_from_unavailable_attachment(tmp_path):
    import pytest

    source = tmp_path / "source"
    attachment = _source_with_file_activity(source, "file")
    with pytest.raises(ValueError, match="brak zawartości załącznika"):
        course_manifest(load_course(source))
    attachment.write_bytes(b"")
    activity = course_manifest(load_course(source))["sections"][0]["activities"][0]
    assert activity["content"] == {"attachment.bin": ""}


def test_export_distinguishes_empty_book_chapter_from_absent_chapter(tmp_path):
    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n    - title: Pusty plik\n      content_file: empty.md\n",
        encoding="utf-8",
    )
    (book / "empty.md").write_bytes(b"")
    activity = course_manifest(load_course(source))["sections"][0]["activities"][0]
    assert activity["content"] == {"empty.md": ""}


def test_cli_refuses_incomplete_book_without_overwriting_export(tmp_path, capsys):
    from magic_moodle.cli import main

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n    - title: Brakujący\n      content_file: missing.md\n",
        encoding="utf-8",
    )
    output = tmp_path / "existing.json"
    output.write_bytes(b"last known good")
    assert main(["course-export-json", str(source), str(output)]) == 2
    captured = capsys.readouterr()
    assert "BŁĄD eksportu kursu" in captured.err
    assert "brak treści rozdziału nr 1" in captured.err
    assert captured.out == ""
    assert output.read_bytes() == b"last known good"

    (book / "missing.md").write_text("# Przywrócona treść", encoding="utf-8")
    assert main(["course-export-json", str(source), str(output)]) == 0
    captured = capsys.readouterr()
    assert "nie pakiet Moodle MBZ" in captured.out
    assert captured.err == ""
    manifest = json.loads(output.read_text(encoding="utf-8"))
    assert manifest["sections"][0]["activities"][0]["content"] == {
        "missing.md": "# Przywrócona treść"
    }


def test_export_requires_page_and_label_sources_without_overwriting_manifest(tmp_path):
    import pytest

    for kind in ("page", "label"):
        root = tmp_path / kind
        _course(root)
        section = root / "sections" / "01"
        config = section / "section.yaml"
        config.write_text(config.read_text(encoding="utf-8").replace("type: page", f"type: {kind}"),
                          encoding="utf-8")
        (section / "page.md").unlink()
        destination = root / "manifest.json"
        destination.write_bytes(b"existing manifest\n")

        with pytest.raises(ValueError, match=r"page\.md.*brak treści"):
            export_course_json(load_course(root), destination)
        assert destination.read_bytes() == b"existing manifest\n"
        assert not list(root.glob(".manifest.json.*.tmp"))

        # An empty file is still part of the authored snapshot.
        (section / "page.md").write_text("", encoding="utf-8")
        data = to_course_json(load_course(root))
        assert json.loads(data)["sections"][0]["activities"][0]["content"] == {"page.md": ""}


def test_export_requires_declared_assignment_handout(tmp_path):
    import pytest

    _course(tmp_path)
    section = tmp_path / "sections" / "01"
    config = section / "section.yaml"
    config.write_text(
        "id: s1\nname: Ćwiczenie\nmodules:\n"
        "  - type: assignment\n    ref: a1\n    name: Zadanie\n",
        encoding="utf-8",
    )
    folder = section / "a1"
    folder.mkdir()
    assignment = folder / "assignment.yaml"
    destination = tmp_path / "export" / "manifest.json"
    assignment.write_text("markdown_file: instructions.md\n", encoding="utf-8")
    with pytest.raises(ValueError, match=r"a1.*brak zadeklarowanego pliku instrukcji"):
        export_course_json(load_course(tmp_path), destination)
    assert not destination.parent.exists()

    (folder / "instructions.md").write_text("", encoding="utf-8")
    data = course_manifest(load_course(tmp_path))
    assert data["sections"][0]["activities"][0]["content"] == {"instructions.md": ""}

    assignment.write_text("instructions: Instrukcja w konfiguracji\n", encoding="utf-8")
    data = course_manifest(load_course(tmp_path))
    assert data["sections"][0]["activities"][0]["resource"]["instructions"] == "Instrukcja w konfiguracji"


def test_export_rejects_incomplete_glossary_before_writing(tmp_path):
    import pytest
    import yaml

    _course(tmp_path)
    section = tmp_path / "sections" / "01"
    (section / "section.yaml").write_text(
        "id: s1\nname: Sekcja\nmodules:\n"
        "  - type: glossary\n    ref: glossary\n    name: Słownik\n", encoding="utf-8")
    folder = section / "glossary"
    folder.mkdir()
    config = folder / "glossary.yaml"
    output = tmp_path / "out.json"
    output.write_bytes(b"old")
    valid = {"term": "Wąż", "definition": "Tekst autorski"}
    for entries, message in (([], "brak listy haseł"),
                             ([valid, {"term": "Ryba"}], "niepełne hasło nr 2")):
        config.write_text(yaml.safe_dump({"glossary": {"entries": entries}}), encoding="utf-8")
        with pytest.raises(ValueError, match=message):
            export_course_json(load_course(tmp_path), output)
        assert output.read_bytes() == b"old"
    config.write_text(yaml.safe_dump({"glossary": {"entries": [valid]}}), encoding="utf-8")
    exported = course_manifest(load_course(tmp_path))
    assert exported["sections"][0]["activities"][0]["resource"]["entries"] == [valid]


def test_export_requires_a_configured_url_without_connecting(tmp_path):
    import pytest

    _course(tmp_path)
    section = tmp_path / "sections" / "01"
    config = section / "section.yaml"
    prefix = "id: s1\nname: Sekcja\nmodules:\n  - type: url\n    ref: link.yaml\n    name: Link\n"
    config.write_text(prefix, encoding="utf-8")
    output = tmp_path / "out" / "manifest.json"
    with pytest.raises(ValueError, match="brak adresu"):
        export_course_json(load_course(tmp_path), output)
    assert not output.parent.exists()

    config.write_text(prefix + "    externalurl: https://example.invalid/course\n", encoding="utf-8")
    activity = course_manifest(load_course(tmp_path))["sections"][0]["activities"][0]
    assert activity["config"]["externalurl"] == "https://example.invalid/course"
    config.write_text(prefix, encoding="utf-8")
    (section / "link.yaml").write_text("url: https://example.invalid/reference\n", encoding="utf-8")
    activity = course_manifest(load_course(tmp_path))["sections"][0]["activities"][0]
    assert activity["resource"]["url"] == "https://example.invalid/reference"

def test_export_preserves_inline_and_file_book_chapters_in_input_order(tmp_path):
    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n"
        "    - title: Tekst z konfiguracji\n      content: |\n        Początek.\n"
        "    - title: Pusty rozdział\n      content: ''\n      subchapter: true\n"
        "    - title: Tekst z pliku\n      content_file: end.md\n",
        encoding="utf-8",
    )
    (book / "end.md").write_text("Koniec.\n", encoding="utf-8")
    output = tmp_path / "manifest.json"
    export_course_json(load_course(source), output)
    data = json.loads(output.read_text(encoding="utf-8"))
    item = data["sections"][0]["activities"][0]
    assert item["resource"]["chapters"] == [
        {"title": "Tekst z konfiguracji", "content": "Początek.\n"},
        {"title": "Pusty rozdział", "content": "", "subchapter": True},
        {"title": "Tekst z pliku", "content_file": "end.md"},
    ]
    assert item["content"] == {"end.md": "Koniec.\n"}


def test_export_refuses_implicit_or_nontext_inline_chapter_payload(tmp_path):
    import pytest

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    output = tmp_path / "existing.json"
    output.write_bytes(b"previous output")
    for fragment in ("", "      content: false\n", "      content: null\n"):
        (book / "book.yaml").write_text(
            "book:\n  chapters:\n    - title: Brak treści\n" + fragment,
            encoding="utf-8",
        )
        with pytest.raises(ValueError, match="brak treści rozdziału nr 1"):
            export_course_json(load_course(source), output)
        assert output.read_bytes() == b"previous output"


def test_export_does_not_replace_a_missing_explicit_book_file_with_inline_text(tmp_path):
    import pytest

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n    - title: Wymagany załącznik\n"
        "      content_file: missing.md\n      content: Inny tekst\n",
        encoding="utf-8",
    )
    output = tmp_path / "new" / "manifest.json"
    with pytest.raises(ValueError, match="brak treści rozdziału nr 1"):
        export_course_json(load_course(source), output)
    assert not output.parent.exists()

def test_export_requires_book_chapter_title_without_trimming_accepted_value(tmp_path):
    import pytest

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    output = tmp_path / "manifest.json"
    output.write_bytes(b"previous output")
    for title in ("", "      title: '   '\n", "      title: 37\n",
                  "      title: " + ("T" * 256) + "\n"):
        (book / "book.yaml").write_text(
            "book:\n  chapters:\n    - content: Treść\n" + title,
            encoding="utf-8",
        )
        with pytest.raises(ValueError, match="nieprawidłowy tytuł rozdziału nr 1"):
            export_course_json(load_course(source), output)
        assert output.read_bytes() == b"previous output"

    title = " " + ("T" * 255) + " "
    (book / "book.yaml").write_text(
        "book:\n  chapters:\n    - content: Treść\n"
        f"      title: '{title}'\n",
        encoding="utf-8",
    )
    export_course_json(load_course(source), output)
    data = json.loads(output.read_text(encoding="utf-8"))
    chapter = data["sections"][0]["activities"][0]["resource"]["chapters"][0]
    assert chapter == {"content": "Treść", "title": title}


def test_export_refuses_nonboolean_book_subchapter_flag(tmp_path):
    import pytest

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    output = tmp_path / "new" / "manifest.json"
    for value in ("'false'", "1", "null"):
        (book / "book.yaml").write_text(
            "book:\n  chapters:\n    - title: Próba\n      content: Treść\n"
            f"      subchapter: {value}\n",
            encoding="utf-8",
        )
        with pytest.raises(ValueError, match="subchapter rozdziału nr 1 musi być wartością logiczną"):
            export_course_json(load_course(source), output)
        assert not output.parent.exists()

def test_export_preserves_existing_manifest_for_empty_or_comment_only_question_file(tmp_path):
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: synthetic.gift\n", encoding="utf-8")
    questions = quiz / "synthetic.gift"
    output = tmp_path / "existing.json"
    output.write_bytes(b"previous output")
    for placeholder in (
        "", " \n\t", "\ufeff  \n // reserved\n\t// second comment\n",
        "$CATEGORY: test\n// still no questions\n",
    ):
        questions.write_text(placeholder, encoding="utf-8")
        with pytest.raises(ValueError, match="pusty plik pytań"):
            export_course_json(load_course(source), output)
        assert output.read_bytes() == b"previous output"


def test_export_keeps_question_source_bytes_when_comments_accompany_content(tmp_path):
    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: synthetic.GIFT\n", encoding="utf-8")
    raw = "$CATEGORY: próbna\n// komentarz roboczy\n\n::test::Próba? {=Tak ~Nie}\n"
    for line_ending in ("\n", "\r\n"):
        authored = raw.replace("\n", line_ending)
        (quiz / "synthetic.GIFT").write_bytes(authored.encode("utf-8"))
        manifest = json.loads(to_course_json(load_course(source)))
        assert manifest["sections"][0]["activities"][0]["content"] == {"synthetic.GIFT": authored}

def test_cli_does_not_replace_manifest_when_declared_course_description_is_missing(tmp_path, capsys):
    from magic_moodle.cli import main

    source = tmp_path / "source"
    course = _course(source)
    output = tmp_path / "manifest.json"
    export_course_json(course, output)
    previous = output.read_bytes()
    (source / "description.md").unlink()
    assert main(["course-export-json", str(source), str(output)]) == 2
    assert "description.markdown_file" in capsys.readouterr().err
    assert output.read_bytes() == previous


def test_export_accepts_empty_description_file_and_unconfigured_description(tmp_path):
    source = tmp_path / "source"
    _course(source)
    (source / "description.md").write_text("", encoding="utf-8")
    assert course_manifest(load_course(source))["course"]["description"] == ""
    cfg = source / "course.yaml"
    cfg.write_text(cfg.read_text(encoding="utf-8").split("description:")[0], encoding="utf-8")
    (source / "description.md").unlink()
    assert course_manifest(load_course(source))["course"]["description"] == ""

def test_export_distinguishes_explicit_section_visibility_from_legacy_default(tmp_path):
    course = _course(tmp_path)
    assert "visible" not in course_manifest(course)["sections"][0]
    section_yaml = tmp_path / "sections" / "01" / "section.yaml"
    original = section_yaml.read_text(encoding="utf-8")
    for value, expected in (("0", 0), ("1", 1), ("false", 0), ("true", 1)):
        section_yaml.write_text(original + f"visible: {value}\n", encoding="utf-8")
        section = json.loads(to_course_json(load_course(tmp_path)))["sections"][0]
        assert type(section["visible"]) is int and section["visible"] == expected

def test_invalid_section_visibility_is_not_silently_discarded(tmp_path):
    import pytest
    from magic_moodle.loader import CourseLoadError

    _course(tmp_path)
    section_yaml = tmp_path / "sections" / "01" / "section.yaml"
    original = section_yaml.read_text(encoding="utf-8")
    for value in ("2", "0.5", '"0"'):
        section_yaml.write_text(original + f"visible: {value}\n", encoding="utf-8")
        with pytest.raises(CourseLoadError, match="visible"):
            load_course(tmp_path)

def test_json_keeps_text_resource_line_endings(tmp_path):
    _course(tmp_path)
    section = tmp_path / "sections" / "01"
    config = section / "section.yaml"
    with config.open("a", encoding="utf-8") as stream:
        stream.write("  - type: label\n    ref: label.md\n    name: Etykieta\n"
                     "  - type: assignment\n    ref: task\n    name: Zadanie\n")
    task = section / "task"
    task.mkdir()
    (task / "assignment.yaml").write_text(
        "markdown_file: instructions.md\n", encoding="utf-8"
    )
    authored = "Zażółć\r\n\r\nNastępny wiersz\n"
    for path in (section / "page.md", section / "label.md", task / "instructions.md"):
        path.write_bytes(authored.encode("utf-8"))

    activities = json.loads(to_course_json(load_course(tmp_path)))["sections"][0]["activities"]
    assert {activity["type"]: activity["content"] for activity in activities} == {
        "page": {"page.md": authored},
        "label": {"label.md": authored},
        "assignment": {"instructions.md": authored},
    }

def test_export_rejects_duplicate_section_ids_without_replacing_manifest(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    # Programmatic callers can construct a model without going through the loader.
    original = course.sections[0]
    other = replace(original, name="Inna sekcja", activities=())
    invalid = replace(course, sections=(original, other))

    with pytest.raises(ValueError, match=r"Powtórzony identyfikator sekcji: 's1'"):
        export_course_json(invalid, destination)

    assert destination.read_bytes() == baseline
    assert not list(tmp_path.glob(".manifest.json.*.tmp"))
    corrected = replace(invalid, sections=(original, replace(other, id="s2")))
    export_course_json(corrected, destination)
    assert [s["id"] for s in json.loads(destination.read_bytes())["sections"]] == ["s1", "s2"]


def test_invalid_explicit_section_id_does_not_replace_manifest(tmp_path):
    import pytest
    from magic_moodle.loader import CourseLoadError

    source = tmp_path / "course"
    _course(source)
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    config = source / "sections" / "01" / "section.yaml"

    for invalid_id in ("null", "true", "1.5", "[]", "''", "'   '"):
        config.write_text(f"id: {invalid_id}\nname: Sekcja\n", encoding="utf-8")
        with pytest.raises(CourseLoadError, match=r"pole 'id'"):
            export_course_json(load_course(source), destination)
        assert destination.read_bytes() == baseline

    for id_line, expected_id in (("", "01"), ("id: 42\n", "42"), ("id: '0042'\n", "0042")):
        config.write_text(id_line + "name: Sekcja\n", encoding="utf-8")
        export_course_json(load_course(source), destination)
        assert json.loads(destination.read_bytes())["sections"][0]["id"] == expected_id

def test_invalid_direct_section_id_is_rejected_before_export(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    section = course.sections[0]

    for invalid_id in ("", " \t", None, True, 42):
        invalid = replace(course, sections=(replace(section, id=invalid_id),))
        with pytest.raises(ValueError, match="Identyfikator sekcji"):
            export_course_json(invalid, destination)
        assert destination.read_bytes() == baseline
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    valid = replace(course, sections=(replace(section, id="0042"),))
    export_course_json(valid, destination)
    assert json.loads(destination.read_bytes())["sections"][0]["id"] == "0042"

def test_invalid_direct_section_visibility_does_not_replace_manifest(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    section = course.sections[0]

    for invalid in (2, -1, 0.0, False, "0", ""):
        with pytest.raises(ValueError, match=r"visible.*0 albo 1"):
            export_course_json(
                replace(course, sections=(replace(section, visible=invalid),)),
                destination,
            )
        assert destination.read_bytes() == baseline
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    for valid in (None, 0, 1):
        export_course_json(
            replace(course, sections=(replace(section, visible=valid),)),
            destination,
        )
        exported = json.loads(destination.read_bytes())["sections"][0]
        if valid is None:
            assert "visible" not in exported
        else:
            assert type(exported["visible"]) is int and exported["visible"] == valid


def test_reexport_canonicalizes_equivalent_json_once(tmp_path):
    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    canonical = to_course_json(course).encode("utf-8")
    compact = json.dumps(
        json.loads(canonical), ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("ascii")
    assert compact != canonical
    destination.write_bytes(compact)

    export_course_json(course, destination)
    assert destination.read_bytes() == canonical
    first_export = destination.stat()
    export_course_json(course, destination)
    second_export = destination.stat()
    assert second_export.st_ino == first_export.st_ino
    assert second_export.st_mtime_ns == first_export.st_mtime_ns


def test_export_rejects_duplicate_activity_identity_without_replacing_manifest(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    section = course.sections[0]
    activity = section.activities[0]
    duplicate = replace(activity, name="Inny tytuł, to samo źródło")
    with pytest.raises(ValueError, match=r"Powtórzona aktywność.*s1.*page.md"):
        export_course_json(
            replace(course, sections=(replace(section, activities=(activity, duplicate)),)),
            destination,
        )
    assert destination.read_bytes() == baseline
    assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    another_section = replace(section, id="s2")
    export_course_json(replace(course, sections=(section, another_section)), destination)
    sections = json.loads(destination.read_bytes())["sections"]
    assert [(s["id"], s["activities"][0]["ref"]) for s in sections] == [
        ("s1", "page.md"), ("s2", "page.md")
    ]


def test_export_rejects_empty_or_nonstr_activity_identity_before_writing(tmp_path):
    from dataclasses import replace
    import pytest
    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    section = course.sections[0]
    activity = section.activities[0]
    for fields in ({"ref": ""}, {"ref": 1}, {"kind": " "}, {"kind": None}):
        with pytest.raises(ValueError, match=r"typ i odwołanie aktywności"):
            invalid_section = replace(section, activities=(replace(activity, **fields),))
            export_course_json(replace(course, sections=(invalid_section,)), destination)
        assert not destination.exists()


def test_export_requires_text_activity_sources_without_replacing_manifest(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    section = course.sections[0]
    activity = section.activities[0]

    for content in ({"page.md": None}, {"page.md": 42}, {"page.md": ["line"]},
                    {7: "tekst"}, {" ": "tekst"}):
        invalid = replace(section, activities=(replace(activity, content=content),))
        with pytest.raises(ValueError, match=r"page\.md.*źródeł"):
            export_course_json(replace(course, sections=(invalid,)), destination)
        assert destination.read_bytes() == baseline
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    for valid in ("", "Zażółć\r\n"):
        only = replace(section, activities=(replace(activity, content={"page.md": valid}),))
        export_course_json(replace(course, sections=(only,)), destination)
        actual = json.loads(destination.read_bytes())["sections"][0]["activities"][0]
        assert actual["content"] == {"page.md": valid}


def test_export_normalizes_explicit_activity_visibility_without_inventing_a_default(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    initial = b'{"previous":true}\n'
    destination.write_bytes(initial)
    section = course.sections[0]
    activity = section.activities[0]

    for raw in (None, "0", "false", 0.0, -1, 2):
        config = {**activity.config, "visible": raw}
        altered = replace(section, activities=(replace(activity, config=config),))
        with pytest.raises(ValueError, match=r"page\.md.*visible"):
            export_course_json(replace(course, sections=(altered,)), destination)
        assert destination.read_bytes() == initial
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    for raw, result in ((False, 0), (0, 0), (True, 1), (1, 1)):
        config = {**activity.config, "visible": raw}
        altered = replace(section, activities=(replace(activity, config=config),))
        export_course_json(replace(course, sections=(altered,)), destination)
        actual = json.loads(destination.read_bytes())["sections"][0]["activities"][0]["config"]
        assert type(actual["visible"]) is int and actual["visible"] == result
        assert type(config["visible"]) is type(raw)

    export_course_json(course, destination)
    actual = json.loads(destination.read_bytes())["sections"][0]["activities"][0]["config"]
    assert "visible" not in actual


def test_export_normalizes_explicit_course_visibility_and_preserves_legacy_absence(tmp_path):
    import pytest

    course = _course(tmp_path)
    source = tmp_path / "course.yaml"
    original = source.read_text(encoding="utf-8")
    destination = tmp_path / "manifest.json"
    initial = export_course_json(course, destination).read_bytes()
    assert "visible" not in json.loads(initial)["course"]["metadata"]["course"]

    def load_with_visibility(value):
        source.write_text(
            original.replace("description:", f"  visible: {value}\ndescription:", 1),
            encoding="utf-8",
        )
        return load_course(tmp_path)

    for raw in ("null", "'0'", "'false'", "0.0", "2", "-1"):
        with pytest.raises(ValueError, match=r"Kurs.*visible"):
            export_course_json(load_with_visibility(raw), destination)
        assert destination.read_bytes() == initial

    for raw, expected, raw_type in (
        ("false", 0, bool), ("0", 0, int), ("true", 1, bool), ("1", 1, int),
    ):
        variant = load_with_visibility(raw)
        exported = json.loads(export_course_json(variant, destination).read_bytes())
        actual = exported["course"]["metadata"]["course"]["visible"]
        assert type(actual) is int and actual == expected
        assert type(variant.metadata["course"]["visible"]) is raw_type

    assert to_course_json(load_with_visibility("false")) == to_course_json(load_with_visibility("0"))


def test_export_requires_text_course_identity_and_description_without_replacing_manifest(tmp_path):
    from dataclasses import replace

    import pytest

    course = _course(tmp_path)
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()
    for field, rejected in {
        "full_name": (None, 42, " \t"),
        "short_name": (None, False, "\n"),
        "description": (None, 31, ["tekst"]),
    }.items():
        for value in rejected:
            with pytest.raises(ValueError, match=field):
                export_course_json(replace(course, **{field: value}), target)
            assert target.read_bytes() == initial

    for description in ("", "Linia pierwsza\r\nDruga.\r\n"):
        variant = replace(course, full_name=" Kurs ", short_name=" TEST ", description=description)
        data = json.loads(export_course_json(variant, target).read_bytes())["course"]
        assert data["description"] == description
        assert data["full_name"] == " Kurs "
        assert data["short_name"] == " TEST "


def test_export_requires_section_and_activity_names_without_replacing_manifest(tmp_path):
    from dataclasses import replace

    import pytest

    course = _course(tmp_path)
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()
    section = course.sections[0]
    activity = section.activities[0]

    for value in (None, 42, False, " \t"):
        invalid = replace(section, name=value)
        with pytest.raises(ValueError, match=r"s1.*name"):
            export_course_json(replace(course, sections=(invalid,)), target)
        assert target.read_bytes() == initial
        invalid = replace(section, activities=(replace(activity, name=value),))
        with pytest.raises(ValueError, match=r"page\.md.*name"):
            export_course_json(replace(course, sections=(invalid,)), target)
        assert target.read_bytes() == initial

    valid = replace(section, name=" Rozdział ł ", activities=(replace(activity, name=" Ćwiczenie "),))
    exported = json.loads(export_course_json(replace(course, sections=(valid,)), target).read_bytes())
    assert exported["sections"][0]["name"] == " Rozdział ł "
    assert exported["sections"][0]["activities"][0]["name"] == " Ćwiczenie "


def test_export_requires_activity_objects_without_replacing_manifest(tmp_path):
    from dataclasses import replace

    import pytest

    course = _course(tmp_path)
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()
    section = course.sections[0]
    activity = section.activities[0]

    for field in ("config", "resource"):
        for bad in (None, [], ["value"], "tekst", False):
            altered = replace(activity, **{field: bad})
            with pytest.raises(ValueError, match=rf"page\.md.*{field}"):
                export_course_json(replace(course, sections=(replace(section, activities=(altered,)),)), target)
            assert target.read_bytes() == initial
            assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    data = json.loads(initial)["sections"][0]["activities"][0]
    assert isinstance(data["config"], dict)
    assert isinstance(data["resource"], dict)


def test_export_requires_metadata_objects_but_preserves_missing_legacy_course_key(tmp_path):
    from dataclasses import replace

    import pytest

    course = _course(tmp_path)
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()

    for value in (None, [], ["value"], "tekst", False):
        with pytest.raises(ValueError, match=r"course\.metadata"):
            export_course_json(replace(course, metadata=value), target)
        assert target.read_bytes() == initial
        with pytest.raises(ValueError, match=r"course\.metadata\.course"):
            export_course_json(replace(course, metadata={"course": value}), target)
        assert target.read_bytes() == initial
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    for valid in ({}, {"x-custom": {"state": "draft"}}, {"course": {}}):
        result = export_course_json(replace(course, metadata=valid), target)
        assert json.loads(result.read_bytes())["course"]["metadata"] == valid


def test_export_requires_section_and_activity_sequences_without_replacing_manifest(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path)
    section = course.sections[0]
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()

    for value in (None, {}, "", "s1", False):
        with pytest.raises(ValueError, match=r"course\.sections"):
            export_course_json(replace(course, sections=value), target)
        assert target.read_bytes() == initial
        with pytest.raises(ValueError, match=r"s1.*activities"):
            export_course_json(replace(course, sections=(replace(section, activities=value),)), target)
        assert target.read_bytes() == initial

    # Legacy empty lists still represent an intentional empty course or section.
    empty = replace(course, sections=[])
    assert json.loads(export_course_json(empty, target).read_bytes())["sections"] == []
    empty_section = replace(course, sections=[replace(section, activities=[])])
    assert json.loads(export_course_json(empty_section, target).read_bytes())["sections"][0]["activities"] == []


def test_export_requires_section_and_activity_models_without_replacing_manifest(tmp_path):
    import re
    from dataclasses import replace
    import pytest

    course = _course(tmp_path)
    section = course.sections[0]
    activity = section.activities[0]
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()

    for wrong in (None, {}, "niewłaściwy wpis", False):
        variant = replace(course, sections=[section, wrong])
        with pytest.raises(ValueError, match=re.escape("course.sections[1]")):
            export_course_json(variant, target)
        assert target.read_bytes() == initial
        variant = replace(course, sections=(replace(section, activities=(activity, wrong)),))
        with pytest.raises(ValueError, match=r"s1.*activities\[1\]"):
            export_course_json(variant, target)
        assert target.read_bytes() == initial
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    variant = replace(course, sections=[replace(section, activities=list(section.activities))])
    assert export_course_json(variant, target).read_bytes() == initial


def test_export_requires_one_attachment_per_file_activity(tmp_path):
    from dataclasses import replace
    import pytest

    source = tmp_path / "source"
    attachment = _source_with_file_activity(source, "file")
    attachment.write_bytes(b"synthetic A")
    course = load_course(source)
    section = course.sections[0]
    activity = section.activities[0]
    destination = tmp_path / "manifest.json"
    export_course_json(course, destination)
    baseline = destination.read_bytes()
    assert json.loads(baseline)["sections"][0]["activities"][0]["content"] == activity.content

    invalid = replace(activity, content={**activity.content, "second.bin": "Qg=="})
    snapshot = replace(course, sections=(replace(section, activities=(invalid,)),))
    with pytest.raises(ValueError, match=r"attachment\.bin.*dokładnie jeden"):
        export_course_json(snapshot, destination)
    assert destination.read_bytes() == baseline
    assert not list(tmp_path.glob(".manifest.json.*.tmp"))


def test_book_export_refuses_duplicate_explicit_chapter_source_ids(tmp_path):
    import pytest
    import yaml

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    first = {"title": "Wprowadzenie", "content": "Pierwsza treść", "source_id": "step-1"}
    second = {"title": "Wprowadzenie", "content": "Powtórka", "source_id": " step-2 "}
    def write(chapters):
        config.write_text(yaml.safe_dump({"book": {"chapters": chapters}}), encoding="utf-8")

    destination = tmp_path / "manifest.json"
    write([first, second])
    export_course_json(load_course(source), destination)
    baseline = destination.read_bytes()
    item = json.loads(baseline)["sections"][0]["activities"][0]
    assert item["resource"]["chapters"] == [first, second]

    write([first, {**second, "source_id": " step-1 "}])
    with pytest.raises(ValueError, match=r"book.*powtórzony source_id.*step-1"):
        export_course_json(load_course(source), destination)
    assert destination.read_bytes() == baseline
    assert not list(tmp_path.glob(".manifest.json.*.tmp"))

    # Titles are display labels, not implicit IDs in this interchange format.
    without_ids = [{k: v for k, v in chapter.items() if k != "source_id"}
                   for chapter in (first, second)]
    write(without_ids)
    item = course_manifest(load_course(source))["sections"][0]["activities"][0]
    assert item["resource"]["chapters"] == without_ids


def test_section_markdown_summary_is_preserved_in_local_manifest(tmp_path):
    _course(tmp_path)
    section = tmp_path / "sections" / "01"
    (section / "section.yaml").write_text(
        "id: s1\nname: Historia\nsummary:\n  format: markdown\n  markdown_file: section.md\n",
        encoding="utf-8",
    )
    summary = "Zażółć\r\n\r\n# Opis sekcji"
    path = section / "section.md"
    path.write_bytes(summary.encode("utf-8"))
    manifest = course_manifest(load_course(tmp_path))
    assert manifest["sections"][0]["summary_markdown"] == summary
    path.write_bytes(b"")
    manifest = course_manifest(load_course(tmp_path))
    assert manifest["sections"][0]["summary_markdown"] == ""


def test_section_summary_distinguishes_legacy_absence_from_missing_declared_file(tmp_path):
    import pytest
    from magic_moodle.loader import CourseLoadError

    course = _course(tmp_path)
    assert "summary_markdown" not in course_manifest(course)["sections"][0]
    section = tmp_path / "sections" / "01" / "section.yaml"
    section.write_text(
        "id: s1\nname: Historia\nsummary:\n  markdown_file: section.md\n",
        encoding="utf-8",
    )
    with pytest.raises(CourseLoadError, match=r"summary\.markdown_file: brak pliku"):
        load_course(tmp_path)


def test_loader_reports_duplicate_activity_positions_before_export(tmp_path):
    import pytest
    from magic_moodle.loader import CourseLoadError

    root = tmp_path / "course"
    _course(root)
    config_path = root / "sections" / "01" / "section.yaml"
    config_path.write_text(
        config_path.read_text(encoding="utf-8")
        + "  - type: page\n    ref: page.md\n    name: Kopia strony\n",
        encoding="utf-8",
    )
    with pytest.raises(CourseLoadError) as error:
        load_course(root)
    message = str(error.value)
    assert "sections/01/section.yaml" in message
    assert "modules[1]" in message and "modules[0]" in message
    assert "page.md" in message


def test_loader_permits_ref_reuse_across_types_and_sections(tmp_path):
    root = tmp_path / "course"
    _course(root)
    section = root / "sections" / "01"
    config_path = section / "section.yaml"
    original = config_path.read_text(encoding="utf-8")
    config_path.write_text(
        original + "  - type: label\n    ref: page.md\n    name: Etykieta\n", encoding="utf-8",
    )
    another = root / "sections" / "02"
    another.mkdir()
    (another / "section.yaml").write_text(original.replace("id: s1", "id: s2"), encoding="utf-8")
    (another / "page.md").write_text("# Druga sekcja", encoding="utf-8")
    manifest = course_manifest(load_course(root))
    assert [[(a["type"], a["ref"]) for a in s["activities"]] for s in manifest["sections"]] == [
        [("page", "page.md"), ("label", "page.md")], [("page", "page.md")],
    ]


def test_book_export_respects_legacy_chapter_id_alias_before_reexport(tmp_path):
    import pytest
    import yaml

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    destination = tmp_path / "manifest.json"
    first = {"title": "Wstęp", "content": "Pierwsza treść", "id": " krok-1 "}
    second = {"title": "Rozwinięcie", "content": "Druga treść",
              "source_id": "krok-2", "id": "krok-1"}

    def export(chapters):
        config.write_text(yaml.safe_dump({"book": {"chapters": chapters}}), encoding="utf-8")
        export_course_json(load_course(source), destination)

    export([first, second])
    baseline = destination.read_bytes()
    item = json.loads(baseline)["sections"][0]["activities"][0]
    assert item["resource"]["chapters"] == [first, second]

    for duplicate in ({"source_id": "krok-1"}, {"id": "krok-1"}):
        conflicting = {key: value for key, value in second.items() if key not in {"id", "source_id"}}
        with pytest.raises(ValueError, match=r"powtórzony source_id.*krok-1"):
            export([first, {**conflicting, **duplicate}])
        assert destination.read_bytes() == baseline
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))


def test_reexport_rejects_malformed_book_chapter_ids_without_replacing_snapshot(tmp_path):
    import pytest
    import yaml

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    destination = tmp_path / "manifest.json"

    def export(identity):
        chapter = {"title": "Wstęp", "content": "Treść fikcyjna", **identity}
        config.write_text(yaml.safe_dump({"book": {"chapters": [chapter]}}), encoding="utf-8")
        export_course_json(load_course(source), destination)

    export({"source_id": " Ab.c_01-2 "})
    baseline = destination.read_bytes()
    activity = json.loads(baseline)["sections"][0]["activities"][0]
    assert activity["resource"]["chapters"][0]["source_id"] == " Ab.c_01-2 "
    for identity in ({"source_id": ""}, {"id": 7}, {"source_id": "krok 1"},
                     {"id": "ą"}, {"source_id": "x" * 101}):
        with pytest.raises(ValueError, match=r"source_id rozdziału nr 1"):
            export(identity)
        assert destination.read_bytes() == baseline
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))
    export({})
    activity = json.loads(destination.read_bytes())["sections"][0]["activities"][0]
    assert "source_id" not in activity["resource"]["chapters"][0]


def test_reexport_rejects_unclosed_gift_without_replacing_manifest(tmp_path):
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: synthetic.GIFT\n", encoding="utf-8")
    questions = quiz / "synthetic.GIFT"
    valid = "// ćwiczenie syntetyczne\r\n::fixt::Czy to fikcja? {=Tak ~Nie}\r\n"
    questions.write_bytes(valid.encode("utf-8"))
    output = tmp_path / "existing.json"
    export_course_json(load_course(source), output)
    baseline = output.read_bytes()
    assert json.loads(baseline)["sections"][0]["activities"][0]["content"]["synthetic.GIFT"] == valid

    broken = valid.replace(" ~Nie}", " ~Nie")
    questions.write_bytes(broken.encode("utf-8"))
    with pytest.raises(ValueError, match="błąd składni pliku GIFT"):
        export_course_json(load_course(source), output)
    assert output.read_bytes() == baseline
    assert not list(tmp_path.glob(".existing.json.*.tmp"))


def test_quiz_gift_validation_uses_content_not_filename_suffix(tmp_path):
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: bank.txt\n", encoding="utf-8")
    questions = quiz / "bank.txt"
    valid = "// Polskie pytania\r\n::test::Czy to fikcja? {=Tak ~Nie}\r\n"
    questions.write_bytes(valid.encode("utf-8"))
    output = tmp_path / "manifest.json"
    export_course_json(load_course(source), output)
    baseline = output.read_bytes()
    assert json.loads(baseline)["sections"][0]["activities"][0]["content"]["bank.txt"] == valid

    questions.write_bytes(valid.replace(" ~Nie}", " ~Nie").encode("utf-8"))
    with pytest.raises(ValueError, match="błąd składni pliku GIFT"):
        export_course_json(load_course(source), output)
    assert output.read_bytes() == baseline


def test_first_book_chapter_cannot_be_a_subchapter(tmp_path):
    import pytest
    import yaml

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    output = tmp_path / "manifest.json"
    chapters = [
        {"title": "Rozdział", "content": "Treść nadrzędna", "subchapter": False},
        {"title": "Podrozdział", "content": "Treść podrzędna", "subchapter": True},
    ]

    def export():
        config.write_text(yaml.safe_dump({"book": {"chapters": chapters}}), encoding="utf-8")
        export_course_json(load_course(source), output)

    export()
    baseline = output.read_bytes()
    item = json.loads(baseline)["sections"][0]["activities"][0]
    assert item["resource"]["chapters"] == chapters

    chapters[0]["subchapter"] = True
    with pytest.raises(ValueError, match="pierwszy rozdział nie może być podrozdziałem"):
        export()
    assert output.read_bytes() == baseline


def test_quiz_syntax_error_identifies_bank_without_question_text(tmp_path):
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: bank-zestaw-a.txt\n", encoding="utf-8")
    (quiz / "bank-zestaw-a.txt").write_text(
        "::syntetyczna-nazwa::Treść przykładu {=Tak ~Nie", encoding="utf-8"
    )
    output = tmp_path / "manifest.json"
    with pytest.raises(ValueError, match="błąd składni pliku GIFT") as error:
        export_course_json(load_course(source), output)
    message = str(error.value)
    assert "bank-zestaw-a.txt" in message
    assert "syntetyczna-nazwa" not in message and "Treść przykładu" not in message
    assert not output.exists()


def test_quiz_placeholder_error_identifies_bank_without_replacing_export(tmp_path):
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: bank-zestaw-b.gift\n", encoding="utf-8")
    questions = quiz / "bank-zestaw-b.gift"
    questions.write_text("::pyt::Próba? {=Tak ~Nie}\n", encoding="utf-8")
    output = tmp_path / "manifest.json"
    export_course_json(load_course(source), output)
    baseline = output.read_bytes()
    for placeholder in ("\ufeff \n", "\ufeff// robocze\n$CATEGORY: Test\n"):
        questions.write_text(placeholder, encoding="utf-8")
        with pytest.raises(ValueError, match=r"pusty plik pytań.*bank-zestaw-b\.gift"):
            export_course_json(load_course(source), output)
        assert output.read_bytes() == baseline


def test_quiz_error_distinguishes_invalid_reference_from_missing_named_bank(tmp_path):
    from dataclasses import replace
    import pytest

    source = tmp_path / "source"
    quiz = _source_with_file_activity(source, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: bank-zestaw-c.gift\n", encoding="utf-8")
    (quiz / "bank-zestaw-c.gift").write_text("::pyt::Próba? {=Tak ~Nie}\n", encoding="utf-8")
    course = load_course(source)
    section = course.sections[0]
    activity = section.activities[0]
    output = tmp_path / "manifest.json"
    export_course_json(course, output)
    baseline = output.read_bytes()

    def modified_export(item):
        changed = replace(section, activities=(item,))
        export_course_json(replace(course, sections=(changed,)), output)

    with pytest.raises(ValueError, match=r"nie wczytano.*bank-zestaw-c\.gift"):
        modified_export(replace(activity, content={}))
    assert output.read_bytes() == baseline
    with pytest.raises(ValueError, match=r"questions_file.*niepustym tekstem"):
        modified_export(replace(activity, resource={**activity.resource, "questions_file": 2}))
    assert output.read_bytes() == baseline


def test_assignment_distinguishes_invalid_handout_reference_from_missing_named_file(tmp_path):
    from dataclasses import replace
    import pytest

    source = tmp_path / "source"
    folder = _source_with_file_activity(source, "assignment")
    folder.mkdir()
    (folder / "assignment.yaml").write_text("markdown_file: karta-zadania.md\n", encoding="utf-8")
    (folder / "karta-zadania.md").write_text("Fikcyjna instrukcja\n", encoding="utf-8")
    course = load_course(source)
    section = course.sections[0]
    activity = section.activities[0]
    destination = tmp_path / "manifest.json"
    export_course_json(course, destination)
    baseline = destination.read_bytes()

    def modified(item):
        changed = replace(section, activities=(item,))
        export_course_json(replace(course, sections=(changed,)), destination)

    with pytest.raises(ValueError, match=r"nie wczytano.*karta-zadania\.md"):
        modified(replace(activity, content={}))
    assert destination.read_bytes() == baseline
    with pytest.raises(ValueError, match=r"markdown_file.*niepustym tekstem"):
        modified(replace(activity, resource={**activity.resource, "markdown_file": " "}))
    assert destination.read_bytes() == baseline


def test_page_and_label_reject_multiple_source_files_without_overwriting_export(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    section = course.sections[0]
    activity = section.activities[0]

    for kind in ("page", "label"):
        ambiguous = replace(activity, kind=kind, content={"page.md": "Jeden", "second.md": "Dwa"})
        bad_section = replace(section, activities=(ambiguous,))
        with pytest.raises(ValueError, match=r"page\.md.*dokładnie jeden plik"):
            export_course_json(replace(course, sections=(bad_section,)), destination)
        assert destination.read_bytes() == baseline
        assert not list(tmp_path.glob(".manifest.json.*.tmp"))

        valid = replace(activity, kind=kind, content={"page.md": ""})
        clean_section = replace(section, activities=(valid,))
        manifest = json.loads(to_course_json(replace(course, sections=(clean_section,))))
        assert manifest["sections"][0]["activities"][0]["content"] == {"page.md": ""}


def test_export_rejects_stale_section_order_without_replacing_manifest(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path)
    first = course.sections[0]
    second = replace(first, id="s2", name="Sekcja 2", activities=())
    course = replace(course, sections=(second, first))
    target = tmp_path / "manifest.json"
    initial = export_course_json(course, target).read_bytes()
    for order in (["s1", "s2"], ["s2", "s2"], ["s2", "missing"], "s2,s1", None):
        variant = replace(course, metadata={**course.metadata, "source_section_order": order})
        with pytest.raises(ValueError, match=r"metadata\.source_section_order"):
            export_course_json(variant, target)
        assert target.read_bytes() == initial

    agreeing = replace(course, metadata={**course.metadata, "source_section_order": ["s2", "s1"]})
    data = json.loads(export_course_json(agreeing, target).read_text(encoding="utf-8"))
    assert [section["id"] for section in data["sections"]] == ["s2", "s1"]
    assert data["course"]["metadata"]["source_section_order"] == ["s2", "s1"]


def test_glossary_reexport_rejects_duplicate_sync_identity(tmp_path):
    from dataclasses import replace
    import hashlib
    import pytest

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]

    def glossary(entries):
        item = replace(activity, kind="glossary", resource={"entries": entries}, content={})
        return replace(course, sections=(replace(section, activities=(item,)),))

    one = {"term": "  ŁÓDŹ ", "definition": "Pierwsza definicja"}
    two = {"term": "Most", "definition": "Druga definicja"}
    path = tmp_path / "manifest.json"
    baseline = export_course_json(glossary([one, {**two, "id": "most"}]), path).read_bytes()
    exported = json.loads(baseline)["sections"][0]["activities"][0]["resource"]["entries"]
    assert exported == [one, {**two, "id": "most"}]

    fallback_id = "term-" + hashlib.sha256("łódź".encode("utf-8")).hexdigest()[:32]
    for entries, error in (
        ([one, {**two, "term": "łódź"}], "powtórzone hasło"),
        ([{**one, "id": "port"}, {**two, "source_id": " port "}], "powtórzony source_id"),
        ([one, {**two, "source_id": fallback_id}], "powtórzony source_id"),
        ([one, {**two, "source_id": 8}], "source_id.*1–100"),
    ):
        with pytest.raises(ValueError, match=error):
            export_course_json(glossary(entries), path)
        assert path.read_bytes() == baseline



def test_glossary_format_preflight_preserves_valid_formats_and_last_export(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    base = {"term": "Fikcyjna nazwa", "definition": "**fikcyjna** definicja"}
    target = tmp_path / "manifest.json"

    def glossary(entry):
        item = replace(activity, kind="glossary", resource={"entries": [entry]}, content={})
        return replace(course, sections=(replace(section, activities=(item,)),))

    for entry in (base, *({**base, "format": f} for f in ("html", "markdown", "plain"))):
        accepted = json.loads(export_course_json(glossary(entry), target).read_text(encoding="utf-8"))
        assert accepted["sections"][0]["activities"][0]["resource"]["entries"] == [entry]

    baseline = target.read_bytes()
    for bad in ("md", " markdown ", "", None, 2, ["html"]):
        with pytest.raises(ValueError, match=r"Słownik.*format.*html, markdown lub plain"):
            export_course_json(glossary({**base, "format": bad}), target)
        assert target.read_bytes() == baseline


def test_glossary_term_length_preflight_keeps_last_export(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    target = tmp_path / "manifest.json"

    def glossary(term):
        item = replace(activity, kind="glossary", content={}, resource={
            "entries": [{"term": term, "definition": "Przykładowa definicja"}]
        })
        return replace(course, sections=(replace(section, activities=(item,)),))

    term = "  " + "ą" * 255 + "  "
    baseline = export_course_json(glossary(term), target).read_bytes()
    item = json.loads(baseline)["sections"][0]["activities"][0]
    assert item["resource"]["entries"][0]["term"] == term

    with pytest.raises(ValueError, match=r"Słownik.*hasł[oa].*255 znaków"):
        export_course_json(glossary("  " + "ą" * 256 + "  "), target)
    assert target.read_bytes() == baseline


def test_glossary_entry_limit_matches_publish_plan_without_truncating(tmp_path):
    from dataclasses import replace
    import pytest

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    target = tmp_path / "manifest.json"

    def glossary(count):
        entries = [{"term": f"Hasło {index}", "definition": f"Przykład {index}"}
                   for index in range(1, count + 1)]
        item = replace(activity, kind="glossary", content={}, resource={"entries": entries})
        return replace(course, sections=(replace(section, activities=(item,)),))

    baseline = export_course_json(glossary(500), target).read_bytes()
    item = json.loads(baseline)["sections"][0]["activities"][0]
    entries = item["resource"]["entries"]
    assert len(entries) == 500
    assert [entries[index]["term"] for index in (0, 499)] == ["Hasło 1", "Hasło 500"]

    with pytest.raises(ValueError, match=r"Słownik.*500 haseł"):
        export_course_json(glossary(501), target)
    assert target.read_bytes() == baseline


def test_url_export_matches_planner_without_rewriting_source_or_replacing_last_manifest(tmp_path):
    from dataclasses import replace

    import pytest

    from magic_moodle.moodle_publish import build_publish_plan

    course = _course(tmp_path)
    section = course.sections[0]
    template = section.activities[0]

    def with_url(resource, config):
        activity = replace(template, kind="url", ref="link.yaml", name="Link",
                           resource=resource, config=config, content={})
        return replace(course, sections=[replace(section, activities=[activity])])

    raw = "  https://example.invalid:8443/course?mode=demo#unit  "
    valid = with_url({"url": raw}, {"externalurl": "https://example.invalid/legacy"})
    output = tmp_path / "manifest.json"
    export_course_json(valid, output)
    original = output.read_bytes()
    entry = json.loads(original)["sections"][0]["activities"][0]
    assert entry["resource"]["url"] == raw
    assert build_publish_plan(valid, 1).activities[0]["externalurl"] == raw.strip()

    for malformed in ("lessons/intro", "https://example.invalid/course intro",
                      "https://example.invalid:65536/course"):
        course_with_typo = with_url({"url": malformed}, {"externalurl": raw})
        plan = build_publish_plan(course_with_typo, 1)
        assert not plan.activities
        assert any("bezwzględny adres HTTP lub HTTPS" in warning for warning in plan.warnings)
        with pytest.raises(ValueError, match="bezwzględny adres HTTP lub HTTPS"):
            export_course_json(course_with_typo, output)
        assert output.read_bytes() == original


def test_book_numbering_matches_local_publish_plan_without_replacing_last_manifest(tmp_path):
    import pytest
    import yaml

    from magic_moodle.moodle_publish import build_publish_plan

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    output = tmp_path / "manifest.json"

    def prepare(fields):
        book_data = {"chapters": [{"title": "Rozdział", "content": "<p>Syntetyczna treść.</p>"}]}
        config.write_text(yaml.safe_dump({"book": {**book_data, **fields}}), encoding="utf-8")
        return load_course(source)

    for value in (0, 1, 2, 3):
        course = prepare({"numbering": value})
        assert course_manifest(course)["sections"][0]["activities"][0]["resource"]["numbering"] == value
        assert build_publish_plan(course, 1).activities[0]["numbering"] == value
    default = prepare({})
    export_course_json(default, output)
    original = output.read_bytes()
    assert "numbering" not in json.loads(original)["sections"][0]["activities"][0]["resource"]
    assert build_publish_plan(default, 1).activities[0]["numbering"] == 1

    for value in (-1, 4, True, 1.0, "2", None):
        invalid = prepare({"numbering": value})
        plan = build_publish_plan(invalid, 1)
        assert not plan.activities
        assert any("numbering musi mieć wartość 0, 1, 2 lub 3" in text for text in plan.warnings)
        with pytest.raises(ValueError, match="numbering musi mieć wartość 0, 1, 2 lub 3"):
            export_course_json(invalid, output)
        assert output.read_bytes() == original

def test_json_book_chapter_limit_matches_local_publish_plan(tmp_path):
    import pytest
    import yaml

    from magic_moodle.moodle_publish import build_publish_plan

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    output = tmp_path / "manifest.json"

    def prepare(count):
        chapters = [{"title": f"Rozdział {index}", "content": "<p>Ćwiczenie.</p>"}
                    for index in range(1, count + 1)]
        (book / "book.yaml").write_text(
            yaml.safe_dump({"book": {"chapters": chapters}}), encoding="utf-8")
        return load_course(source)

    ready = prepare(200)
    before = export_course_json(ready, output).read_bytes()
    exported = json.loads(before)["sections"][0]["activities"][0]["resource"]["chapters"]
    planned = build_publish_plan(ready, 1).activities[0]["chapters"]
    expected = [f"Rozdział {index}" for index in range(1, 201)]
    assert [row["title"] for row in exported] == expected
    assert [row["title"] for row in planned] == expected

    oversized = prepare(201)
    plan = build_publish_plan(oversized, 1)
    assert not plan.activities
    assert any("od 1 do 200 rozdziałów" in warning for warning in plan.warnings)
    with pytest.raises(ValueError, match="od 1 do 200 rozdziałów"):
        export_course_json(oversized, output)
    assert output.read_bytes() == before

def test_glossary_plain_preserves_literal_notation_in_local_publish_plan(tmp_path):
    from dataclasses import replace

    from magic_moodle.moodle_publish import build_publish_plan

    course = _course(tmp_path)
    section = course.sections[0]
    activity = section.activities[0]
    definition = "_waga_ & wartość\r\nDrugi wiersz"

    def glossary(format):
        item = replace(activity, kind="glossary", content={}, resource={"entries": [
            {"term": "Notacja", "definition": definition, "format": format}
        ]})
        return replace(course, sections=(replace(section, activities=(item,)),))

    plain = glossary("plain")
    manifest = course_manifest(plain)["sections"][0]["activities"][0]["resource"]["entries"][0]
    assert manifest["definition"] == definition
    plan = build_publish_plan(plain, 1)
    assert not plan.warnings
    assert plan.activities[0]["entries"][0]["definition"] == (
        "<p>_waga_ &amp; wartość<br>\nDrugi wiersz</p>"
    )
    markdown = build_publish_plan(glossary("markdown"), 1)
    assert "<em>waga</em>" in markdown.activities[0]["entries"][0]["definition"]

def test_glossary_intro_preflight_matches_plan_and_preserves_manifest(tmp_path):
    from dataclasses import replace

    import pytest

    from magic_moodle.moodle_publish import build_publish_plan

    course = _course(tmp_path)
    section = course.sections[0]
    activity = section.activities[0]
    output = tmp_path / "manifest.json"

    def glossary(extra):
        item = replace(activity, kind="glossary", content={}, resource={
            "entries": [{"term": "Przykład", "definition": "<p>Treść.</p>"}],
            **extra,
        })
        return replace(course, sections=(replace(section, activities=(item,)),))

    absent = glossary({})
    assert "intro" not in course_manifest(absent)["sections"][0]["activities"][0]["resource"]
    assert build_publish_plan(absent, 1).activities
    at_limit = "ą" * 20000
    valid = glossary({"intro": at_limit})
    original = export_course_json(valid, output).read_bytes()
    assert json.loads(original)["sections"][0]["activities"][0]["resource"]["intro"] == at_limit
    assert build_publish_plan(valid, 1).activities

    for value in (None, 42, at_limit + "ć"):
        invalid = glossary({"intro": value})
        plan = build_publish_plan(invalid, 1)
        assert not plan.activities
        assert any("intro musi być tekstem do 20 000 znaków" in warning for warning in plan.warnings)
        with pytest.raises(ValueError, match="intro musi być tekstem do 20 000 znaków"):
            export_course_json(invalid, output)
        assert output.read_bytes() == original


def _check_quiz_or_file_intro_preflight(tmp_path, kind):
    from dataclasses import replace

    import pytest

    from magic_moodle.moodle_publish import build_publish_plan

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    output = tmp_path / "manifest.json"
    if kind == "quiz":
        content = {"questions.gift": "::Q::Fikcyjne pytanie? {=Tak ~Nie}"}
        resource = {"questions_file": "questions.gift"}
    else:
        content = {"synthetic.txt": "c3ludGV0eWN6bmUK"}
        resource = {}

    def prepare(extra):
        item = replace(activity, kind=kind, content=content, resource={**resource, **extra})
        return replace(course, sections=(replace(section, activities=(item,)),))

    absent = prepare({})
    planned = build_publish_plan(absent, 1)
    assert planned.activities and not planned.warnings
    assert "intro" not in course_manifest(absent)["sections"][0]["activities"][0]["resource"]

    value = "_tekst_\n" + "ą" * (20000 - len("_tekst_\n"))
    valid = prepare({"intro": value})
    original = export_course_json(valid, output).read_bytes()
    item = json.loads(original)["sections"][0]["activities"][0]
    assert item["resource"]["intro"] == value
    assert item["content"] == content
    plan = build_publish_plan(valid, 1)
    assert not plan.warnings and plan.activities

    for malformed in (None, 42, value + "ć"):
        bad = prepare({"intro": malformed})
        rejected = build_publish_plan(bad, 1)
        assert not rejected.activities
        assert any("intro musi być tekstem do 20 000 znaków" in warning for warning in rejected.warnings)
        with pytest.raises(ValueError, match="intro musi być tekstem do 20 000 znaków"):
            export_course_json(bad, output)
        assert output.read_bytes() == original


def test_quiz_intro_preflight_matches_plan_and_preserves_manifest(tmp_path):
    _check_quiz_or_file_intro_preflight(tmp_path, "quiz")


def test_file_intro_preflight_matches_plan_and_preserves_manifest(tmp_path):
    _check_quiz_or_file_intro_preflight(tmp_path, "file")


def test_assignment_intro_preflight_checks_effective_instruction_source(tmp_path):
    from dataclasses import replace

    import pytest

    from magic_moodle.moodle_publish import build_publish_plan

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    output = tmp_path / "manifest.json"
    title = "_Instrukcja_\n"
    at_limit = title + "ą" * (100000 - len(title))

    def assignment(resource, content=None):
        item = replace(activity, kind="assignment", content=content or {}, resource=resource)
        return replace(course, sections=(replace(section, activities=(item,)),))

    absent = assignment({})
    assert build_publish_plan(absent, 1).activities
    assert "intro" not in course_manifest(absent)["sections"][0]["activities"][0]["resource"]
    inline = assignment({"intro": at_limit})
    assert course_manifest(inline)["sections"][0]["activities"][0]["resource"]["intro"] == at_limit
    assert build_publish_plan(inline, 1).activities

    # A configured Markdown file takes precedence over an unused inline value.
    from_file = assignment({"intro": None, "markdown_file": "instructions.md"},
                           {"instructions.md": at_limit})
    original = export_course_json(from_file, output).read_bytes()
    item = json.loads(original)["sections"][0]["activities"][0]
    assert item["content"]["instructions.md"] == at_limit
    assert item["resource"]["intro"] is None
    assert build_publish_plan(from_file, 1).activities

    variants = [
        assignment({"intro": None}),
        assignment({"intro": 42}),
        assignment({"intro": at_limit + "ć"}),
        assignment({"intro": "Valid fallback", "markdown_file": "instructions.md"},
                   {"instructions.md": at_limit + "ć"}),
        assignment({"intro": "Valid fallback", "markdown_file": "instructions.md"},
                   {"instructions.md": 42}),
    ]
    for invalid in variants:
        plan = build_publish_plan(invalid, 1)
        assert not plan.activities
        assert any("intro musi być tekstem do 100 000 znaków" in warning for warning in plan.warnings)
        with pytest.raises(ValueError, match="intro musi być tekstem do 100 000 znaków|ich treść muszą być tekstem"):
            export_course_json(invalid, output)
        assert output.read_bytes() == original


def test_validation_and_export_agree_on_inline_and_file_book_content(tmp_path):
    import pytest
    import yaml
    from magic_moodle.validation import validate_course

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    (book / "chapter.md").write_text("Treść z osobnego pliku.", encoding="utf-8")
    config = book / "book.yaml"
    output = tmp_path / "manifest.json"
    chapters = [
        {"title": "Inline", "content": "Treść przenośna."},
        {"title": "Pusty, ale jawny", "content": ""},
        {"title": "Plik", "content_file": "chapter.md"},
    ]

    def load(chapter_rows):
        config.write_text(yaml.safe_dump({"book": {"chapters": chapter_rows}}), encoding="utf-8")
        return load_course(source)

    course = load(chapters)
    assert validate_course(course).ok
    export_course_json(course, output)
    previous = output.read_bytes()
    assert json.loads(previous)["sections"][0]["activities"][0]["resource"]["chapters"] == chapters

    for invalid in (
        {"title": "Brak tekstu"},
        {"title": "Nie tekst", "content": 7},
        {"title": "Brak pliku", "content_file": "missing.md", "content": "Nie zastępuje pliku."},
        {"title": "Niejawne źródło", "content_file": "", "content": "Również nie zastępuje."},
    ):
        course = load([chapters[0], invalid, chapters[2]])
        errors = validate_course(course).errors
        assert [(err.code, "nr 2" in err.message) for err in errors] == [
            ("BOOK_CHAPTER_CONTENT_MISSING", True),
        ]
        with pytest.raises(ValueError, match="treści rozdziału nr 2"):
            export_course_json(course, output)
        assert output.read_bytes() == previous


def test_validation_rejects_book_count_and_titles_blocking_export(tmp_path):
    import pytest
    import yaml

    from magic_moodle.validation import validate_course

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    output = tmp_path / "manifest.json"

    def load(chapters):
        config.write_text(yaml.safe_dump({"book": {"chapters": chapters}}), encoding="utf-8")
        return load_course(source)

    valid = [{"title": f" {'ą' * 252}{i:03d} ", "content": ""} for i in range(200)]
    course = load(valid)
    assert validate_course(course).ok
    previous = export_course_json(course, output).read_bytes()

    for bad in ([], valid + [{"title": "Nadmiar", "content": ""}]):
        course = load(bad)
        assert [err.code for err in validate_course(course).errors] == ["BOOK_CHAPTER_COUNT_INVALID"]
        with pytest.raises(ValueError, match="listy rozdziałów|200 rozdziałów"):
            export_course_json(course, output)
        assert output.read_bytes() == previous

    for bad_title in (" ", 42, "ą" * 256):
        course = load([valid[0], {"title": bad_title, "content": ""}])
        assert [err.code for err in validate_course(course).errors] == ["BOOK_CHAPTER_TITLE_INVALID"]
        with pytest.raises(ValueError, match="tytuł"):
            export_course_json(course, output)
        assert output.read_bytes() == previous


def test_validation_flags_book_numbering_and_subchapter_options_before_export(tmp_path):
    import pytest
    import yaml

    from magic_moodle.validation import validate_course

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    output = tmp_path / "manifest.json"
    chapters = [{"title": "Rozdział", "content": ""},
                {"title": "Podrozdział", "content": "", "subchapter": True}]

    def load(**overrides):
        config.write_text(yaml.safe_dump({"book": {"chapters": chapters, **overrides}}), encoding="utf-8")
        return load_course(source)

    for value in (0, 1, 2, 3):
        assert validate_course(load(numbering=value)).ok
    default = load()
    assert validate_course(default).ok
    previous = export_course_json(default, output).read_bytes()

    variants = [
        ({"numbering": value}, "BOOK_NUMBERING_INVALID", "numbering")
        for value in (-1, 4, True, 1.0, "2", None)
    ] + [
        ({"chapters": [{**chapters[0], "subchapter": value}, chapters[1]]}, code, error)
        for value, code, error in (
            (True, "BOOK_FIRST_CHAPTER_NESTED", "pierwszy rozdział"),
            ("false", "BOOK_SUBCHAPTER_INVALID", "subchapter"),
            (0, "BOOK_SUBCHAPTER_INVALID", "subchapter"),
        )
    ] + [
        ({"chapters": [chapters[0], {**chapters[1], "subchapter": None}]},
         "BOOK_SUBCHAPTER_INVALID", "subchapter")
    ]
    for options, code, error in variants:
        course = load(**options)
        assert [finding.code for finding in validate_course(course).errors] == [code]
        with pytest.raises(ValueError, match=error):
            export_course_json(course, output)
        assert output.read_bytes() == previous


def test_validation_and_export_agree_on_explicit_book_chapter_ids(tmp_path):
    import pytest
    import yaml

    from magic_moodle.validation import validate_course

    source = tmp_path / "source"
    book = _source_with_file_activity(source, "book")
    book.mkdir()
    config = book / "book.yaml"
    output = tmp_path / "manifest.json"
    first = {"title": "Ten sam tytuł", "content": "", "id": "stary-1"}
    second = {"title": "Ten sam tytuł", "content": "Drugi rozdział", "id": "stary-1"}

    def load(chapters):
        config.write_text(yaml.safe_dump({"book": {"chapters": chapters}}), encoding="utf-8")
        return load_course(source)

    # Export allows duplicate titles and preserves an explicitly supplied ID
    # (including surrounding whitespace) when the effective keys differ.
    for field in (" oddzielny_2 ", None):
        chapters = [first, {**second, "source_id": field}]
        good = load(chapters)
        assert validate_course(good).ok
        previous = export_course_json(good, output).read_bytes()
        assert json.loads(previous)["sections"][0]["activities"][0]["resource"]["chapters"] == chapters

    for chapter, finding, message in (
        (second, "BOOK_CHAPTER_SOURCE_ID_DUPLICATE", "powtórzony source_id"),
        ({**second, "source_id": " stary-1 "}, "BOOK_CHAPTER_SOURCE_ID_DUPLICATE", "powtórzony source_id"),
        ({**second, "source_id": ""}, "BOOK_CHAPTER_SOURCE_ID_INVALID", "source_id rozdziału nr 2"),
        ({**second, "source_id": "spacja w środku"}, "BOOK_CHAPTER_SOURCE_ID_INVALID", "source_id rozdziału nr 2"),
        ({**second, "source_id": 5}, "BOOK_CHAPTER_SOURCE_ID_INVALID", "source_id rozdziału nr 2"),
        ({**second, "source_id": "x" * 101}, "BOOK_CHAPTER_SOURCE_ID_INVALID", "source_id rozdziału nr 2"),
    ):
        bad = load([first, chapter])
        errors = validate_course(bad).errors
        assert [(err.code, "nr 2" in err.message) for err in errors] == [(finding, True)]
        with pytest.raises(ValueError, match=message):
            export_course_json(bad, output)
        assert output.read_bytes() == previous


def test_quiz_validation_matches_export_for_empty_and_malformed_banks(tmp_path):
    import pytest
    from magic_moodle.validation import validate_course

    root = tmp_path / "synthetic"
    quiz = _source_with_file_activity(root, "quiz")
    quiz.mkdir()
    (quiz / "quiz.yaml").write_text("questions_file: bank.txt\n", encoding="utf-8")
    questions = quiz / "bank.txt"
    output = tmp_path / "manifest.json"
    valid = "\ufeff// comment\r\n::synth::Synthetic question? {=Yes ~No}\r\n"
    questions.write_bytes(valid.encode())
    good = load_course(root)
    assert validate_course(good).ok
    previous = export_course_json(good, output).read_bytes()
    assert json.loads(previous)["sections"][0]["activities"][0]["content"]["bank.txt"] == valid
    for data, code, error in (
        ("\ufeff \n", "QUIZ_QUESTIONS_EMPTY", "pusty plik pytań"),
        ("\ufeff// comment\n$CATEGORY: Example\n", "QUIZ_QUESTIONS_EMPTY", "pusty plik pytań"),
        ("::secret-fixture::Synthetic question {=Yes ~No", "QUIZ_GIFT_INVALID", "błąd składni"),
    ):
        questions.write_text(data, encoding="utf-8")
        course = load_course(root)
        findings = validate_course(course).errors
        assert [x.code for x in findings] == [code]
        assert "bank.txt" in findings[0].message and "secret-fixture" not in findings[0].message
        with pytest.raises(ValueError, match=error):
            export_course_json(course, output)
        assert output.read_bytes() == previous


def test_assignment_validation_matches_export_for_effective_instructions(tmp_path):
    import pytest
    import yaml
    from magic_moodle.validation import validate_course

    root = tmp_path / "synthetic"
    task = _source_with_file_activity(root, "assignment")
    task.mkdir()
    output = tmp_path / "manifest.json"
    cfg = task / "assignment.yaml"

    def load(config):
        cfg.write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
        return load_course(root)

    inline = load({"intro": "Ćwiczenie fikcyjne."})
    assert not any(x.code.startswith("ASSIGNMENT_") for x in validate_course(inline).findings)
    previous = export_course_json(inline, output).read_bytes()

    (task / "instructions.md").write_text("", encoding="utf-8")
    good = load({"intro": None, "markdown_file": "instructions.md"})
    assert validate_course(good).ok
    assert export_course_json(good, output).is_file()
    previous = output.read_bytes()
    (task / "instructions.md").write_text("x" * 100_001, encoding="utf-8")
    for config, issue, message in (
        ({"intro": "Rezerwa", "markdown_file": "absent.md"}, "ASSIGNMENT_INSTRUCTIONS_MISSING", "nie wczytano"),
        ({"intro": "Rezerwa", "markdown_file": 3}, "ASSIGNMENT_INSTRUCTIONS_REF_INVALID", "niepustym tekstem"),
        ({"intro": "Rezerwa", "markdown_file": "instructions.md"}, "ASSIGNMENT_INTRO_INVALID", "100 000"),
        ({"intro": False}, "ASSIGNMENT_INTRO_INVALID", "100 000"),
    ):
        candidate = load(config)
        assert [x.code for x in validate_course(candidate).errors] == [issue]
        with pytest.raises(ValueError, match=message):
            export_course_json(candidate, output)
        assert output.read_bytes() == previous


def test_glossary_validation_matches_portable_export_preflight(tmp_path):
    import hashlib

    import pytest
    import yaml
    from magic_moodle.validation import validate_course

    root = tmp_path / "synthetic"
    glossary = _source_with_file_activity(root, "glossary")
    glossary.mkdir()
    manifest = tmp_path / "manifest.json"
    first = {"term": "  ŁÓDŹ ", "definition": "Przykład", "format": "plain"}
    second = {"term": "Most", "definition": "Drugi wpis", "id": " stary-2 "}

    def load(entries):
        (glossary / "glossary.yaml").write_text(
            yaml.safe_dump({"glossary": {"entries": entries}}, allow_unicode=True), encoding="utf-8"
        )
        return load_course(root)

    good = load([first, second])
    assert validate_course(good).ok
    previous = export_course_json(good, manifest).read_bytes()
    assert json.loads(previous)["sections"][0]["activities"][0]["resource"]["entries"] == [first, second]

    implicit = "term-" + hashlib.sha256("łódź".encode()).hexdigest()[:32]
    for entries, expected in (
        ([], "GLOSSARY_ENTRIES_MISSING"),
        ([first] * 501, "GLOSSARY_ENTRY_COUNT_INVALID"),
        ([first, {**second, "definition": ""}], "GLOSSARY_ENTRY_INVALID"),
        ([first, {**second, "term": "x" * 256}], "GLOSSARY_TERM_TOO_LONG"),
        ([first, {**second, "format": "unknown"}], "GLOSSARY_ENTRY_FORMAT_INVALID"),
        ([first, {**second, "term": "łódź"}], "GLOSSARY_TERM_DUPLICATE"),
        ([first, {**second, "source_id": "id ze spacją"}], "GLOSSARY_SOURCE_ID_INVALID"),
        ([first, {**second, "source_id": implicit}], "GLOSSARY_SOURCE_ID_DUPLICATE"),
    ):
        candidate = load(entries)
        errors = validate_course(candidate).errors
        assert [x.code for x in errors] == [expected]
        with pytest.raises(ValueError) as exc:
            export_course_json(candidate, manifest)
        assert any(str(exc.value).endswith(x.message) for x in errors)
        assert manifest.read_bytes() == previous


def test_url_validation_uses_export_and_plan_address_precedence(tmp_path):
    import pytest
    import yaml
    from magic_moodle.validation import validate_course
    from magic_moodle.moodle_publish import build_publish_plan

    source = tmp_path / "synthetic"
    _course(source)
    section = source / "sections" / "01"
    config = section / "section.yaml"
    url_config = section / "link.yaml"
    output = tmp_path / "manifest.json"
    good = "https://example.invalid/course"

    def load(resource, module):
        config.write_text(yaml.safe_dump({"id": "s1", "name": "Sekcja", "modules": [
            {"type": "url", "ref": "link.yaml", "name": "Link", **module}
        ]}), encoding="utf-8")
        url_config.write_text(yaml.safe_dump({"url": resource}), encoding="utf-8")
        return load_course(source)

    candidate = load({}, {"externalurl": good})
    assert validate_course(candidate).ok
    assert build_publish_plan(candidate, 1).activities[0]["externalurl"] == good
    previous = export_course_json(candidate, output).read_bytes()

    for resource, fields, finding in (
        ({}, {}, "URL_ADDRESS_MISSING"),
        ({"url": "   "}, {"externalurl": good}, "URL_ADDRESS_MISSING"),
        ({"url": "course/unit"}, {"externalurl": good}, "URL_ADDRESS_INVALID"),
    ):
        bad = load(resource, fields)
        assert [x.code for x in validate_course(bad).errors] == [finding]
        plan = build_publish_plan(bad, 1)
        assert not plan.activities and plan.warnings
        with pytest.raises(ValueError):
            export_course_json(bad, output)
        assert output.read_bytes() == previous


def test_validation_and_export_agree_on_explicit_visibility_flags(tmp_path):
    from dataclasses import replace

    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path)
    section = course.sections[0]
    activity = section.activities[0]
    output = tmp_path / "manifest.json"
    assert validate_course(course).ok
    previous = export_course_json(course, output).read_bytes()

    def change(course_flag, section_flag, activity_flag):
        return replace(course, metadata={**course.metadata, "course": {
            **course.metadata["course"], "visible": course_flag
        }}, sections=(replace(section, visible=section_flag,
                            activities=(replace(activity, config={**activity.config, "visible": activity_flag}),)),))

    for variant, finding in (
        (change("0", 0, False), "COURSE_VISIBILITY_INVALID"),
        (change(False, True, 0), "SECTION_VISIBILITY_INVALID"),
        (change(False, 0, "0"), "ACTIVITY_VISIBILITY_INVALID"),
        (change(False, 0, None), "ACTIVITY_VISIBILITY_INVALID"),
    ):
        assert [x.code for x in validate_course(variant).errors] == [finding]
        with pytest.raises(ValueError, match="visible"):
            export_course_json(variant, output)
        assert output.read_bytes() == previous

    valid = change(False, 0, False)
    assert validate_course(valid).ok
    data = json.loads(export_course_json(valid, output).read_bytes())
    assert data["course"]["metadata"]["course"]["visible"] == 0
    assert data["sections"][0]["visible"] == 0
    assert data["sections"][0]["activities"][0]["config"]["visible"] == 0
    assert valid.metadata["course"]["visible"] is False


def test_validation_and_export_agree_on_single_source_activity_content(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    for kind in ("page", "label", "file"):
        for content, expected in (
            ({}, "SINGLE_SOURCE_CONTENT_MISSING"),
            ({"page.md": "Fikcyjna treść", "extra.md": "Druga treść"}, "SINGLE_SOURCE_CONTENT_MULTIPLE"),
        ):
            candidate = replace(activity, kind=kind, content=content)
            variant = replace(course, sections=(replace(section, activities=(candidate,)),))
            assert [finding.code for finding in validate_course(variant).errors] == [expected]
            with pytest.raises(ValueError, match="brak|dokładnie jeden"):
                export_course_json(variant, destination)
            assert destination.read_bytes() == baseline

        blank = replace(activity, kind=kind, content={"page.md": ""})
        variant = replace(course, sections=(replace(section, activities=(blank,)),))
        assert not validate_course(variant).errors
        assert course_manifest(variant)["sections"][0]["activities"][0]["content"] == {"page.md": ""}


def test_course_validator_checks_short_intro_without_rewriting_source(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    destination = tmp_path / "manifest.json"
    baseline = b'{"previous":true}\n'
    destination.write_bytes(baseline)
    resources = {
        "quiz": ({"questions_file": "questions.gift"}, {"questions.gift": "::Q::Fikcyjne pytanie? {=Tak ~Nie}"}),
        "file": ({}, {"page.md": ""}),
        "glossary": ({"entries": [{"term": "Przykład", "definition": "Treść"}]}, {}),
    }
    for kind, (resource, content) in resources.items():
        def variant(extra):
            item = replace(activity, kind=kind, content=content, resource={**resource, **extra})
            return replace(course, sections=(replace(section, activities=(item,)),))

        at_limit = "ą" * 20_000
        for extra in ({}, {"intro": ""}, {"intro": at_limit}):
            candidate = variant(extra)
            assert not validate_course(candidate).errors
            actual = course_manifest(candidate)["sections"][0]["activities"][0]["resource"]
            assert ("intro" in actual) == ("intro" in extra)
            assert actual.get("intro") == extra.get("intro")

        for intro in (None, True, 0, at_limit + "ć"):
            candidate = variant({"intro": intro})
            assert [x.code for x in validate_course(candidate).errors] == ["ACTIVITY_SHORT_INTRO_INVALID"]
            with pytest.raises(ValueError, match="20 000"):
                export_course_json(candidate, destination)
            assert destination.read_bytes() == baseline


def test_validation_rejects_duplicate_activity_identity_at_the_same_boundary_as_export(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    duplicate = replace(activity, name="Inna nazwa tej samej strony")
    combined = replace(course, sections=(replace(section, activities=(activity, duplicate)),))
    destination = tmp_path / "manifest.json"
    baseline = export_course_json(course, destination).read_bytes()

    err, = validate_course(combined).errors
    assert err.code == "DUPLICATE_ACTIVITY_IDENTITY"
    assert err.path.endswith("section.yaml") and "page.md" in err.message
    with pytest.raises(ValueError, match="Powtórzona aktywność"):
        export_course_json(combined, destination)
    assert destination.read_bytes() == baseline

    distinct_sections = replace(course, sections=(section, replace(section, id="s2")))
    assert not validate_course(distinct_sections).errors
    assert course_manifest(distinct_sections)["statistics"]["activity_count"] == 2


def test_validation_rejects_activity_fields_that_cannot_form_a_manifest(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    for fields, code in (
        ({"kind": " "}, "ACTIVITY_IDENTITY_INVALID"),
        ({"ref": None}, "ACTIVITY_IDENTITY_INVALID"),
        ({"ref": "   "}, "ACTIVITY_IDENTITY_INVALID"),
        ({"name": ""}, "ACTIVITY_NAME_INVALID"),
        ({"name": False}, "ACTIVITY_NAME_INVALID"),
    ):
        candidate = replace(course, sections=(
            replace(section, activities=(replace(activity, **fields),)),
        ))
        assert [x.code for x in validate_course(candidate).errors] == [code]
        with pytest.raises(ValueError, match="niepustym tekstem"):
            course_manifest(candidate)


def test_validation_detects_stale_order_and_malformed_section_summary_before_export(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    first = course.sections[0]
    second = replace(first, id="s2", summary_markdown="")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()

    base = replace(course, sections=(second, first))
    for value in (["s1", "s2"], ["s2", "s2"], ("s2", "s1"), None):
        invalid = replace(base, metadata={**base.metadata, "source_section_order": value})
        assert [x.code for x in validate_course(invalid).errors] == ["COURSE_SECTION_ORDER_INVALID"]
        with pytest.raises(ValueError, match="source_section_order"):
            export_course_json(invalid, dest)
        assert dest.read_bytes() == baseline

    valid = replace(base, metadata={**base.metadata, "source_section_order": ["s2", "s1"]})
    assert not validate_course(valid).errors
    snapshot = course_manifest(valid)
    assert [row["id"] for row in snapshot["sections"]] == ["s2", "s1"]
    assert snapshot["sections"][0]["summary_markdown"] == ""

    bad_summary = replace(valid, sections=(replace(second, summary_markdown=0), first))
    assert [x.code for x in validate_course(bad_summary).errors] == ["SECTION_SUMMARY_INVALID"]
    with pytest.raises(ValueError, match="summary_markdown"):
        export_course_json(bad_summary, dest)
    assert dest.read_bytes() == baseline


def test_validation_rejects_malformed_section_model_before_export(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    for sections, code, message in (
        (None, "COURSE_SECTIONS_INVALID", "listą sekcji"),
        ({"s1": section}, "COURSE_SECTIONS_INVALID", "listą sekcji"),
        (("Sekcja",), "SECTION_INVALID", "musi być sekcją"),
        ((replace(section, id=[]),), "SECTION_ID_INVALID", "Identyfikator"),
        ((replace(section, id=" "),), "SECTION_ID_INVALID", "Identyfikator"),
        ((replace(section, name=False),), "SECTION_NAME_INVALID", "name"),
        ((replace(section, activities=None),), "SECTION_ACTIVITIES_INVALID", "listą aktywności"),
    ):
        candidate = replace(course, sections=sections)
        assert [x.code for x in validate_course(candidate).errors] == [code]
        with pytest.raises(ValueError, match=message):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    tracked = replace(course, sections=(None, section),
                      metadata={**course.metadata, "source_section_order": ["s1"]})
    assert [x.code for x in validate_course(tracked).errors] == ["SECTION_INVALID"]

    valid = replace(course, sections=[replace(section, activities=list(section.activities))])
    assert not validate_course(valid).errors
    assert export_course_json(valid, dest).read_bytes() == baseline


def test_validation_rejects_malformed_course_descriptor_before_export(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    for fields, code, message in (
        ({"full_name": " "}, "COURSE_NAME_INVALID", "full_name"),
        ({"short_name": None}, "COURSE_NAME_INVALID", "short_name"),
        ({"description": False}, "COURSE_DESCRIPTION_INVALID", "course.description"),
        ({"metadata": []}, "COURSE_METADATA_INVALID", "course.metadata"),
        ({"metadata": {"course": None}}, "COURSE_METADATA_CONFIG_INVALID", "course.metadata.course"),
        ({"metadata": {"course": []}}, "COURSE_METADATA_CONFIG_INVALID", "course.metadata.course"),
    ):
        candidate = replace(course, **fields)
        findings = validate_course(candidate).errors
        assert [finding.code for finding in findings] == [code]
        assert findings[0].path.endswith("course.yaml")
        with pytest.raises(ValueError, match=message):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    valid = replace(course, description="", metadata={})
    assert not validate_course(valid).errors
    snapshot = course_manifest(valid)
    assert snapshot["course"]["description"] == ""
    assert snapshot["course"]["metadata"] == {}


def test_validation_and_export_agree_on_activity_map_shape(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    for field, value, code, message in (
        ("config", [], "ACTIVITY_CONFIG_INVALID", "config"),
        ("resource", "tekst", "ACTIVITY_RESOURCE_INVALID", "resource"),
        ("content", None, "ACTIVITY_CONTENT_MAP_INVALID", "nazwy źródeł"),
        ("content", {"": "tekst"}, "ACTIVITY_CONTENT_MAP_INVALID", "nazwy źródeł"),
        ("content", {"page.md": 0}, "ACTIVITY_CONTENT_MAP_INVALID", "nazwy źródeł"),
    ):
        candidate = replace(course, sections=(replace(section, activities=(
            replace(activity, **{field: value}),
        )),))
        error, = validate_course(candidate).errors
        assert error.code == code
        assert error.path.endswith("section.yaml") and activity.ref in error.message
        with pytest.raises(ValueError, match=message):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    valid = replace(course, sections=(replace(section, activities=(
        replace(activity, config={}, resource={}, content={"page.md": ""}),
    )),))
    assert not validate_course(valid).errors
    snapshot = course_manifest(valid)["sections"][0]["activities"][0]
    assert snapshot["content"] == {"page.md": ""}


def test_metadata_preflight_matches_json_export_and_preserves_existing_file(tmp_path):
    from dataclasses import replace
    from datetime import date
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    for data, error_type, message in (
        ({"custom": {"nested": [float("inf")]}}, ValueError, "nieskończoności"),
        ({"custom": {7: "liczba", "7": "tekst"}}, ValueError, "Powtórzony klucz"),
        ({"custom": {"nested": [set()]}}, TypeError, "Nieobsługiwany typ"),
    ):
        candidate = replace(course, metadata={**course.metadata, **data})
        error, = validate_course(candidate).errors
        assert error.code == "COURSE_METADATA_JSON_INVALID"
        assert message in error.message
        assert error.path.endswith("course.yaml")
        with pytest.raises(error_type, match=message):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    valid = replace(course, metadata={**course.metadata, "custom": {
        "when": date(2026, 12, 9), "steps": ("pierwszy", "drugi"),
    }})
    assert not validate_course(valid).errors
    snapshot = course_manifest(valid)
    assert snapshot["course"]["metadata"]["custom"] == {
        "when": "2026-12-09", "steps": ["pierwszy", "drugi"],
    }
    assert isinstance(valid.metadata["custom"]["when"], date)


def test_manifest_rejects_circular_metadata_without_replacing_export(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    repeating = {"label": "Wspólny opis"}
    valid = replace(course, metadata={**course.metadata, "one": repeating, "two": [repeating]})
    assert not validate_course(valid).errors
    snapshot = course_manifest(valid)["course"]["metadata"]
    assert snapshot["one"] == snapshot["two"][0] == {"label": "Wspólny opis"}
    assert snapshot["one"] is not snapshot["two"][0]

    parent = {}
    child = [parent]
    parent["child"] = child
    invalid = replace(course, metadata={**course.metadata, "custom": parent})
    issue, = validate_course(invalid).errors
    assert issue.code == "COURSE_METADATA_JSON_INVALID"
    assert "odwołań cyklicznych" in issue.message
    with pytest.raises(ValueError, match="odwołań cyklicznych"):
        export_course_json(invalid, dest)
    assert dest.read_bytes() == baseline


def test_activity_map_values_preflight_agrees_with_atomic_export(tmp_path):
    from dataclasses import replace
    from datetime import date

    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    section = course.sections[0]
    activity = section.activities[0]
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()

    def with_maps(**maps):
        return replace(course, sections=(replace(section, activities=(
            replace(activity, **maps),
        )),))

    cycle = {}
    cycle["self"] = cycle
    for field in ("config", "resource"):
        for bad, kind, message in (
            ({"nested": [float("nan")]}, ValueError, "NaN"),
            ({"nested": {7: 1, "7": 2}}, ValueError, "Powtórzony klucz"),
            ({"nested": [set()]}, TypeError, "Nieobsługiwany typ"),
            ({"nested": cycle}, ValueError, "odwołań cyklicznych"),
        ):
            candidate = with_maps(**{field: bad})
            issue, = validate_course(candidate).errors
            assert issue.code == "ACTIVITY_MANIFEST_JSON_INVALID"
            assert field in issue.message and message in issue.message
            assert issue.path.endswith("section.yaml")
            with pytest.raises(kind, match=message):
                export_course_json(candidate, dest)
            assert dest.read_bytes() == baseline

    common = {"when": date(2026, 12, 10), "labels": ("a", "b")}
    valid = with_maps(config={"custom": common}, resource={"custom": common})
    assert not validate_course(valid).errors
    snapshot = course_manifest(valid)["sections"][0]["activities"][0]
    assert snapshot["config"]["custom"] == snapshot["resource"]["custom"] == {
        "when": "2026-12-10", "labels": ["a", "b"],
    }
    assert snapshot["config"]["custom"] is not snapshot["resource"]["custom"]
    assert isinstance(common["when"], date)


def test_invalid_activity_maps_skip_kind_checks_without_skipping_neighbors(tmp_path, monkeypatch):
    from dataclasses import replace
    from magic_moodle import validation

    course = _course(tmp_path / "course")
    section = course.sections[0]
    for ref in ("broken", "neighbor"):
        (section.path / ref).mkdir()
    activity = section.activities[0]
    broken = replace(activity, kind="url", ref="broken", content={},
                     config={"custom": float("nan")}, resource={"custom": set()})
    neighbor = replace(activity, kind="url", ref="neighbor", content={},
                       config={}, resource={})
    checked = []
    resolve = validation.resolve_activity_url

    def track(resource, config):
        checked.append((resource, config))
        return resolve(resource, config)

    monkeypatch.setattr(validation, "resolve_activity_url", track)
    candidate = replace(course, sections=(replace(section, activities=(broken, neighbor)),))
    errors = validation.validate_course(candidate).errors
    assert [error.code for error in errors] == [
        "ACTIVITY_MANIFEST_JSON_INVALID", "ACTIVITY_MANIFEST_JSON_INVALID", "URL_ADDRESS_MISSING",
    ]
    assert "config" in errors[0].message and "resource" in errors[1].message
    assert checked == [(neighbor.resource, neighbor.config)]


def test_invalid_unicode_in_manifest_metadata_is_reported_before_write(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    invalid_text = chr(0xD800)
    for data in ({"nested": [invalid_text]}, {"nested": {invalid_text: "opis"}}):
        candidate = replace(course, metadata={**course.metadata, "custom": data})
        issue, = validate_course(candidate).errors
        assert issue.code == "COURSE_METADATA_JSON_INVALID"
        assert "UTF-8" in issue.message
        with pytest.raises(ValueError, match="UTF-8"):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    section = course.sections[0]
    activity = section.activities[0]
    for field in ("config", "resource"):
        candidate = replace(course, sections=(replace(section, activities=(
            replace(activity, **{field: {"opis": invalid_text}}),
        )),))
        issue, = validate_course(candidate).errors
        assert issue.code == "ACTIVITY_MANIFEST_JSON_INVALID"
        assert field in issue.message and "UTF-8" in issue.message
        with pytest.raises(ValueError, match="UTF-8"):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    valid = replace(course, metadata={**course.metadata, "custom": {"Żółć": "🍀"}})
    assert not validate_course(valid).errors
    snapshot = export_course_json(valid, dest).read_text(encoding="utf-8")
    assert '"Żółć": "🍀"' in snapshot


def test_invalid_unicode_in_source_name_or_body_is_reported_before_write(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    section = course.sections[0]
    activity = section.activities[0]

    def with_content(content):
        return replace(course, sections=(replace(section, activities=(
            replace(activity, content=content),
        )),))

    invalid = chr(0xD800)
    for content in ({"lesson.md": invalid}, {f"lekcja{invalid}.md": "Treść"}):
        candidate = with_content(content)
        issue, = validate_course(candidate).errors
        assert issue.code == "ACTIVITY_CONTENT_ENCODING_INVALID"
        assert "UTF-8" in issue.message
        assert invalid not in issue.message
        with pytest.raises(ValueError, match="UTF-8") as error:
            export_course_json(candidate, dest)
        assert invalid not in str(error.value)
        assert dest.read_bytes() == baseline

    valid = with_content({"Żółć.md": "Treść 🍀"})
    assert not validate_course(valid).errors
    snapshot = export_course_json(valid, dest).read_text(encoding="utf-8")
    assert '"Żółć.md": "Treść 🍀"' in snapshot


def test_invalid_display_text_is_reported_by_validation_and_manifest(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    section = course.sections[0]
    activity = section.activities[0]
    bad = chr(0xD800)
    probes = [
        (replace(course, **{field: bad}), "COURSE_TEXT_ENCODING_INVALID", field)
        for field in ("full_name", "short_name", "description")
    ] + [
        (replace(course, sections=(replace(section, **{field: bad}),)),
         "SECTION_TEXT_ENCODING_INVALID", field)
        for field in ("name", "summary_markdown")
    ] + [
        (replace(course, sections=(replace(section, activities=(replace(activity, name=bad),)),)),
         "ACTIVITY_TEXT_ENCODING_INVALID", "name")
    ]
    for candidate, code, field in probes:
        issue, = validate_course(candidate).errors
        assert issue.code == code and field in issue.message and "UTF-8" in issue.message
        with pytest.raises(ValueError, match="UTF-8") as exc:
            course_manifest(candidate)
        assert field in str(exc.value) and bad not in str(exc.value)
        with pytest.raises(ValueError, match="UTF-8"):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    valid = replace(course, full_name="Żółć 🍀", sections=(replace(
        section, summary_markdown="Ćwiczenie 🍀", activities=(replace(activity, name="Łódź 🍀"),),
    ),))
    assert not validate_course(valid).errors
    snapshot = json.loads(export_course_json(valid, dest).read_text(encoding="utf-8"))
    assert snapshot["course"]["full_name"] == "Żółć 🍀"
    assert snapshot["sections"][0]["summary_markdown"] == "Ćwiczenie 🍀"
    assert snapshot["sections"][0]["activities"][0]["name"] == "Łódź 🍀"

def test_invalid_identity_encoding_is_reported_before_path_lookup_or_export(tmp_path):
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    course = _course(tmp_path / "course")
    dest = tmp_path / "manifest.json"
    baseline = export_course_json(course, dest).read_bytes()
    section = course.sections[0]
    activity = section.activities[0]
    bad = chr(0xD800)
    probes = [
        (replace(section, id=bad), "SECTION_ID_ENCODING_INVALID", "id"),
        *[(replace(section, activities=(replace(activity, **{field: bad}),)),
           "ACTIVITY_IDENTITY_ENCODING_INVALID", field) for field in ("kind", "ref")],
    ]
    for broken, code, field in probes:
        candidate = replace(course, sections=(broken,))
        issue, = validate_course(candidate).errors
        assert issue.code == code and field in issue.message and "UTF-8" in issue.message
        assert bad not in issue.message
        with pytest.raises(ValueError, match="UTF-8") as exc:
            course_manifest(candidate)
        assert type(exc.value) is ValueError and field in str(exc.value) and bad not in str(exc.value)
        with pytest.raises(ValueError, match="UTF-8"):
            export_course_json(candidate, dest)
        assert dest.read_bytes() == baseline

    actual_name = "Żółć 🍀.md"
    (section.path / "page.md").rename(section.path / actual_name)
    valid = replace(course, sections=(replace(section, id="dział-🍀", activities=(
        replace(activity, ref=actual_name, content={actual_name: "# Treść"}),
    )),))
    assert not validate_course(valid).errors
    snapshot = json.loads(export_course_json(valid, dest).read_text(encoding="utf-8"))
    assert snapshot["sections"][0]["id"] == "dział-🍀"
    assert snapshot["sections"][0]["activities"][0]["ref"] == actual_name


def test_loaded_yaml_section_order_is_rechecked_before_reexport(tmp_path):
    from dataclasses import replace

    import pytest
    from magic_moodle.validation import validate_course

    _course(tmp_path)
    second = tmp_path / "sections" / "02"
    second.mkdir()
    (second / "section.yaml").write_text("id: s2\nname: Druga\n", encoding="utf-8")
    config = tmp_path / "course.yaml"
    config.write_text(config.read_text(encoding="utf-8")
                      + "metadata:\n  source_section_order: [s2, s1]\n", encoding="utf-8")
    loaded = load_course(tmp_path)
    target = tmp_path / "manifest.json"
    export_course_json(loaded, target)
    before = target.read_bytes()
    assert [s["id"] for s in json.loads(before)["sections"]] == ["s2", "s1"]
    assert validate_course(loaded).ok

    # Modifying the in-memory ordering without synchronizing YAML-derived
    # metadata would produce a manifest with contradictory ordering.
    stale = replace(loaded, sections=tuple(reversed(loaded.sections)))
    malformed = replace(loaded, metadata={**loaded.metadata, "metadata": {"source_section_order": "s2"}})
    for candidate in (stale, malformed):
        assert [x.code for x in validate_course(candidate).errors] == ["COURSE_SECTION_ORDER_INVALID"]
        with pytest.raises(ValueError, match=r"metadata\.metadata\.source_section_order"):
            export_course_json(candidate, target)
        assert target.read_bytes() == before

    # A legacy flat declaration cannot take precedence over a stale one
    # loaded from course.yaml; retain and check both when both are present.
    conflict = replace(stale, metadata={**stale.metadata, "source_section_order": ["s1", "s2"]})
    with pytest.raises(ValueError, match=r"metadata\.metadata\.source_section_order"):
        export_course_json(conflict, target)
    assert target.read_bytes() == before


def test_file_snapshot_rejects_malformed_base64_without_replacing_export(tmp_path):
    import base64
    from dataclasses import replace
    import pytest
    from magic_moodle.validation import validate_course

    root = tmp_path / "course"
    source = _source_with_file_activity(root, "file")
    payload = b"\x00\xffsynthetic bytes"
    source.write_bytes(payload)
    course = load_course(root)
    section = course.sections[0]
    activity = section.activities[0]
    target = tmp_path / "manifest.json"
    export_course_json(course, target)
    before = target.read_bytes()

    def with_attachment(value):
        item = replace(activity, content={source.name: value})
        return replace(course, sections=(replace(section, activities=(item,)),))

    for invalid in ("not-base64", "YQ", "YWJj\n", "ł"):
        snapshot = with_attachment(invalid)
        assert [x.code for x in validate_course(snapshot).errors] == ["FILE_CONTENT_BASE64_INVALID"]
        with pytest.raises(ValueError, match="nieprawidłowe kodowanie base64"):
            export_course_json(snapshot, target)
        assert target.read_bytes() == before

    for raw in (payload, b""):
        encoded = base64.b64encode(raw).decode("ascii")
        snapshot = with_attachment(encoded)
        assert validate_course(snapshot).ok
        export_course_json(snapshot, target)
        result = json.loads(target.read_bytes())["sections"][0]["activities"][0]
        assert base64.b64decode(result["content"][source.name], validate=True) == raw
