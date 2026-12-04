import hashlib
import pytest
from magic_moodle.media_inventory import inventory, verify_local_file

def test_media_integrity(tmp_path):
    p = tmp_path / "asset.bin"
    p.write_bytes(b"hello")
    info = {"bytes": 5, "sha1": hashlib.sha1(b"hello").hexdigest()}
    assert verify_local_file(p, info)["matches"]
    p.write_bytes(b"other")
    assert not verify_local_file(p, info)["matches"]
    with pytest.raises(ValueError):
        verify_local_file(p, {"bytes": 5, "sha1": "invalid"})

def test_chapter_attachment_inventory():
    snap = {"inventory_only": False, "activities": [{"cmid": 8, "chapters": [
        {"chapterid": 12, "files": [{"filename": "a.png", "filepath": "/", "bytes": 3, "sha1": "a"*40}]}
    ]}]}
    assert inventory(snap)[0]["chapterid"] == 12
