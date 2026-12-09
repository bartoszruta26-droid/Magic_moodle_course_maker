import hashlib
import json

import pytest

from magic_moodle.native_evidence_io import binary_digest, publish_report


def test_binary_digest_streams(tmp_path):
    path = tmp_path / "binary"
    data = b"abc" * 800000
    path.write_bytes(data)
    assert binary_digest(path) == hashlib.sha256(data).hexdigest()
    with pytest.raises(ValueError):
        binary_digest(tmp_path)


def test_report_cannot_replace_evidence(tmp_path):
    path = tmp_path / "reports" / "result.json"
    publish_report(path, {"result": 1})
    original = path.read_bytes()
    with pytest.raises(FileExistsError):
        publish_report(path, {"result": 2})
    assert path.read_bytes() == original
    assert json.loads(original) == {"result": 1}
    assert list(path.parent.iterdir()) == [path]


def test_invalid_report_leaves_no_file(tmp_path):
    path = tmp_path / "result.json"
    with pytest.raises(ValueError):
        publish_report(path, {"invalid": float("nan")})
    assert not path.exists()
