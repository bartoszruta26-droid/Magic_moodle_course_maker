from magic_moodle.course_source_inventory import inventory


def test_outline_distinguishes_missing_empty_and_orphan_sources(tmp_path):
    (tmp_path / "course.md").write_text("## Moduł 1. Test\n### 1.1. A\n### 1.2. B\n### 1.3. C\n", encoding="utf-8")
    (tmp_path / "1_1_a.md").write_text("Treść", encoding="utf-8")
    (tmp_path / "1_2_b.md").write_text("", encoding="utf-8")
    (tmp_path / "2_1_orphan.md").write_text("Inny", encoding="utf-8")
    result = inventory(tmp_path)
    assert result["declared_topics"] == 3
    assert result["present_ids"] == ["1.1"]
    assert result["empty_ids"] == ["1.2"]
    assert result["missing_ids"] == ["1.3"]
    assert result["orphan_ids"] == ["2.1"]
    assert not result["quality_reviewed"]


def test_duplicate_ids_block_mapping(tmp_path):
    (tmp_path / "course.md").write_text("## Moduł 1. Test\n### 1.1. A\n", encoding="utf-8")
    for name in ("1_1_a.md", "01_01_b.md"):
        (tmp_path / name).write_text("X", encoding="utf-8")
    result = inventory(tmp_path)
    assert result["duplicate_source_ids"] == ["1.1"]
    assert result["topic_mapping"] == "blocked"


def test_naturopathy_unplanned_module_not_counted_as_existing(tmp_path):
    (tmp_path / "course.md").write_text("- **Moduł 1:** A\n- **Moduł 2:** B\n## Moduł 1 — szczegółowy spis treści\n- **1.1.** X\n", encoding="utf-8")
    (tmp_path / "1_1_x.md").write_text("X", encoding="utf-8")
    result = inventory(tmp_path)
    assert result["unplanned_modules"] == [2]
    assert result["declared_topics"] == 1
    assert result["present_topics"] == 1
