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


@pytest.mark.parametrize("nested", [False, True])
def test_import_explains_file_blocking_destination_without_clobbering(tmp_path, nested):
    source = _source_tree(tmp_path)
    occupied = tmp_path / "existing-file"
    occupied.write_bytes(b"keep this existing object\n")
    destination = occupied / "generated" if nested else occupied
    with pytest.raises(MarkdownImportError, match="nie jest katalogiem"):
        import_markdown_course(source, destination)
    assert occupied.read_bytes() == b"keep this existing object\n"


def test_outline_ignores_example_headings_and_keeps_real_modules(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Demo\n\n## Moduł 1. Pierwszy\n\n"
        "```markdown\n## Moduł 9. Przykład\n### 9.1. Tylko kod\n"
        "``` not-a-closing-fence\n### 9.2. Nadal kod\n```\n\n"
        "### 1.1. Rzeczywisty temat\n\n"
        "    ## Moduł 8. Wcięty przykład\n    ### 8.1. Przykład\n\n"
        "## Moduł 2. Drugi\n\n### 2.1. Drugi temat\n",
        encoding="utf-8",
    )
    outline = parse_outline(source)
    assert [(m.number, [t.number for t in m.topics]) for m in outline] == [
        (1, ["1.1"]), (2, ["2.1"])
    ]


def test_book_does_not_split_or_copy_links_from_unclosed_code_examples(tmp_path):
    source = _source_tree(tmp_path)
    (source.parent / "example.csv").write_text("only shown in code\n", encoding="utf-8")
    (source.parent / "real.csv").write_text("actual resource\n", encoding="utf-8")
    markdown = (
        "# Temat\n\n```markdown\n``` not-a-closing-fence\n"
        "## Przykład w kodzie\n[przykład](example.csv)\n```\n\n"
        "    [wcięty przykład](example.csv)\n\n"
        "## C# i przykłady ###\n[pobierz](real.csv)\n"
    )
    chapters = split_markdown_chapters(markdown, "Temat")
    assert [chapter[0] for chapter in chapters] == ["Temat", "C# i przykłady"]
    assert "".join(chapter[1] for chapter in chapters) == markdown

    (source.parent / "1_1_anatomia.md").write_text(markdown, encoding="utf-8")
    report = import_markdown_course(source, tmp_path / "converted")
    copied = report["activities"][0]["assets"]["copied"]
    assert [asset["source"] for asset in copied] == ["real.csv"]
    activity = load_course(tmp_path / "converted").sections[0].activities[0]
    contents = "\n".join(activity.content.values())
    assert contents.count("(example.csv)") == 2
    assert "(assets/real.csv)" in contents


def test_chapter_offsets_preserve_crlf_and_unicode_separators():
    source = "# Wstęp\r\nA\u2028B\r\n\r\n## Dalszy temat\r\nTreść\r\n"
    result = split_markdown_chapters(source, "Temat")
    assert result == [
        ("Temat", "# Wstęp\r\nA\u2028B\r\n\r\n", False),
        ("Dalszy temat", "## Dalszy temat\r\nTreść\r\n", True),
    ]


def test_book_does_not_package_linked_question_banks(tmp_path):
    source = _source_tree(tmp_path)
    bank = source.parent / "question-bank"
    bank.mkdir()
    (bank / "answer-key.csv").write_text("practice-only-token\n", encoding="utf-8")
    (source.parent / "quick.GIFT").write_text("practice-gift-token\n", encoding="utf-8")
    (source.parent / "worksheet.csv").write_text("public-exercise\n", encoding="utf-8")
    (source.parent / "1_1_anatomia.md").write_text(
        "[klucz](question%2Dbank/answer-key.csv#q1)\n"
        "[bank](quick.GIFT?check=1)\n"
        "[ćwiczenie](worksheet.csv)\n",
        encoding="utf-8",
    )
    destination = tmp_path / "converted"
    report = import_markdown_course(source, destination)
    assert [a["source"] for a in report["activities"][0]["assets"]["copied"]] == [
        "worksheet.csv"
    ]
    assert len(report["assets"]["rejected"]) == 2
    assert {a["reason"] for a in report["assets"]["rejected"]} == {"assessment_source"}
    assert not list(destination.rglob("answer-key.csv"))
    assert not list(destination.rglob("quick.GIFT"))
    activity = load_course(destination).sections[0].activities[0]
    content = "\n".join(activity.content.values())
    assert "[klucz](#)" in content and "[bank](#)" in content
    assert "(assets/worksheet.csv)" in content


def test_setext_h2_and_atx_h2_share_book_boundaries_without_rewriting():
    source = (
        "# Wstęp\r\n\r\n"
        "Pierwsza linia\r\ndruga linia\r\n----------\r\nTreść\r\n\r\n"
        "### Szczegół\r\nOpis.\r\n\r\n"
        "## Następny etap ##\r\nPodsumowanie.\r\n"
    )
    chapters = split_markdown_chapters(source, "Temat")
    assert [row[0] for row in chapters] == ["Temat", "Pierwsza linia druga linia", "Następny etap"]
    assert [row[2] for row in chapters] == [False, True, True]
    assert "".join(row[1] for row in chapters) == source


def test_setext_headings_inside_examples_are_not_book_boundaries():
    source = (
        "Tytuł najwyższego poziomu\n=======================\n\n"
        "```md\nPrzykład w kodzie\n----------------\n```\n\n"
        "> Przykład w cytacie\n> -------------------\n\n"
        "Samodzielna reguła:\n\n---\n\n"
        "Rzeczywista sekcja\n-------------------\nTreść.\n"
    )
    chapters = split_markdown_chapters(source, "Temat")
    assert [row[0] for row in chapters] == ["Temat", "Rzeczywista sekcja"]
    assert "Przykład w kodzie" in chapters[0][1]
    assert "Przykład w cytacie" in chapters[0][1]
    assert "\n\n---\n\n" in chapters[0][1]
    assert "".join(row[1] for row in chapters) == source


def test_import_setext_chapters_survive_load_and_local_json_manifest(tmp_path):
    from magic_moodle.course_export import course_manifest

    source = _source_tree(tmp_path)
    lesson = "Wprowadzenie.\n\nPodstawy\n--------\nTreść.\n\n## Powtórzenie\nRaz jeszcze.\n"
    (source.parent / "1_1_anatomia.md").write_text(lesson, encoding="utf-8")
    target = tmp_path / "setext-book"
    report = import_markdown_course(source, target)
    loaded = load_course(target)
    activity = loaded.sections[0].activities[0]
    assert [x["title"] for x in activity.resource["chapters"]] == ["1.1. Anatomia", "Podstawy", "Powtórzenie"]
    assert "".join(activity.content[x["content_file"]] for x in activity.resource["chapters"]) == lesson
    section = course_manifest(loaded)["sections"][0]
    assert section["summary_markdown"] == (loaded.sections[0].path / "section.md").read_text(encoding="utf-8")
    assert "brak pliku treści" in section["summary_markdown"]
    book = section["activities"][0]
    assert [x["title"] for x in book["resource"]["chapters"]] == ["1.1. Anatomia", "Podstawy", "Powtórzenie"]
    assert report["missing_topics"][0]["topic"] == "1.2"


def test_outline_uses_setext_modules_and_normalizes_atx_closers(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Test\n\n"
        "## Moduł 1. Pierwszy ##\n\n### 1.1. Anatomia ###\n\n"
        "> Moduł 8. Przykład\n> -----------------\n\n"
        "```md\nModuł 9. Przykład\n-----------------\n```\n\n"
        "Moduł 2. Drugi\n--------------\n\n### 2.1. Powtórzenie ####\n",
        encoding="utf-8",
    )
    (source.parent / "2_1_powtorzenie.md").write_text("Powtórka.\n", encoding="utf-8")
    modules = parse_outline(source)
    assert [(m.number, m.title) for m in modules] == [(1, "Pierwszy"), (2, "Drugi")]
    assert [(t.number, t.title) for m in modules for t in m.topics] == [
        ("1.1", "Anatomia"), ("2.1", "Powtórzenie")
    ]
    destination = tmp_path / "setext-modules"
    result = import_markdown_course(source, destination)
    assert result["activities_created"] == 2
    assert result["missing_topics"] == []
    assert load_course(destination).section_count == 2


