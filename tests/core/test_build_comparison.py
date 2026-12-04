from copy import deepcopy

import pytest

from magic_moodle.build_comparison import TARGETS, rebuilt


def test_rebuild_uses_identity_and_timestamp():
    before = {name: {"mtime_ns": 10, "sha256": "same"} for name in TARGETS}
    after = deepcopy(before)
    assert rebuilt(before, after) == []
    after["build_quiz"]["mtime_ns"] = 20
    assert rebuilt(before, after) == ["build_quiz"]
    after["build_course"]["sha256"] = "changed"
    assert rebuilt(before, after) == ["build_course", "build_quiz"]


def test_missing_target_fails():
    before = {name: {"mtime_ns": 10} for name in TARGETS}
    with pytest.raises(ValueError):
        rebuilt(before, {})
