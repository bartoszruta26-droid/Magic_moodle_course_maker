from copy import deepcopy
import hashlib

import pytest

from magic_moodle.media_manifest import validate, verify_manifest


def fixture(root):
    data = b"synthetic-image"
    (root / "image.png").write_bytes(data)
    return {"schema_version": 1, "entries": [{
        "id": "img-1", "topic": "1.1", "path": "image.png",
        "source_sha": "a" * 40, "provider": "synthetic",
        "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
        "mime": "image/png", "license": "CC0-1.0", "rights_verified": True,
        "review": {"status": "approved", "evidence": "test fixture"},
        "alt": "Testowy obraz", "transcript": None,
    }]}


def test_verified_bytes_never_grant_publication(tmp_path):
    result = verify_manifest(tmp_path, fixture(tmp_path))
    assert len(result["verified_files"]) == 1
    assert not result["review_blockers"]
    assert result["publication_ready"] is False


def test_pending_rights_and_accessibility_are_blockers(tmp_path):
    data = fixture(tmp_path)
    row = data["entries"][0]
    row.update(license="unknown", rights_verified=False, alt="")
    row["review"] = {"status": "pending"}
    reasons = {x["reason"] for x in validate(data)["review_blockers"]}
    assert reasons == {"rights_unconfirmed", "rights_not_verified", "missing_alt", "review_pending"}


@pytest.mark.parametrize("path", ["../outside", "/absolute", "a/../b", "a\\b", "C:/bad"])
def test_unsafe_paths_are_rejected(tmp_path, path):
    data = fixture(tmp_path)
    data["entries"][0]["path"] = path
    with pytest.raises(ValueError):
        validate(data)


def test_tampering_and_duplicate_ids_fail(tmp_path):
    data = fixture(tmp_path)
    (tmp_path / "image.png").write_bytes(b"synthetic-imagf")
    with pytest.raises(ValueError, match="hash"):
        verify_manifest(tmp_path, data)
    data["entries"].append(deepcopy(data["entries"][0]))
    with pytest.raises(ValueError, match="duplicate"):
        validate(data)
