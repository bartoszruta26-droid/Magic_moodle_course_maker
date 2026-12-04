from magic_moodle.course_checks import check_accessibility

def test_accessibility_static_indicators(tmp_path):
    (tmp_path / "lesson.md").write_text("# Start\n\n### Gap\n\n![](image.png)\n\n![Description](good.png)")
    assert {i["code"] for i in check_accessibility(tmp_path)} == {"heading-gap", "empty-image-alt"}

def test_media_checks_empty_assets(tmp_path):
    from magic_moodle.course_checks import check_media
    (tmp_path / "empty.mp4").touch()
    (tmp_path / "present.png").write_bytes(b"synthetic")
    (tmp_path / "ignored.txt").touch()
    assert check_media(tmp_path) == [{"file": "empty.mp4", "code": "empty-or-invalid-media"}]

def test_ethics_review_never_certifies(tmp_path):
    from magic_moodle.course_checks import ethics_review
    (tmp_path / "lesson.md").write_text("# Lesson")
    result = ethics_review(tmp_path)
    assert result["manual_review_required"] is True
    assert result["materials"] == ["lesson.md"]
