import pytest
from magic_moodle.snapshot_diff import compare_snapshots

def snap(*activities, site="site"):
    return {"courseid": 3, "site_sha256": site, "inventory_only": False, "activities": list(activities)}

def act(cmid, revision="a", **kw):
    return {"cmid": cmid, "revision": revision, **kw}

def test_snapshot_diff():
    result = compare_snapshots(snap(act(1), act(2, html="old")), snap(act(2, "b", html="new"), act(3)))
    assert result["added"] == [3] and result["removed"] == [1]
    assert result["changed"][0]["fields"] == ["html"]
    assert result["writes"] == 0

def test_other_site_and_duplicate_rejected():
    with pytest.raises(ValueError):
        compare_snapshots(snap(act(1)), snap(act(1), site="other"))
    with pytest.raises(ValueError):
        compare_snapshots(snap(act(1), act(1)), snap(act(1)))
