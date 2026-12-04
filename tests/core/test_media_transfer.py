import base64
import hashlib
import pytest
from magic_moodle.media_transfer import read_chunk, select_attachment, READ
from magic_moodle.moodle_api import MoodleAPIError

DATA = b"example\x00binary"
SITE = hashlib.sha256(b"https://example.invalid").hexdigest()
META = {"filename": "file.bin", "filepath": "/", "bytes": len(DATA), "sha1": hashlib.sha1(DATA).hexdigest()}
SNAP = {"site_sha256": SITE, "courseid": 3, "inventory_only": False,
        "activities": [{"cmid": 5, "files": [META]}]}

class Fake:
    def site_info(self):
        return {"siteurl": "https://example.invalid", "functions": [{"name": READ}]}
    def call(self, name, params):
        assert name == READ
        data = DATA[params["offset"]:params["offset"] + params["length"]]
        return {"sha1": META["sha1"], "total": len(DATA), "offset": params["offset"],
                "data": base64.b64encode(data).decode(), "eof": params["offset"] + len(data) == len(DATA)}

def selection(client):
    return select_attachment(client, SNAP, cmid=5, chapterid=0, filepath="/", filename="file.bin")

def test_chunks_and_site_binding():
    client = Fake()
    expected = selection(client)
    assert read_chunk(client, expected, 0, 4) + read_chunk(client, expected, 4) == DATA
    with pytest.raises(MoodleAPIError, match="another"):
        select_attachment(client, {**SNAP, "site_sha256": "bad"}, cmid=5, chapterid=0, filepath="/", filename="file.bin")

def test_inconsistent_chunk_rejected():
    client = Fake()
    expected = selection(client)
    client.call = lambda *a: {"sha1": "bad"}
    with pytest.raises(MoodleAPIError, match="identity"):
        read_chunk(client, expected, 0)

def test_interrupted_transfer_resumes(tmp_path):
    from magic_moodle.media_transfer import download_attachment
    client = Fake()
    expected = selection(client)
    original = client.call
    def interrupted(name, params):
        if params["offset"] > 0:
            raise MoodleAPIError("Interrupted")
        return original(name, params)
    client.call = interrupted
    destination = tmp_path / "asset.bin"
    with pytest.raises(MoodleAPIError, match="Interrupted"):
        download_attachment(client, expected, destination, chunk_size=4)
    assert not destination.exists()
    assert (tmp_path / "asset.bin.part").read_bytes() == DATA[:4]
    client.call = original
    result = download_attachment(client, expected, destination, resume=True, chunk_size=4)
    assert result["matches"] and destination.read_bytes() == DATA
    assert not (tmp_path / "asset.bin.part.json").exists()
