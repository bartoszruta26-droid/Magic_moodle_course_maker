import pytest
from magic_moodle.script_tools import convert_markdown

def test_md_conversion_and_no_overwrite(tmp_path):
    source, output = tmp_path / "lesson.md", tmp_path / "lesson.html"
    source.write_text("# Title\n\n<script>alert(1)</script>", encoding="utf-8")
    convert_markdown(source, output, heading_offset=1)
    result = output.read_text()
    assert "<h2>Title</h2>" in result
    assert "<script>" not in result
    with pytest.raises(ValueError):
        convert_markdown(source, output)

def test_slug_and_yaml(tmp_path):
    from magic_moodle.script_tools import slugify, validate_yaml
    assert slugify("Łódź – Ćwiczenia") == "lodz-cwiczenia"
    with pytest.raises(ValueError):
        slugify("!!!")
    p = tmp_path / "course.yaml"
    p.write_text("course: example")
    assert validate_yaml(tmp_path) == 1
    p.write_text("")
    with pytest.raises(ValueError, match="Empty"):
        validate_yaml(tmp_path)
