from pathlib import Path
import pytest
from magic_moodle.gift import parse_gift
from magic_moodle.gift_templates import render_question

DIR = Path(__file__).resolve().parents[2] / "templates/gift"

def test_additive_gift_template():
    result = render_question(DIR, "multichoice", name="q1", text="Choose two",
        answers=[{"text": "A", "fraction": 50}, {"text": "B", "fraction": 50}, {"text": "C", "fraction": 0}])
    assert [a.fraction for a in parse_gift(result).questions[0].answers] == [50, 50, 0]

def test_truefalse_template():
    result = render_question(DIR, "truefalse", name="q2", text="Statement", correct=False)
    assert parse_gift(result).questions[0].qtype == "truefalse"

def test_bad_fractions_block_render():
    with pytest.raises(ValueError, match="sum"):
        render_question(DIR, "multichoice", name="q", text="Question",
            answers=[{"text": "A", "fraction": 40}, {"text": "B", "fraction": 0}])
