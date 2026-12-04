from pathlib import Path
import sys
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from pages_to_books import convert_section


def stats():
    return dict(sections=0, chapters=0, pages_deleted=0, page_entries_removed=0,
                skipped=0, section_md_updated=0)


def test_single_page_is_replaced_by_registered_book(tmp_path):
    page = tmp_path / "page-1-1-test.md"
    content = b"# Lesson\n\nOriginal text without final newline"
    page.write_bytes(content)
    (tmp_path / "section.yaml").write_text(yaml.safe_dump({"name": "Lesson", "modules": [
        {"type": "page", "ref": page.name, "name": "Lesson"}]}))
    result = stats()
    convert_section(tmp_path, False, False, result)
    section = yaml.safe_load((tmp_path / "section.yaml").read_text())
    assert section["modules"][0]["ref"] == "book-01"
    book = yaml.safe_load((tmp_path / "book-01/book.yaml").read_text())
    chapter = tmp_path / "book-01" / book["book"]["chapters"][0]["content_file"]
    assert chapter.read_bytes() == content
    assert not page.exists()


def test_no_section_metadata_preserves_page(tmp_path):
    page = tmp_path / "page.md"
    page.write_text("# Keep")
    convert_section(tmp_path, False, False, stats())
    assert page.read_text() == "# Keep"
    assert not (tmp_path / "book-01").exists()


def test_existing_other_book_does_not_hide_new_book(tmp_path):
    page = tmp_path / "page.md"
    page.write_text("# Lesson")
    (tmp_path / "section.yaml").write_text(yaml.safe_dump({"modules": [
        {"type": "book", "ref": "book-other", "name": "Other"},
        {"type": "page", "ref": page.name, "name": "Lesson"}]}))
    convert_section(tmp_path, False, False, stats())
    mods = yaml.safe_load((tmp_path / "section.yaml").read_text())["modules"]
    assert {m["ref"] for m in mods} == {"book-other", "book-01"}
