import sys

import pytest

pytestmark = pytest.mark.skipif(sys.platform != "linux", reason="Linux RSS units")

from magic_moodle import native_scan_rss as rss


def test_isolated_python_receipt():
    row = rss.observe("python", 1024)
    assert row["backend"] == "python"
    assert row["worker_peak_rss_bytes"] > 0
    assert row["result"] == rss.python_scan(rss.fixture(1024))[1]


@pytest.mark.parametrize("size", [0, -1, True, 16777217])
def test_fixture_bounds(size):
    with pytest.raises(ValueError):
        rss.fixture(size)


def test_native_requires_explicit_binary():
    with pytest.raises(ValueError):
        rss.observe("rust", 1024)
    with pytest.raises(ValueError):
        rss.observe("unknown", 1024)


def test_duplicate_rss_receipt_keys_rejected():
    import json
    from magic_moodle.native_scan_rss import _unique_pairs
    import pytest
    with pytest.raises(ValueError, match="Duplicate RSS receipt key"):
        json.loads('{"worker_peak_rss_bytes": 1, "worker_peak_rss_bytes": 2}',
                   object_pairs_hook=_unique_pairs)
