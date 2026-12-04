from magic_moodle.course_checks import check_accessibility

def test_accessibility_static_indicators(tmp_path):
    (tmp_path / "lesson.md").write_text("# Start\n\n### Gap\n\n![](image.png)\n\n![Description](good.png)")
    assert {i["code"] for i in check_accessibility(tmp_path)} == {"heading-gap", "empty-image-alt"}
