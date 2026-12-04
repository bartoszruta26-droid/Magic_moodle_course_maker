from pathlib import Path

import pytest

from magic_moodle.gift_memory import measure, worker


def test_candidate_worker_hash_and_count(tmp_path):
    fixture = tmp_path / "test.gift"
    fixture.write_text("::q:: Żółć {=A ~B}", encoding="utf-8")
    record = worker(Path.cwd(), fixture, "candidate")
    assert record["questions"] == 1
    assert len(record["result_sha256"]) == 64
    assert record["peak_rss_bytes"] > 0


def test_invalid_size_and_variant(tmp_path):
    with pytest.raises(ValueError):
        measure(Path.cwd(), 10001)
    with pytest.raises(ValueError):
        worker(Path.cwd(), tmp_path / "x", "unknown")