@pytest.mark.parametrize(
    ("heading", "expected"),
    [
        ("### 1.1. Lekcja bez rodzica", r"Wiersz 3: temat 1\.1.*nie ma nadrzędnego modułu"),
        ("## 1.1. Temat poziomu drugiego", r"Wiersz 3: temat 1\.1.*H3"),
        ("1.1. Temat podkreślony\n----------------------", r"Wiersz 3: temat 1\.1.*H3"),
    ],
)
def test_outline_rejects_lost_numbered_topics_before_writing(tmp_path, heading, expected):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Kurs testowy\n\n"
        + heading + "\n\n## Moduł 1. Wstęp\n\n### 1.2. Poprawny temat\n",
        encoding="utf-8",
    )
    target = tmp_path / "incomplete-import"
    with pytest.raises(MarkdownImportError, match=expected):
        import_markdown_course(source, target)
    assert not target.exists()


def test_outline_refuses_duplicate_module_ids_before_writing(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Kurs testowy\n\n## Moduł 1. Pierwszy\n\n### 1.1. Anatomia\n\n"
        "Moduł 01. Drugi\n----------------\n\n### 1.2. Fizjologia\n",
        encoding="utf-8",
    )
    target = tmp_path / "ambiguous-module-id"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 7: powtórzony numer modułu 1"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_outline_preserves_lower_headings_and_literal_examples(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Kurs testowy\n\n> ### 1.9. Przykład\n\n"
        "## Moduł 1. Pierwszy\n\n### 1.1. Anatomia\n\n"
        "#### 1.9. Sekcja wewnętrzna\n",
        encoding="utf-8",
    )
    target = tmp_path / "valid-outline"
    report = import_markdown_course(source, target)
    assert report["activities_created"] == 1
    assert report["missing_topics"] == []

def test_import_reports_numbered_sources_missing_from_outline_in_numeric_order(tmp_path):
    import json

    source = _source_tree(tmp_path)
    for name in ("1_12_kolejna.md", "01_03_pominięta.md", "02_01_inna.md", "notatki.md"):
        (source.parent / name).write_text("# Materiał fikcyjny\n", encoding="utf-8")
    (source.parent / "1_04_katalog.md").mkdir()

    dest = tmp_path / "with-unlisted-lessons"
    report = import_markdown_course(source, dest)
    assert report["unlisted_sources"] == [
        {"topic": "1.3", "source_file": "01_03_pominięta.md", "status": "not_in_outline"},
        {"topic": "1.12", "source_file": "1_12_kolejna.md", "status": "not_in_outline"},
        {"topic": "2.1", "source_file": "02_01_inna.md", "status": "not_in_outline"},
    ]
    assert report["activities_created"] == 1
    assert len(report["missing_topics"]) == 1
    assert load_course(dest).activity_count == 1
    assert json.loads((dest / "import-report.json").read_text())["unlisted_sources"] == report["unlisted_sources"]

def test_import_cli_separates_missing_sources_and_unlisted_files(tmp_path, capsys):
    import json
    from magic_moodle.cli import main

    source = _source_tree(tmp_path)
    (source.parent / "1_3_pominięta.md").write_text("# Próba\n", encoding="utf-8")
    assert main(["import-md-course", str(source), str(tmp_path / "plain")]) == 0
    captured = capsys.readouterr()
    assert "Brakujące pliki treści: 1." in captured.out
    assert "Numerowane pliki poza konspektem: 1." in captured.out
    assert captured.err == ""

    assert main(["import-md-course", str(source), str(tmp_path / "structured"), "--json"]) == 0
    captured = capsys.readouterr()
    report = json.loads(captured.out)
    assert report["unlisted_sources"][0]["source_file"] == "1_3_pominięta.md"
    assert report["missing_topics"][0]["topic"] == "1.2"
    assert captured.err == ""

@pytest.mark.parametrize("heading", ["## **Moduł 1. Wstęp**", "__Moduł 1.__ Wstęp\n---------------"])
def test_outline_imports_emphasized_module_and_topic_numbers(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Demo\n\n" + heading + "\n\n"
        "### **1.1.** _Anatomia_\n\n"
        "### __1.2. Fizjologia__\n\n"
        "### `1.3. Przykład numeracji, nie temat`\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert module.title == "Wstęp"
    assert [(topic.number, topic.title) for topic in module.topics] == [
        ("1.1", "Anatomia"), ("1.2", "Fizjologia")
    ]
    report = import_markdown_course(source, tmp_path / "converted")
    assert report["activities_created"] == 1
    assert [row["topic"] for row in report["missing_topics"]] == ["1.2"]
    assert report["unlisted_sources"] == []


def test_outline_keeps_validation_for_emphasized_topic_at_wrong_level(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Wstęp\n\n## **1.1. Anatomia**\n", encoding="utf-8"
    )
    with pytest.raises(MarkdownImportError, match="temat 1.1 wymaga nagłówka H3"):
        parse_outline(source)

def test_outline_emphasis_does_not_change_book_ids_or_chapter_source(tmp_path):
    from magic_moodle.course_export import course_manifest

    source = _source_tree(tmp_path)
    lesson = "Wprowadzenie.\n\n## **Czytelny nagłówek**\nTreść.\n"
    (source.parent / "1_1_anatomia.md").write_text(lesson, encoding="utf-8")
    plain = tmp_path / "plain"
    plain_report = import_markdown_course(source, plain, title="Demo", short_name="DEMO")
    source.write_text(
        "# Demo\n\n## **Moduł 1. Wstęp**\n\n"
        "### **1.1.** Anatomia\n\n### _1.2. Fizjologia_\n",
        encoding="utf-8",
    )
    emphasized = tmp_path / "emphasized"
    styled_report = import_markdown_course(source, emphasized, title="Demo", short_name="DEMO")
    assert plain_report["activities_created"] == styled_report["activities_created"] == 1
    assert plain_report["missing_topics"] == styled_report["missing_topics"]
    course = load_course(emphasized)
    activity = course.sections[0].activities[0]
    assert "".join(activity.content[x["content_file"]] for x in activity.resource["chapters"]) == lesson
    exported_plain = course_manifest(load_course(plain))
    exported_styled = course_manifest(course)
    assert exported_plain["sections"] == exported_styled["sections"]
    assert exported_plain["statistics"] == exported_styled["statistics"]
    assert exported_styled["course"]["description"] == source.read_text(encoding="utf-8")

def test_import_marks_courses_sections_and_books_as_hidden_drafts(tmp_path):
    import yaml
    from magic_moodle.course_export import course_manifest

    source = _source_tree(tmp_path)
    destination = tmp_path / "generated"
    import_markdown_course(source, destination, title="Kurs próbny", short_name="DRAFT")

    course = load_course(destination)
    assert course.metadata["course"]["visible"] == 0
    assert len(course.sections) == 1
    section = course.sections[0]
    section_config = yaml.safe_load((section.path / "section.yaml").read_text(encoding="utf-8"))
    assert section_config["visible"] == 0
    assert [a.config["visible"] for a in section.activities] == [0]
    exported = course_manifest(course)
    assert exported["course"]["metadata"]["course"]["visible"] == 0
    assert section.visible == 0
    assert exported["sections"][0]["visible"] == 0
    assert exported["sections"][0]["activities"][0]["config"]["visible"] == 0

@pytest.mark.parametrize("boundary", ["# Osobny aneks", "## Dodatkowe informacje", "Dodatkowe informacje\n--------------------"])
def test_numbered_topic_after_outline_boundary_cannot_attach_to_old_module(tmp_path, boundary):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Demo\n\n## Moduł 1. Wstęp\n\n### 1.1. Anatomia\n\n"
        + boundary + "\n\n### 1.2. Nie należy do modułu\n",
        encoding="utf-8",
    )
    target = tmp_path / "misplaced-topic"
    with pytest.raises(MarkdownImportError, match=r"temat 1\.2 nie ma nadrzędnego modułu"):
        import_markdown_course(source, target)
    assert not target.exists()

