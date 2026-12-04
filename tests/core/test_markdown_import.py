from pathlib import Path

import pytest

from magic_moodle.loader import load_course
from magic_moodle.markdown_import import (
    MarkdownImportError,
    import_markdown_course,
    parse_outline,
    split_markdown_chapters,
)


def _source_tree(tmp_path: Path) -> Path:
    source_dir = tmp_path / "source"
    source_dir.mkdir()
    (source_dir / "course.md").write_text(
        "# Kurs testowy\n\n## Moduł 1. Wstęp\n\n"
        "### 1.1. Anatomia\n\n### 1.2. Fizjologia\n",
        encoding="utf-8",
    )
    (source_dir / "1_1_anatomia.md").write_text(
        "# Anatomia\n\nTreść.\n", encoding="utf-8"
    )
    return source_dir / "course.md"


def test_parse_outline_maps_only_matching_source_files(tmp_path):
    source = _source_tree(tmp_path)
    topics = parse_outline(source)[0].topics
    assert [topic.number for topic in topics] == ["1.1", "1.2"]
    assert topics[0].source.name == "1_1_anatomia.md"
    assert topics[1].source is None


def test_import_generates_loader_compatible_book_and_report(tmp_path):
    source = _source_tree(tmp_path)
    destination = tmp_path / "generated"
    report = import_markdown_course(source, destination, title="Kurs testowy", short_name="TEST")
    course = load_course(destination)

    assert course.full_name == "Kurs testowy"
    assert course.section_count == 1
    assert course.activity_count == report["activities_created"] == 1
    assert course.activity_types == {"book": 1}
    assert report["missing_topics"][0]["topic"] == "1.2"
    assert report["mbz_status"] == "not_generated"
    assert (destination / "import-report.json").is_file()


def test_import_refuses_nonempty_destination_and_source_inside_destination(tmp_path):
    source = _source_tree(tmp_path)
    destination = tmp_path / "occupied"
    destination.mkdir()
    (destination / "keep.txt").write_text("keep", encoding="utf-8")
    with pytest.raises(MarkdownImportError, match="nie jest pusty"):
        import_markdown_course(source, destination)
    with pytest.raises(MarkdownImportError, match="wewnątrz źródeł"):
        import_markdown_course(source, source.parent / "nested")


def test_split_markdown_chapters_preserves_content_and_fenced_headings():
    markdown = (
        "# Temat główny\n\nWprowadzenie.\n\n"
        "## Pierwszy podrozdział\n\nTreść pierwsza.\n\n"
        "```md\n## Nagłówek w kodzie\n```\n\n"
        "### Szczegół\nTreść szczegółowa.\n\n"
        "## Drugi podrozdział\nTreść druga.\n"
    )
    chapters = split_markdown_chapters(markdown, "1.1. Temat główny")
    assert [chapter[0] for chapter in chapters] == [
        "1.1. Temat główny", "Pierwszy podrozdział", "Drugi podrozdział"
    ]
    assert [chapter[2] for chapter in chapters] == [False, True, True]
    assert "".join(chapter[1] for chapter in chapters) == markdown


def test_import_copies_local_assets_and_rewrites_references(tmp_path):
    source = _source_tree(tmp_path)
    source_dir = source.parent
    (source_dir / "media").mkdir()
    (source_dir / "media" / "diagram.png").write_bytes(b"PNGDATA")
    (source_dir / "1_1_anatomia.md").write_text(
        "![Schemat](media/diagram.png)\n", encoding="utf-8"
    )

    destination = tmp_path / "generated-assets"
    report = import_markdown_course(source, destination)
    activity = load_course(destination).sections[0].activities[0]
    chapter_content = "".join(
        activity.content[chapter["content_file"]]
        for chapter in activity.resource["chapters"]
    )
    assert "assets/media/diagram.png" in chapter_content
    asset = (
        destination / "sections" / "01-modul-wstep" / activity.ref
        / "chapters" / "assets" / "media" / "diagram.png"
    )
    assert asset.read_bytes() == b"PNGDATA"
    assert report["assets"]["copied"] == 1


def test_imported_course_is_hidden_and_missing_topics_block_publish(tmp_path):
    from magic_moodle.moodle_publish import build_publish_plan, publish_course
    from magic_moodle.moodle_api import MoodleAPIError

    destination = tmp_path / "draft"
    import_markdown_course(_source_tree(tmp_path), destination)
    course = load_course(destination)
    plan = build_publish_plan(course, 2)
    assert plan.course["visible"] == 0
    assert any("brak 1 tematów" in warning for warning in plan.warnings)
    with pytest.raises(MoodleAPIError, match="Publikacja zatrzymana"):
        publish_course(None, course, 2, dry_run=True)


def test_catechesis_chapter_number_independent_of_module(tmp_path):
    source = tmp_path / "course.md"
    source.write_text("## Tom 1\n## Moduł 2. Wiara\n### Rozdział 6. Prawo\n#### 6.1. Definicje\n#### 6.2. Praktyka\n", encoding="utf-8")
    (tmp_path / "06_00_prawo.md").write_text("Overview", encoding="utf-8")
    (tmp_path / "06_01_definicje.md").write_text("Lesson", encoding="utf-8")
    module = parse_outline(source)[0]
    assert module.number == 2
    assert [topic.number for topic in module.topics] == ["6.0", "6.1", "6.2"]
    assert [topic.source is not None for topic in module.topics] == [True, True, False]


def test_naturopathy_reports_modules_without_detailed_outlines(tmp_path):
    source = tmp_path / "course.md"
    source.write_text("### Rok I · Semestr I\n- **Moduł 1:** Podstawy\n- **Moduł 2:** Biologia\n## Moduł 1 — szczegółowy spis treści i postęp\n- **1.1.** [Historia](1_1_historia.md) — status\n- **1.2.** Filozofia — do opracowania\n", encoding="utf-8")
    (tmp_path / "1_1_historia.md").write_text("Lesson", encoding="utf-8")
    (tmp_path / "2_0_placeholder.md").write_text("Not a plan", encoding="utf-8")
    a, b = parse_outline(source)
    assert a.topics[0].title == "Historia"
    assert a.topics[0].source.name == "1_1_historia.md"
    assert a.topics[1].source is None
    assert b.topics[0].source is None
    assert b.topics[0].number == "2.0"


def test_repeated_module_numbers_fail_before_writing(tmp_path):
    source = tmp_path / "course.md"
    source.write_text("## Moduł 1. A\n### 1.1. A\n## Moduł 1. B\n### 1.2. B\n", encoding="utf-8")
    with pytest.raises(MarkdownImportError, match="Powtórzony numer modułu"):
        parse_outline(source)


def test_module_selection_requires_distinct_explicit_shortname(tmp_path):
    source = _source_tree(tmp_path)
    dest = tmp_path / "generated"
    with pytest.raises(MarkdownImportError, match="nazwy skróconej"):
        import_markdown_course(source, dest, module_numbers=(1,))
    with pytest.raises(MarkdownImportError, match="nieznany"):
        import_markdown_course(source, dest, short_name="TEST-M2", module_numbers=(2,))
    assert not dest.exists()


def test_large_outline_preserved_without_oversized_description(tmp_path):
    source = _source_tree(tmp_path)
    original = source.read_text() + "\n" + ("opis " * 22000)
    source.write_text(original, encoding="utf-8")
    dest = tmp_path / "generated"
    import_markdown_course(source, dest)
    assert (dest / "course.md").read_text() == original
    assert len(load_course(dest).description) < 100000
