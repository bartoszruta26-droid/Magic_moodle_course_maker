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