def test_import_and_json_keep_book_chapter_line_endings(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    lesson_path = source.parent / "1_1_anatomia.md"
    authored = "# Wstęp\r\n\r\nOpis.\r\n\r\n## Dalsza część\n\nZażółć.\r\n"
    lesson_path.write_bytes(authored.encode("utf-8"))
    target = tmp_path / "exact-chapters"
    import_markdown_course(source, target)

    section = load_course(target).sections[0]
    activity = section.activities[0]
    parts = [v["content_file"] for v in activity.resource["chapters"]]
    disk = b"".join((section.path / activity.ref / name).read_bytes() for name in parts)
    assert disk == authored.encode("utf-8")
    exported = json.loads(to_course_json(load_course(target)))["sections"][0]["activities"][0]
    assert "".join(exported["content"][name] for name in parts) == authored

def test_import_and_json_keep_outline_description_line_endings(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    authored = "# Kurs próbny\r\n\r\n## Moduł 1. Wstęp\n\n### 1.1. Anatomia\r\n"
    source.write_bytes(authored.encode("utf-8"))
    target = tmp_path / "exact-description"
    import_markdown_course(source, target)

    assert (target / "course.md").read_bytes() == authored.encode("utf-8")
    manifest = json.loads(to_course_json(load_course(target)))
    assert manifest["course"]["description"] == authored


def test_outline_accepts_utf8_signature_before_first_module(tmp_path):
    source = tmp_path / "course.md"
    source.write_bytes("\ufeff## Moduł 1. Przykład\r\n\r\n### 1.1. Pierwsza lekcja\r\n".encode("utf-8"))
    modules = parse_outline(source)
    assert [(m.number, [topic.number for topic in m.topics]) for m in modules] == [(1, ["1.1"])]


def test_book_splits_first_heading_with_utf8_signature_without_dropping_bytes():
    source = "\ufeff## Pierwszy rozdział\r\nTreść\r\n\r\n## Drugi rozdział\nKoniec"
    chapters = split_markdown_chapters(source, "Tytuł książki")
    assert [title for title, _, _ in chapters] == [
        "Tytuł książki", "Pierwszy rozdział", "Drugi rozdział",
    ]
    assert "".join(body for _, body, _ in chapters) == source


def test_signature_source_survives_import_load_and_local_json_manifest(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    source.write_bytes("\ufeff## Moduł 1. Wstęp\r\n\r\n### 1.1. Anatomia\r\n".encode("utf-8"))
    lesson = "\ufeffPodstawy\r\n--------\r\nTreść.\r\n\r\n## Powtórzenie\nKoniec"
    (source.parent / "1_1_anatomia.md").write_bytes(lesson.encode("utf-8"))
    target = tmp_path / "signature-book"
    report = import_markdown_course(source, target)
    manifest = json.loads(to_course_json(load_course(target)))
    book = manifest["sections"][0]["activities"][0]
    chapters = book["resource"]["chapters"]
    assert report["activities_created"] == 1
    assert [row["title"] for row in chapters] == ["1.1. Anatomia", "Podstawy", "Powtórzenie"]
    assert "".join(book["content"][row["content_file"]] for row in chapters) == lesson


@pytest.mark.parametrize("heading", ["### 1&#46;1. Anatomia", r"### 1\.1\. Anatomia"])
def test_outline_matches_topic_number_from_visible_heading(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł&nbsp;1. Wstęp\n\n" + heading + "\n\n### 1.2. **Fizjologia &amp; ruch**\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert module.title == "Wstęp"
    assert [topic.number for topic in module.topics] == ["1.1", "1.2"]
    assert module.topics[0].source.name == "1_1_anatomia.md"
    assert module.topics[1].title == "Fizjologia & ruch"


def test_outline_does_not_promote_example_number_written_as_inline_code(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Wstęp\n\n### `1.9.` Przykład kodu\n\n### 1.1. Anatomia\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert [topic.number for topic in module.topics] == ["1.1"]


def test_semantically_equivalent_outline_headings_keep_book_identity_in_json(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    plain = "## Moduł 1. Wstęp\n\n### 1.1. Anatomia\n\n### 1.2. Fizjologia\n"
    styled = "## Moduł&nbsp;1. Wstęp\n\n### 1&#46;1. Anatomia\n\n### 1.2. **Fizjologia**\n"
    exported = []
    for label, outline in [("plain", plain), ("styled", styled)]:
        source.write_text(outline, encoding="utf-8")
        target = tmp_path / label
        report = import_markdown_course(source, target, title="Demo", short_name="DEMO")
        assert report["activities_created"] == 1
        assert [x["topic"] for x in report["missing_topics"]] == ["1.2"]
        manifest = json.loads(to_course_json(load_course(target)))
        assert manifest["course"]["description"] == outline
        exported.append(manifest["sections"])

    assert exported[0] == exported[1]
    assert exported[0][0]["visible"] == 0
    assert exported[0][0]["activities"][0]["config"]["visible"] == 0


@pytest.mark.parametrize(("extension", "unlisted_extension"), [("MD", "Md"), ("MARKDOWN", "Markdown")])
def test_import_matches_uppercase_markdown_and_reports_unlisted_lessons(tmp_path, extension, unlisted_extension):
    source = _source_tree(tmp_path)
    lesson = source.parent / "1_1_anatomia.md"
    authored = lesson.read_bytes()
    target_name = source.parent / f"1_1_anatomia.{extension}"
    lesson.rename(target_name)
    (source.parent / f"1_9_other.{unlisted_extension}").write_text("# Osobna lekcja\n", encoding="utf-8")
    (source.parent / "1_2_not_markdown.md.txt").write_text("Not a lesson", encoding="utf-8")
    output = tmp_path / "uppercase-import"
    report = import_markdown_course(source, output)
    assert report["activities_created"] == 1
    assert [row["topic"] for row in report["missing_topics"]] == ["1.2"]
    assert report["unlisted_sources"] == [
        {"topic": "1.9", "source_file": f"1_9_other.{unlisted_extension}", "status": "not_in_outline"},
    ]
    section, = load_course(output).sections
    book, = section.activities
    assert b"".join(
        (section.path / book.ref / chapter["content_file"]).read_bytes()
        for chapter in book.resource["chapters"]
    ) == authored


@pytest.mark.parametrize("extension", ["MD", "markdown"])
def test_import_rejects_duplicate_topics_with_mixed_markdown_extensions(tmp_path, extension):
    source = _source_tree(tmp_path)
    (source.parent / f"01_01_alternate.{extension}").write_text("# Another copy\n", encoding="utf-8")
    output = tmp_path / "duplicate-import"
    with pytest.raises(MarkdownImportError, match=r"Więcej niż jeden plik źródłowy dla tematu 1\.1"):
        import_markdown_course(source, output)
    assert not output.exists()

def test_book_chapter_label_uses_visible_text_but_keeps_lesson_bytes(tmp_path):
    from magic_moodle.course_export import course_manifest

    source = _source_tree(tmp_path)
    lesson = "Wprowadzenie.\r\n\r\n## **Słuchanie** &amp; pauza\r\nTekst.\r\n\r\n## \\*Zapis\\*\r\nTekst drugi.\r\n"
    (source.parent / "1_1_anatomia.md").write_bytes(lesson.encode("utf-8"))
    target = tmp_path / "readable-chapters"
    import_markdown_course(source, target, title="Demo", short_name="DEMO")
    activity = load_course(target).sections[0].activities[0]
    chapters = activity.resource["chapters"]
    assert [chapter["title"] for chapter in chapters[1:]] == ["Słuchanie & pauza", "*Zapis*"]
    assert "".join(activity.content[x["content_file"]] for x in chapters) == lesson
    exported = course_manifest(load_course(target))["sections"][0]["activities"][0]
    assert [x["title"] for x in exported["resource"]["chapters"][1:]] == ["Słuchanie & pauza", "*Zapis*"]

def test_book_label_reads_inline_code_without_rewriting_source(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    lesson = "Wprowadzenie.\r\n\r\n## **Polecenie** `status()` &amp; opis\r\nTreść.\r\n"
    (source.parent / "1_1_anatomia.md").write_bytes(lesson.encode("utf-8"))
    out = tmp_path / "readable-code-title"
    import_markdown_course(source, out, title="Demo", short_name="DEMO")
    manifest = json.loads(to_course_json(load_course(out)))
    book, = manifest["sections"][0]["activities"]
    chapters = book["resource"]["chapters"]
    assert chapters[1]["title"] == "Polecenie status() & opis"
    assert "".join(book["content"][item["content_file"]] for item in chapters) == lesson


def test_book_labels_keep_link_text_without_publishing_link_markup(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    lesson = (
        "Wprowadzenie.\r\n\r\n"
        "## **Zobacz** [opis &amp; `status()`](https://example.test/guide)\r\nTreść.\r\n\r\n"
        "## [Dalsza lektura][refs]\r\nInna treść.\r\n\r\n"
        "[refs]: https://example.test/references\r\n"
    )
    (source.parent / "1_1_anatomia.md").write_bytes(lesson.encode("utf-8"))
    out = tmp_path / "linked-chapter-title"
    import_markdown_course(source, out, title="Demo", short_name="DEMO")
    manifest = json.loads(to_course_json(load_course(out)))
    book, = manifest["sections"][0]["activities"]
    chapters = book["resource"]["chapters"]
    assert [x["title"] for x in chapters[1:]] == ["Zobacz opis & status()", "Dalsza lektura"]
    assert "".join(book["content"][item["content_file"]] for item in chapters) == lesson


def test_outline_does_not_promote_example_number_written_as_a_link(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Przykład\n\n"
        "### [1.9.](https://example.test/guide) Wzór odnośnika\n\n"
        "### 1.1. Rzeczywista lekcja\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert [topic.number for topic in module.topics] == ["1.1"]

def test_outline_recognizes_formatted_setext_module_with_hard_line_break(tmp_path):
    p = tmp_path / "course.md"
    p.write_bytes(("**Moduł 1.**  \r\nNazwa modułu\r\n-----------\r\n"
                   "### 1.1. Lekcja\r\n").encode("utf-8"))
    lesson = tmp_path / "1_1_lekcja.md"
    lesson.write_text("Treść\n", encoding="utf-8")
    (module,) = parse_outline(p)
    assert module.number == 1
    assert module.title == "Nazwa modułu"
    assert module.topics[0].number == "1.1"
    assert module.topics[0].source == lesson


def test_book_label_flattens_hard_line_break_without_altering_chapter_source():
    md = "*Ocena*  \r\n`ABPM` i [źródło](https://example.org)\r\n-----\r\nRozdział.\r\n"
    chapters = split_markdown_chapters(md, "Lekcja")
    assert chapters == [("Lekcja", "", False), ("Ocena ABPM i źródło", md, True)]


def test_book_label_keeps_image_alt_and_link_text_not_url():
    source = (
        "# Wstęp\r\n\r\n"
        "## ![**Schemat** `A`](img/summary.png) i [tabela](appendix.md)\r\n"
        "Opis rozdziału.\r\n"
    )
    parts = split_markdown_chapters(source, "Książka")
    assert [title for title, _, _ in parts] == ["Książka", "Schemat A i tabela"]
    assert "".join(body for _, body, _ in parts) == source


def test_book_heading_with_only_decorative_image_stays_in_current_chapter():
    source = "# Wstęp\n\n## ![](img/divider.png)\n\nTreść.\n"
    assert split_markdown_chapters(source, "Książka") == [("Książka", source, False)]


def test_outline_does_not_promote_example_number_written_as_image_alt(tmp_path):
    source = tmp_path / "course.md"
    source.write_text(
        "## Moduł 1. Moduł\n\n### ![1.2. Przykład](img/example.png)\n"
        "\n### **1.** ![3. Przykład](img/example.png)\n"
        "\n### 1.1. Lekcja\n", encoding="utf-8"
    )
    modules = parse_outline(source)
    assert [topic.number for topic in modules[0].topics] == ["1.1"]


def test_image_heading_label_survives_local_json_with_stable_hidden_book_identity(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    lesson_file = source.parent / "1_1_anatomia.md"
    body = "\r\nTreść.\r\n"
    headings = ("## Schemat A", "## ![Schemat A](https://example.test/diagram.png)")
    snapshots = []
    for index, heading in enumerate(headings):
        lesson = "Wprowadzenie.\r\n\r\n" + heading + body
        lesson_file.write_bytes(lesson.encode("utf-8"))
        out = tmp_path / f"export-{index}"
        import_markdown_course(source, out, title="Demo", short_name="DEMO")
        manifest = json.loads(to_course_json(load_course(out)))
        section, = manifest["sections"]
        book, = section["activities"]
        chapters = book["resource"]["chapters"]
        assert [x["title"] for x in chapters] == ["1.1. Anatomia", "Schemat A"]
        assert "".join(book["content"][x["content_file"]] for x in chapters) == lesson
        assert manifest["course"]["metadata"]["course"]["visible"] == 0
        assert section["visible"] == book["config"]["visible"] == 0
        assert not manifest["compatibility"]["moodle_importable"]
        snapshots.append((section["id"], book["ref"], chapters))
    assert snapshots[0] == snapshots[1]


def test_decorative_icons_do_not_create_empty_chapters_in_local_export(tmp_path):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    lesson = (
        "Wprowadzenie.\r\n\r\n"
        "## ![](https://example.test/first.png) [![](https://example.test/second.png)](https://example.test/guide)\r\n"
        "Treść w rozdziale głównym.\r\n\r\n"
        "## Rozdział z nazwą\r\nKoniec.\r\n"
    )
    (source.parent / "1_1_anatomia.md").write_bytes(lesson.encode("utf-8"))
    out = tmp_path / "export-decorative"
    import_markdown_course(source, out, title="Demo", short_name="DEMO")
    manifest = json.loads(to_course_json(load_course(out)))
    book, = manifest["sections"][0]["activities"]
    chapters = book["resource"]["chapters"]
    assert [chapter["title"] for chapter in chapters] == ["1.1. Anatomia", "Rozdział z nazwą"]
    assert "first.png" in book["content"][chapters[0]["content_file"]]
    assert "".join(book["content"][chapter["content_file"]] for chapter in chapters) == lesson

@pytest.mark.parametrize("heading", [
    "### **1.1.** [Anatomia](https://example.test/lesson)",
    "### **1.1.** `Anatomia`",
    "### **1.1.** ![**Anatomia**](https://example.test/lesson.png)",
    "### **1.1.** ![](https://example.test/icon.png) Anatomia",
])
def test_outline_accepts_emphasized_number_before_title_with_inline_markup(tmp_path, heading):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    source.write_text(
        "## **Moduł 1.** [Wstęp](https://example.test/start)\n\n"
        "### **[1.9.](https://example.test/example)** Przykład\n\n"
        + heading + "\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert module.title == "Wstęp"
    assert [(topic.number, topic.title) for topic in module.topics] == [("1.1", "Anatomia")]
    target = tmp_path / "mixed-outline"
    report = import_markdown_course(source, target)
    data = json.loads(to_course_json(load_course(target)))
    assert report["activities_created"] == 1
    book, = data["sections"][0]["activities"]
    assert book["resource"]["chapters"][0]["title"] == "1.1. Anatomia"
    assert book["config"]["visible"] == 0


@pytest.mark.parametrize("heading", [
    "### 1.1. [Anatomia](https://example.test/lesson)",
    "### 1.1. `Anatomia`",
    "### 1.1. ![**Anatomia**](https://example.test/lesson.png)",
    "### 1.1. ![](https://example.test/icon.png) Anatomia",
])
def test_outline_plain_number_keeps_visible_title_in_export(tmp_path, heading):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. [Wstęp](https://example.test/start)\n\n"
        "### 1.[9.](https://example.test/example) Przykład\n\n"
        + heading + "\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert module.title == "Wstęp"
    assert [(topic.number, topic.title) for topic in module.topics] == [("1.1", "Anatomia")]
    target = tmp_path / "plain-number"
    report = import_markdown_course(source, target)
    data = json.loads(to_course_json(load_course(target)))
    assert report["activities_created"] == 1
    section, = data["sections"]
    book, = section["activities"]
    assert book["resource"]["chapters"][0]["title"] == "1.1. Anatomia"
    assert book["config"]["visible"] == section["visible"] == 0


@pytest.mark.parametrize("heading", [
    "## **1.1.** [Anatomia](https://example.test/lesson)",
    "## **1.1.** `Anatomia`",
    "## **1.1.** ![Anatomia](https://example.test/lesson.png)",
])
def test_outline_rejects_mixed_title_for_explicit_topic_at_wrong_level(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n" + heading + "\n\n"
        "## Moduł 2. Drugi\n\n### 2.1. Poprawna lekcja\n",
        encoding="utf-8",
    )
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1\.1 wymaga nagłówka H3"):
        import_markdown_course(source, target)
    assert not target.exists()



@pytest.mark.parametrize("heading", [
    "#### 1.1. Anatomia",
    "##### **1.1.** [Anatomia](https://example.test/lesson)",
    "###### **1.1.** `Anatomia`",
])
def test_outline_rejects_lesson_at_h4_through_h6(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n" + heading + "\n\n"
        "## Moduł 2. Drugi\n\n### 2.1. Poprawna lekcja\n",
        encoding="utf-8",
    )
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1\.1 wymaga nagłówka H3"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_outline_does_not_take_subsection_number_or_link_as_misplaced_lesson(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n"
        "#### 1.1.1. Podsekcja\n\n"
        "#### **1.1.2.** [Podsekcja](https://example.test/guide)\n\n"
        "#### [1.9. Przykład](https://example.test/example)\n\n"
        "### 1.2. 2. Część praktyczna\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    assert [(topic.number, topic.title) for topic in module.topics] == [
        ("1.1", "Lekcja"), ("1.2", "2. Część praktyczna")
    ]


@pytest.mark.parametrize("heading", [
    "### Moduł 2. Drugi",
    "### **Moduł 2.** [Drugi](https://example.test/module)",
    "#### **Moduł 2.** `Drugi`",
])
def test_outline_rejects_misleveled_module_instead_of_skipping_it(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n"
        "## Wprowadzenie do dalszej części\n\n" + heading + "\n",
        encoding="utf-8",
    )
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 7: moduł 2 wymaga nagłówka H2"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_outline_keeps_module_like_example_within_existing_lesson(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n"
        "#### Moduł 2. Przykład w treści\n\n"
        "### [Moduł 3. Przykładowy link](https://example.test/module)\n\n"
        "### 1.2. Druga lekcja\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    assert [topic.number for topic in module.topics] == ["1.1", "1.2"]


@pytest.mark.parametrize("heading", [
    "### 1.1 Anatomia",
    "### **1.1** [Anatomia](https://example.test/lesson)",
])
def test_outline_imports_lesson_with_number_followed_by_space_without_period(tmp_path, heading):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n"
        "### [1.9 Przykład](https://example.test/example)\n\n"
        + heading + "\n\n### 1.1.1. Podsekcja\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert [(topic.number, topic.title) for topic in module.topics] == [("1.1", "Anatomia")]
    target = tmp_path / "natural-number"
    report = import_markdown_course(source, target)
    data = json.loads(to_course_json(load_course(target)))
    assert report["activities_created"] == 1
    section, = data["sections"]
    book, = section["activities"]
    assert book["resource"]["chapters"][0]["title"] == "1.1. Anatomia"
    assert book["config"]["visible"] == section["visible"] == 0


def test_outline_reports_wrong_level_for_explicit_number_without_final_period(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n## **1.1** Anat.\n\n"
        "## Moduł 2. Drugi\n\n### 2.1. Lekcja\n",
        encoding="utf-8",
    )
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1\.1 wymaga nagłówka H3"):
        parse_outline(source)


@pytest.mark.parametrize("heading", [
    "### 1.2.3 Podsekcja",
    "#### 1.2.3 Podsekcja",
    "### **1.2.3** [Podsekcja](https://example.test/outline)",
])
def test_three_part_heading_without_final_period_is_not_a_lesson(tmp_path, heading):
    source_dir = tmp_path / "source"
    source_dir.mkdir()
    outline = source_dir / "course.md"
    outline.write_text(
        f"## Moduł 1. Wprowadzenie\n\n{heading}\n\n### 1.2. 3 etapy pracy\n",
        encoding="utf-8",
    )
    (source_dir / "1_2_etapy.md").write_text("Treść niezależnej lekcji.\n", encoding="utf-8")
    report = import_markdown_course(outline, tmp_path / "out")
    assert report["topics_in_outline"] == report["activities_created"] == 1
    assert not report["missing_topics"] and not report["unlisted_sources"]
    assert report["activities"][0]["title"] == "3 etapy pracy"


@pytest.mark.parametrize("heading", [
    "## Moduł 1 Wprowadzenie",
    "Moduł 1 Wprowadzenie\n---------------------",
    "## **Moduł 1** [Wprowadzenie](https://example.test/outline)",
    "## Moduł 1. Wprowadzenie",
])
def test_outline_accepts_module_with_optional_terminal_period(tmp_path, heading):
    root = tmp_path / "source"
    root.mkdir()
    outline = root / "course.md"
    outline.write_text(f"{heading}\n\n### 1.1. Anatomia\n", encoding="utf-8")
    (root / "1_1_anatomia.md").write_text("Treść testu.\n", encoding="utf-8")
    report = import_markdown_course(outline, tmp_path / "out")
    assert report["modules"] == report["activities_created"] == 1
    assert report["sections"] == [{
        "module": 1, "title": "Wprowadzenie", "topics_in_outline": 1, "activities_created": 1
    }]
    assert report["activities"][0]["activity_ref"] == "book-1-1-anatomia"


def test_module_without_period_still_requires_heading_level_two(tmp_path):
    root = tmp_path / "source"
    root.mkdir()
    outline = root / "course.md"
    outline.write_text("### Moduł 1 Wprowadzenie\n\n### 1.1. Anatomia\n", encoding="utf-8")
    with pytest.raises(MarkdownImportError, match=r"Wiersz 1: moduł 1 wymaga nagłówka H2"):
        import_markdown_course(outline, tmp_path / "out")
    assert not (tmp_path / "out").exists()


@pytest.mark.parametrize("heading", [
    "### Moduł 1.2 Uwagi warsztatowe",
    "### **Moduł 1.2** [Uwagi](https://example.test/outline)",
    "## Moduł 1.2. Uwagi",
])
def test_outline_does_not_read_dotted_module_number_as_integer_with_title(tmp_path, heading):
    root = tmp_path / "source"
    root.mkdir()
    outline = root / "course.md"
    outline.write_text(
        f"{heading}\n\n## Moduł 1. 2026 w praktyce\n\n### 1.1 Anatomia\n",
        encoding="utf-8",
    )
    (root / "1_1_anatomia.md").write_text("Treść testu.\n", encoding="utf-8")

    report = import_markdown_course(outline, tmp_path / "out")
    assert report["modules"] == report["activities_created"] == 1
    assert report["sections"] == [{
        "module": 1, "title": "2026 w praktyce", "topics_in_outline": 1, "activities_created": 1
    }]
    assert report["activities"][0]["activity_ref"] == "book-1-1-anatomia"

@pytest.mark.parametrize("heading", ["# 1.2. Druga lekcja", "# **1.2.** [Druga lekcja](https://example.org/)"])
def test_numbered_h1_inside_module_is_reported_instead_of_skipped(tmp_path, heading):
    outline = tmp_path / "course.md"
    outline.write_text("# Kurs próbny\n\n## Moduł 1. Pierwszy\n\n### 1.1. Pierwsza lekcja\n\n" + heading + "\n", encoding="utf-8")
    (tmp_path / "1_1_first.md").write_text("Pierwsza treść.", encoding="utf-8")
    (tmp_path / "1_2_second.md").write_text("Druga treść.", encoding="utf-8")
    with pytest.raises(MarkdownImportError, match=r"temat 1\.2 wymaga nagłówka H3"):
        parse_outline(outline)


def test_numeric_document_title_before_modules_is_not_a_lesson(tmp_path):
    outline = tmp_path / "course.md"
    outline.write_text("# 1.2. Numer w tytule kursu\n\n## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n", encoding="utf-8")
    assert [topic.number for module in parse_outline(outline) for topic in module.topics] == ["1.1"]

def test_import_and_manifest_preserve_explicit_outline_order(tmp_path):
    import yaml
    from magic_moodle.course_export import course_manifest

    source = _source_tree(tmp_path)
    order = [12, 2, 100, 99]
    source.write_text("# Kurs próbny\n\n" + "\n".join(
        f"## Moduł {n}. Temat\n\n### {n}.1. Lekcja\n" for n in order
    ), encoding="utf-8")
    for n in order:
        (source.parent / f"{n}_1_material.md").write_text(f"Treść {n}.", encoding="utf-8")
    destination = tmp_path / "draft"
    report = import_markdown_course(source, destination)
    assert [s["module"] for s in report["sections"]] == order
    course = load_course(destination)
    expected = [str(n) for n in order]
    assert [s.id for s in course.sections] == expected
    assert [s["id"] for s in course_manifest(course)["sections"]] == expected
    assert all(s.visible == 0 and s.activities[0].config["visible"] == 0 for s in course.sections)

    config_path = destination / "course.yaml"
    legacy_config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    legacy_config["metadata"].pop("source_section_order")
    config_path.write_text(yaml.safe_dump(legacy_config), encoding="utf-8")
    assert [s.id for s in load_course(destination).sections] == ["2", "100", "12", "99"]


def test_loader_reports_incomplete_declared_section_order(tmp_path):
    import yaml
    from magic_moodle.loader import CourseLoadError

    source = _source_tree(tmp_path)
    destination = tmp_path / "draft"
    import_markdown_course(source, destination)
    config_path = destination / "course.yaml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    for unsupported in ([], ["2"], ["1", "1"], [1], None):
        config["metadata"]["source_section_order"] = unsupported
        config_path.write_text(yaml.safe_dump(config), encoding="utf-8")
        with pytest.raises(CourseLoadError, match="source_section_order"):
            load_course(destination)


@pytest.mark.parametrize("declared_order", [False, True])
def test_loader_reports_duplicate_normalized_section_identity(tmp_path, declared_order):
    from magic_moodle.loader import CourseLoadError

    root = tmp_path / "draft"
    (root / "sections" / "01-left").mkdir(parents=True)
    (root / "sections" / "02-right").mkdir()
    config = "course:\n  full_name: Kurs testowy\n  short_name: TEST\n"
    if declared_order:
        config += "metadata:\n  source_section_order: ['7', '8']\n"
    (root / "course.yaml").write_text(config, encoding="utf-8")
    (root / "sections" / "01-left" / "section.yaml").write_text(
        "id: 7\nname: Historia\n", encoding="utf-8")
    second = root / "sections" / "02-right" / "section.yaml"
    second.write_text("id: '7'\nname: Historia\n", encoding="utf-8")

    with pytest.raises(CourseLoadError, match=r"powtórzony identyfikator sekcji '7'") as error:
        load_course(root)
    assert "01-left/section.yaml" in str(error.value)
    assert "02-right/section.yaml" in str(error.value)

    second.write_text("id: '8'\nname: Historia\n", encoding="utf-8")
    course = load_course(root)
    assert [(s.id, s.name) for s in course.sections] == [("7", "Historia"), ("8", "Historia")]

def test_book_label_keeps_visible_text_from_inline_emphasis_and_break():
    source = "Wstęp.\r\n\r\n## <em>Pierwszy</em> <strong>krok</strong><br />i sprawdzenie\r\n\r\nTreść.\r\n"
    parts = split_markdown_chapters(source, "Temat")
    assert [title for title, _, _ in parts] == ["Temat", "Pierwszy krok i sprawdzenie"]
    assert "".join(body for _, body, _ in parts) == source


def test_book_label_does_not_remove_escaped_html_literal():
    source = "Przed.\n\n## \\<em> jako przykład\n\nTreść.\n"
    parts = split_markdown_chapters(source, "Temat")
    assert parts[1][0] == "<em> jako przykład"
    assert "".join(body for _, body, _ in parts) == source


@pytest.mark.parametrize("heading", [
    "### **1.1.** <em>Anatomia</em><br />w praktyce",
    "### 1.1. <strong>Anatomia</strong><BR>w praktyce",
])
def test_outline_flattens_basic_html_after_an_explicit_topic_number(tmp_path, heading):
    import json
    from magic_moodle.course_export import to_course_json

    source = _source_tree(tmp_path)
    source.write_text(
        "## **Moduł 1.** <i>Wstęp</i>\n\n"
        "### <em>1.9.</em> Przykład\n\n" + heading + "\n",
        encoding="utf-8",
    )
    module, = parse_outline(source)
    assert module.title == "Wstęp"
    assert [(topic.number, topic.title) for topic in module.topics] == [
        ("1.1", "Anatomia w praktyce"),
    ]
    target = tmp_path / "html-outline"
    report = import_markdown_course(source, target)
    data = json.loads(to_course_json(load_course(target)))
    assert report["activities_created"] == 1
    section, = data["sections"]
    book, = section["activities"]
    assert book["resource"]["chapters"][0]["title"] == "1.1. Anatomia w praktyce"
    assert book["config"]["visible"] == section["visible"] == 0


def test_outline_basic_html_title_still_reports_wrong_heading_level(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text("## Moduł 1. Wstęp\n\n## **1.1.** <em>Anatomia</em>\n", encoding="utf-8")
    with pytest.raises(MarkdownImportError, match=r"temat 1[.]1 wymaga nagłówka H3"):
        parse_outline(source)


@pytest.mark.parametrize("heading", [
    "# Moduł 2. Drugi",
    "# **Moduł 2.** [Drugi](https://example.test/module)",
    "Moduł 2. Drugi\n==============",
])
def test_outline_rejects_later_numbered_module_at_h1(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n"
        "## Wprowadzenie do dalszej części\n\n" + heading + "\n",
        encoding="utf-8",
    )
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 7: moduł 2 wymaga nagłówka H2"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_outline_keeps_leading_module_like_h1_as_document_title(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Moduł 1. Poradnik\n\n## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    assert module.number == 1
    assert [topic.number for topic in module.topics] == ["1.1"]


@pytest.mark.parametrize("heading", ["### 1.2.", "### 1.2", "### **1.2.**"])
def test_numbered_lesson_without_title_is_not_silently_omitted(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n" + heading + "\n",
        encoding="utf-8",
    )
    (source.parent / "1_2_fikcyjna.md").write_text("Druga fikcyjna lekcja.\n", encoding="utf-8")
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 5: temat 1[.]2 nie ma tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_numeric_subheading_is_not_a_titleless_lesson(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n#### 1.2.\n\nTreść przykładu.\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    assert [topic.number for topic in module.topics] == ["1.1"]


@pytest.mark.parametrize("heading", ["## Moduł 2.", "## **Moduł 2**", "Moduł 2.\n--------"])
def test_numbered_module_without_title_is_not_silently_omitted(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n" + heading + "\n",
        encoding="utf-8",
    )
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 5: moduł 2 nie ma tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_leading_module_id_in_document_title_is_not_an_empty_module(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Moduł 1.\n\n## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n",
        encoding="utf-8",
    )
    assert [module.number for module in parse_outline(source)] == [1]

@pytest.mark.parametrize("heading", ["## 1.2.", "## **1.2.**", "1.2.\n----", "# 1.2."])
def test_numbered_lesson_at_wrong_outline_level_without_title_is_not_omitted(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n" + heading + "\n",
        encoding="utf-8",
    )
    (source.parent / "1_2_fikcyjna.md").write_text("Druga fikcyjna lekcja.\n", encoding="utf-8")
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 5: temat 1[.]2 wymaga nagłówka H3 i tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()

@pytest.mark.parametrize("heading", ["# Moduł 2.", "### **Moduł 2**", "Moduł 2.\n========"])
def test_numbered_module_at_wrong_outline_level_without_title_is_not_omitted(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n" + heading + "\n",
        encoding="utf-8",
    )
    target = tmp_path / "must-not-export"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 5: moduł 2 wymaga nagłówka H2 i tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_number_only_module_label_in_lesson_prose_is_not_a_module(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Pierwszy\n\n### 1.1. Lekcja\n\n#### Moduł 2.\n\nTekst.\n",
        encoding="utf-8",
    )
    assert [module.number for module in parse_outline(source)] == [1]


@pytest.mark.parametrize(("heading", "error"), [
    ("## Moduł 2. <!-- notatka robocza -->", r"moduł 2 nie ma tytułu"),
    ("### 1.2. <!-- notatka robocza -->", r"temat 1[.]2 nie ma tytułu"),
    ("## 1.2. <!-- nie tytuł -->", r"temat 1[.]2 wymaga nagłówka H3 i tytułu"),
    ("Moduł 2. <!-- notatka robocza -->\n---", r"moduł 2 nie ma tytułu"),
])
def test_outline_comment_is_not_a_visible_title(tmp_path, heading, error):
    source = _source_tree(tmp_path)
    source.write_text("## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n\n" + heading + "\n",
                      encoding="utf-8")
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=error):
        import_markdown_course(source, target)
    assert not target.exists()


def test_inline_comments_do_not_become_outline_title_text(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text("## <!-- redakcja --> Moduł 1. Wstęp\n\n"
                      "### 1.1. <!-- robocza --> Lekcja\n", encoding="utf-8")
    (module,) = parse_outline(source)
    assert module.title == "Wstęp"
    assert module.topics[0].title == "Lekcja"


def test_book_uses_visible_headings_and_keeps_source_comments():
    source = "# Lekcja\n\n## <!-- notatka -->\n\nTekst.\n\n## Tytuł <!-- robocza -->\n\nWięcej.\n"
    chapters = split_markdown_chapters(source, "Lekcja")
    assert [title for title, _, _ in chapters] == ["Lekcja", "Tytuł"]
    assert "".join(content for _, content, _ in chapters) == source


def test_book_keeps_escaped_comment_literal_in_heading():
    source = "# Lekcja\n\n## Znak \\<!-- to tekst -->\n\nTreść.\n"
    assert split_markdown_chapters(source, "Lekcja")[1][0] == "Znak <!-- to tekst -->"


@pytest.mark.parametrize(("heading", "error"), [
    ("## Moduł 2. <strong></strong>", r"moduł 2 nie ma tytułu"),
    ("### 1.2. <br>", r"temat 1[.]2 nie ma tytułu"),
    ("## Moduł 2. ![](decorative.png)", r"moduł 2 nie ma tytułu"),
    ("### 1.2. <b> </b>", r"temat 1[.]2 nie ma tytułu"),
])
def test_outline_rejects_number_with_invisible_title_markup(tmp_path, heading, error):
    source = _source_tree(tmp_path)
    source.write_text("## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n\n" + heading + "\n",
                      encoding="utf-8")
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=error):
        import_markdown_course(source, target)
    assert not target.exists()


@pytest.mark.parametrize("heading", [
    "### 1.1. <span>Praktyka</span>",
    "### 1.1. <small>Praktyka</small>",
])
def test_outline_title_removes_plain_inline_html_without_changing_lesson_identity(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text("## Moduł 1. Wstęp\n\n" + heading + "\n", encoding="utf-8")
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (topic.number, topic.title, topic.source.name) == ("1.1", "Praktyka", "1_1_anatomia.md")


def test_book_label_flattens_plain_inline_html_without_rewriting_source():
    source = "# Lekcja\n\n## <span>Praktyka</span> <small>uzupełnienie</small>\n\nTreść.\n"
    chapters = split_markdown_chapters(source, "Lekcja")
    assert chapters[1][0] == "Praktyka uzupełnienie"
    assert "".join(markdown for _, markdown, _ in chapters) == source


@pytest.mark.parametrize("heading", ["### 1.2.", "### **1.2.**", "1.2.\n---"])
def test_outline_rejects_number_only_orphan_before_first_module(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Kurs fikcyjny\n\n" + heading + "\n\n"
        "## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n",
        encoding="utf-8",
    )
    (source.parent / "1_2_fikcyjna.md").write_text("Druga fikcyjna lekcja.\n", encoding="utf-8")
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1[.]2 nie ma nadrzędnego modułu ani tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_outline_keeps_number_only_h1_as_document_title(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "# 1.2.\n\n## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    assert [topic.number for topic in module.topics] == ["1.1"]


@pytest.mark.parametrize(("heading", "expected"), [
    ("# 1.2. Lekcja", "wymaga nagłówka H3"),
    ("# **1.2.**", "nie ma nadrzędnego modułu ani tytułu"),
    ("1.2. Lekcja\n========", "wymaga nagłówka H3"),
])
def test_numbered_h1_after_a_module_cannot_be_a_second_document_title(tmp_path, heading, expected):
    source = _source_tree(tmp_path)
    source.write_text(
        "# Kurs fikcyjny\n\n## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n\n"
        "## Informacje dodatkowe\n\n" + heading + "\n",
        encoding="utf-8",
    )
    (source.parent / "1_2_fikcyjna.md").write_text("Druga fikcyjna lekcja.\n", encoding="utf-8")
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=rf"Wiersz 9: temat 1[.]2 {expected}"):
        import_markdown_course(source, target)
    assert not target.exists()


@pytest.mark.parametrize("heading", [
    "### 1.2.3) Przykład",
    "### 1.2.3: Przykład",
    "1.2.3) Przykład\n----------------",
])
def test_three_component_number_followed_by_punctuation_is_not_a_lesson(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n\n### 1.3. 2026 w praktyce\n\n"
        + heading + "\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    assert [(topic.number, topic.title) for topic in module.topics] == [
        ("1.1", "Lekcja"), ("1.3", "2026 w praktyce"),
    ]


def test_outline_uses_visible_highlighted_title_with_stable_identity(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text("## Moduł 1. Wstęp\n\n### 1.1. <mark>Praktyka</mark>\n", encoding="utf-8")
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (topic.number, topic.title, topic.source.name) == ("1.1", "Praktyka", "1_1_anatomia.md")


def test_outline_rejects_empty_highlighted_title(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Wstęp\n\n### 1.1. Lekcja\n\n### 1.2. <mark> </mark>\n",
        encoding="utf-8",
    )
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=r"temat 1[.]2 nie ma tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_book_uses_visible_highlighted_label_without_rewriting():
    source = "# Lekcja\n\n## <mark>Praktyka</mark>\n\nTreść.\n"
    chapters = split_markdown_chapters(source, "Lekcja")
    assert chapters[1][0] == "Praktyka"
    assert "".join(markdown for _, markdown, _ in chapters) == source


def test_outline_uses_visible_subscript_and_superscript_title(tmp_path):
    source = tmp_path / "course.md"
    source.write_text(
        "## Moduł 1. Gazometria\n\n### 1.1. CO<sub>2</sub> w cm<sup>3</sup>\n",
        encoding="utf-8",
    )
    (tmp_path / "1_1_gazometria.md").write_text("# Ćwiczenie\n", encoding="utf-8")
    topic = parse_outline(source)[0].topics[0]
    assert (topic.number, topic.title, topic.source.name) == (
        "1.1", "CO2 w cm3", "1_1_gazometria.md",
    )


def test_book_uses_visible_subscript_title_without_altering_markdown():
    source = "# Lekcja\n\n## CO<sub>2</sub>\n\nTreść.\n\n## <sup> </sup>\n\nDalsza treść.\n"
    chapters = split_markdown_chapters(source, "Lekcja")
    assert [title for title, _, _ in chapters] == ["Lekcja", "CO2"]
    assert "".join(body for _, body, _ in chapters) == source


def test_outline_rejects_lesson_title_with_empty_superscript(tmp_path):
    source = tmp_path / "course.md"
    source.write_text(
        "## Moduł 1. Gazometria\n\n### 1.1. Dane\n\n### 1.2. <sup> </sup>\n",
        encoding="utf-8",
    )
    with pytest.raises(MarkdownImportError, match=r"temat 1\.2 nie ma tytułu"):
        parse_outline(source)


def test_outline_uses_visible_title_with_presentation_attributes(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        '## Moduł 1. Wstęp\n\n### 1.1. <span class="term" lang="pl">Praktyka</span>\n',
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (topic.number, topic.title, topic.source.name) == ("1.1", "Praktyka", "1_1_anatomia.md")


def test_outline_rejects_empty_title_with_presentation_attributes_before_writing(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text(
        "## Moduł 1. Wstęp\n\n### 1.1. <span class='term'> </span>\n",
        encoding="utf-8",
    )
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=r"temat 1[.]1 nie ma tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_book_label_strips_only_recognized_formatted_tokens_without_changing_content():
    source = (
        '# Lekcja\n\n## <span lang="pl" dir="ltr">Materiały</span>\n\n'
        r'## \<span class="term">Dosłowny zapis\</span>' + "\n"
    )
    chapters = split_markdown_chapters(source, "Lekcja")
    assert [title for title, _, _ in chapters] == [
        "Lekcja", "Materiały", '<span class="term">Dosłowny zapis</span>',
    ]
    assert "".join(body for _, body, _ in chapters) == source

@pytest.mark.parametrize("problem", ["chapter_count", "chapter_title", "root_title"])
def test_import_preflights_book_limits_before_writing_and_allows_corrected_retry(tmp_path, problem):
    # The first valid topic must not be written when a later topic fails preflight.
    source = _source_tree(tmp_path)
    later = source.parent / "1_2_fizjologia.md"
    later.write_text("Treść.\n", encoding="utf-8")
    initial_outline = source.read_text(encoding="utf-8")
    if problem == "chapter_count":
        later.write_text("".join(f"\n## Rozdział {n}\n\nTreść.\n" for n in range(1, 201)),
                         encoding="utf-8")
    elif problem == "chapter_title":
        later.write_text(f"## {'ą' * 256}\n\nTreść.\n", encoding="utf-8")
    else:
        source.write_text(initial_outline.replace("Fizjologia", "ą" * 251), encoding="utf-8")
    dest = tmp_path / "new-result"
    expected = r"Temat 1\.2 .*" + (r"więcej niż 200" if problem == "chapter_count" else r"255 znaków")
    with pytest.raises(MarkdownImportError, match=expected):
        import_markdown_course(source, dest)
    assert not dest.exists()
    assert set(p.name for p in source.parent.iterdir()) == {"course.md", "1_1_anatomia.md", later.name}

    source.write_text(initial_outline, encoding="utf-8")
    text = "## " + "ą" * 255 + "\n\nTreść.\n"
    text += "".join(f"\n## Rozdział {n}\n\nTreść.\n" for n in range(2, 200))
    later.write_text(text, encoding="utf-8")
    report = import_markdown_course(source, dest)
    assert report["activities_created"] == 2
    from magic_moodle.course_export import course_manifest
    model = load_course(dest)
    book = model.sections[0].activities[1]
    chapters = book.resource["chapters"]
    assert len(chapters) == 200 and chapters[1]["title"] == "ą" * 255
    assert "".join(book.content[c["content_file"]] for c in chapters) == text
    assert len(course_manifest(model)["sections"][0]["activities"]) == 2

@pytest.mark.parametrize("key,diagnostic", [("title", "Tytuł kursu"), ("short_name", "Nazwa skrócona kursu")])
@pytest.mark.parametrize("value", ["", " \t", 0, False, 42])
def test_import_explicit_invalid_course_name_does_not_fall_back(tmp_path, key, diagnostic, value):
    source = _source_tree(tmp_path)
    dest = tmp_path / "new-result"
    with pytest.raises(MarkdownImportError, match=diagnostic):
        import_markdown_course(source, dest, **{key: value})
    assert not dest.exists()
    import_markdown_course(source, dest, **{key: "  Jawna nazwa  "})
    course = load_course(dest)
    assert (course.full_name if key == "title" else course.short_name) == "Jawna nazwa"
    assert (course.short_name if key == "title" else course.full_name) == "source"


@pytest.mark.parametrize("heading", [
    '### <a id="praktyka"></a> 1.1. Praktyka',
    "### 1.1. <a name='praktyka'></a> **Praktyka**",
    '### 1.1. Praktyka <a id="próba"></a>',
])
def test_outline_ignores_empty_fragment_targets_in_numbered_labels(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text('## <a id="wstep"></a> Moduł 1. Wstęp\n\n' + heading + '\n',
                      encoding="utf-8")
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (module.number, module.title) == (1, "Wstęp")
    assert (topic.number, topic.title, topic.source.name) == ("1.1", "Praktyka", "1_1_anatomia.md")


def test_outline_fragment_target_alone_is_not_a_lesson_title(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text('## Moduł 1. Wstęp\n\n### 1.1. <a id="pusta"></a>\n',
                      encoding="utf-8")
    destination = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1[.]1 nie ma tytułu"):
        import_markdown_course(source, destination)
    assert not destination.exists()


def test_book_fragment_targets_are_removed_from_labels_but_retained_in_text():
    source = '# Lekcja\n\n## <a id="próba"></a> Praktyka\n\nTreść.\n'
    chapters = split_markdown_chapters(source, "Lekcja")
    assert chapters[1][0] == "Praktyka"
    assert "".join(markdown for _, markdown, _ in chapters) == source


def test_book_keeps_escaped_fragment_target_as_literal_heading_text():
    source = '# Lekcja\n\n## &lt;a id="próba"&gt;&lt;/a&gt;\n\nTreść.\n'
    chapters = split_markdown_chapters(source, "Lekcja")
    assert chapters[1][0] == '<a id="próba"></a>'
    assert "".join(markdown for _, markdown, _ in chapters) == source


@pytest.mark.parametrize("heading", [
    '### 1.1. <a id="punkt"> </a> Praktyka',
    "### <a name='punkt'> \t </a> 1.1. Praktyka",
])
def test_outline_ignores_whitespace_inside_fragment_target(tmp_path, heading):
    source = _source_tree(tmp_path)
    source.write_text('## <a id="modul"> </a> Moduł 1. Wstęp\n\n' + heading + '\n',
                      encoding="utf-8")
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (module.number, module.title) == (1, "Wstęp")
    assert (topic.number, topic.title, topic.source.name) == ("1.1", "Praktyka", "1_1_anatomia.md")


def test_whitespace_fragment_target_alone_fails_before_output(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text('## Moduł 1. Wstęp\n\n### 1.1. <a id="punkt"> </a>\n',
                      encoding="utf-8")
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1[.]1 nie ma tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


def test_book_omits_blank_fragment_but_keeps_nonblank_and_original_source():
    source = (
        '# Lekcja\n\n## <a id="punkt"> </a> Praktyka\n\nTreść.\n\n'
        '## <a id="istotna">Zapis</a>\n\nDalsza treść.\n'
    )
    chapters = split_markdown_chapters(source, "Lekcja")
    assert [title for title, _, _ in chapters] == [
        "Lekcja", "Praktyka", '<a id="istotna">Zapis</a>',
    ]
    assert "".join(body for _, body, _ in chapters) == source


def test_import_uses_same_outline_snapshot_for_parse_and_output(tmp_path, monkeypatch):
    from magic_moodle import markdown_import

    source = _source_tree(tmp_path)
    original = ("\ufeff# Fikcyjny kurs\r\n\r\n## Moduł 1. Pierwszy zapis\r\n\r\n"
                "### 1.1. Pierwsza lekcja\r\n").encode("utf-8")
    updated = original.replace(b"Pierwszy zapis", b"Drugi zapis").replace(
        b"Pierwsza lekcja", b"Inna lekcja")
    source.write_bytes(original)

    original_read = markdown_import._read_source
    outline_reads = 0

    def read_at_edit(path):
        nonlocal outline_reads
        text = original_read(path)
        if path == source:
            outline_reads += 1
            if outline_reads == 1:
                source.write_bytes(updated)
        return text

    monkeypatch.setattr(markdown_import, "_read_source", read_at_edit)
    destination = tmp_path / "course-export"
    result = import_markdown_course(source, destination)
    assert outline_reads == 1
    assert (destination / "course.md").read_bytes() == original
    assert source.read_bytes() == updated
    assert result["sections"][0]["title"] == "Pierwszy zapis"
    assert result["activities"][0]["title"] == "Pierwsza lekcja"
    assert load_course(destination).activity_count == 1

    new_destination = tmp_path / "next-export"
    retry = import_markdown_course(source, new_destination)
    assert outline_reads == 2
    assert (new_destination / "course.md").read_bytes() == updated
    assert retry["sections"][0]["title"] == "Drugi zapis"
    assert retry["activities"][0]["title"] == "Inna lekcja"


@pytest.mark.parametrize("blank", ["\u00a0", "&nbsp;", "&#160;"])
def test_nonbreaking_space_in_fragment_anchor_is_not_a_visible_label(tmp_path, blank):
    source = _source_tree(tmp_path)
    outline = (
        f'## <a id="modul">{blank}</a> Moduł 1. Wstęp\n\n'
        f'### 1.1. <a id="punkt">{blank}</a> Praktyka\n'
    )
    source.write_text(outline, encoding="utf-8")
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (module.number, module.title) == (1, "Wstęp")
    assert (topic.number, topic.title, topic.source.name) == ("1.1", "Praktyka", "1_1_anatomia.md")
    lesson = f'# Lekcja\n\n## <a id="punkt">{blank}</a> Praktyka\n\nTreść.\n'
    chapters = split_markdown_chapters(lesson, "Lekcja")
    assert chapters[1][0] == "Praktyka"
    assert "".join(body for _, body, _ in chapters) == lesson


def test_nonbreaking_space_fragment_alone_fails_before_output(tmp_path):
    source = _source_tree(tmp_path)
    source.write_text('## Moduł 1. Wstęp\n\n### 1.1. <a id="punkt">&nbsp;</a>\n',
                      encoding="utf-8")
    target = tmp_path / "output"
    with pytest.raises(MarkdownImportError, match=r"Wiersz 3: temat 1[.]1 nie ma tytułu"):
        import_markdown_course(source, target)
    assert not target.exists()


@pytest.mark.parametrize("key,diagnostic,value", [
    ("title", "Tytuł kursu", "ą" * 256),
    ("short_name", "Nazwa skrócona kursu", "ż" * 101),
    ("title", "Tytuł kursu", "Tytuł\nciąg dalszy"),
    ("short_name", "Nazwa skrócona kursu", "Kurs\t01"),
])
def test_import_rejects_names_the_publish_plan_cannot_use(tmp_path, key, diagnostic, value):
    source = _source_tree(tmp_path)
    dest = tmp_path / "course-export"
    with pytest.raises(MarkdownImportError, match=diagnostic):
        import_markdown_course(source, dest, **{key: value})
    assert not dest.exists()
    import_markdown_course(source, dest, title="  " + "ą" * 255 + "  ",
                           short_name="  " + "ż" * 100 + "  ")
    course = load_course(dest)
    assert course.full_name == "ą" * 255
    assert course.short_name == "ż" * 100


@pytest.mark.parametrize("placeholder", ["<!-- anchor -->", " &nbsp;<!-- notebook --> "])
def test_outline_ignores_comment_inside_empty_fragment_anchor(tmp_path, placeholder):
    source = tmp_path / "course.md"
    source.write_text(
        f"## <a id='mod'>{placeholder}</a> Moduł 1. Wprowadzenie\n\n"
        f"### <a id='topic'>{placeholder}</a> 1.1. Temat\n",
        encoding="utf-8",
    )
    (module,) = parse_outline(source)
    (topic,) = module.topics
    assert (module.number, module.title, topic.number, topic.title) == (
        1, "Wprowadzenie", "1.1", "Temat"
    )


def test_book_omits_empty_anchor_with_comment_from_title_but_keeps_bytes():
    text = "Treść.\r\n\r\n## <a id='temat'><!-- cel odsyłacza --></a> Praktyka\r\n"
    result = split_markdown_chapters(text, "Start")
    assert [title for title, _, _ in result] == ["Start", "Praktyka"]
    assert "".join(body for _, body, _ in result) == text
