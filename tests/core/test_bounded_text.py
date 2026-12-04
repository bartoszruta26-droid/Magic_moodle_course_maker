from pathlib import Path
import pytest
from magic_moodle.loader import _read_text, CourseLoadError


def test_bounded_text_preserves_universal_newlines_and_utf8(tmp_path):
    p=tmp_path/"test.md"
    p.write_bytes("Żółć\r\ntekst\rz\n".encode())
    assert _read_text(p, max_bytes=p.stat().st_size) == "Żółć\ntekst\nz\n"


def test_reject_actual_bytes_over_limit(tmp_path, monkeypatch):
    p=tmp_path/"test.md"
    p.write_bytes(b"0123456789")
    # Simulate an outdated stat result; real read length is authoritative.
    monkeypatch.setattr(Path,"stat",lambda self,*args,**kwargs: type("S",(),{"st_size":1})())
    with pytest.raises(CourseLoadError,match="limit 4 B"):
        _read_text(p,max_bytes=4)


def test_invalid_utf8_is_course_error(tmp_path):
    p=tmp_path/"invalid.md"
    p.write_bytes(b"\xff")
    with pytest.raises(CourseLoadError,match="Nie można odczytać"):
        _read_text(p)
