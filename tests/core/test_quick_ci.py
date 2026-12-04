from pathlib import Path
from magic_moodle.quick_ci import select,changed_paths

ROOT=Path(__file__).resolve().parents[2]

def test_known_impact_keeps_full_ci():
    result=select(["magic_moodle/gift.py"],ROOT)
    assert "tests/core/test_gift.py" in result["selected"]
    assert "tests/core/test_moodle_api.py" in result["selected"]
    assert result["full_ci_required"] is True

def test_unknown_paths_never_claim_complete_coverage():
    result=select(["native/new.rs","README.md","tests/core/test_gift.py"],ROOT)
    assert result["unmapped"]==["native/new.rs"]
    assert result["selected"]==["tests/core/test_gift.py"]
    assert result["full_ci_required"] is True

def test_invalid_base_falls_back_to_full():
    assert changed_paths("0"*40,"a"*40,ROOT) is None
    assert changed_paths("--bad","a"*40,ROOT) is None
