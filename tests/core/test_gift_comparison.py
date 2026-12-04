import pytest
from magic_moodle import gift
from magic_moodle.gift_comparison import compare_semantics, fixtures, paired_measure


def test_reference_comparison_preserves_errors_and_results():
    cases = fixtures()
    assert compare_semantics(gift, gift, cases) == len(cases)


def test_reference_comparison_detects_change(monkeypatch):
    class Other:
        GiftParseError = gift.GiftParseError
        parse_gift = staticmethod(gift.parse_gift)
        validate_question_bank = staticmethod(lambda bank: ["changed"])
    with pytest.raises(ValueError, match="semantic mismatch"):
        compare_semantics(gift, Other, ["::q:: Pytanie {=A ~B}"])


def test_pair_configuration_rejects_small_sample():
    with pytest.raises(ValueError):
        paired_measure(gift, gift, 100, repetitions=10)
