import hashlib
import pytest
from magic_moodle.media_plan import plan_media

def snapshot(data=b"abc"):
    f = {"filename": "a.bin", "filepath": "/", "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()}
    return {"courseid": 3, "site_sha256": "a"*64, "inventory_only": False,
            "activities": [{"cmid": 1, "files": [f]}, {"cmid": 2, "files": [f]}]}

def test_deduplicated_cache_plan(tmp_path):
    snap = snapshot()
    result = plan_media(snap, tmp_path)
    assert result["missing_bytes"] == 3 and len(result["files"]) == 1
    entry = result["files"][0]
    assert len(entry["references"]) == 2
    (tmp_path / entry["cache_name"]).write_bytes(b"abc")
    assert plan_media(snap, tmp_path)["files"][0]["status"] == "verified"
    (tmp_path / entry["cache_name"]).write_bytes(b"xyz")
    assert plan_media(snap, tmp_path)["files"][0]["status"] == "conflict"

def test_invalid_hash_fails(tmp_path):
    snap = snapshot()
    snap["activities"][0]["files"][0]["sha1"] = "../outside"
    with pytest.raises(ValueError):
        plan_media(snap, tmp_path)
