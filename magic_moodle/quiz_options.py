"""Verify the GIFT source used by quiz validation and portable export."""
from .gift import GiftParseError, parse_gift

EMPTY = "QUIZ_QUESTIONS_EMPTY"
INVALID = "QUIZ_GIFT_INVALID"


def quiz_bank_issue(source: object, *, source_name: str, legacy_med10: bool) -> str | None:
    """Check structure only; leave scoring and publication checks to the caller."""
    if not isinstance(source, str):
        return EMPTY
    text = source.lstrip("\ufeff")
    if not any(
        line and not line.startswith(("//", "$CATEGORY:"))
        for line in (line.strip() for line in text.splitlines())
    ):
        return EMPTY
    try:
        bank = parse_gift(text, source_name=source_name, legacy_med10=legacy_med10)
    except GiftParseError:
        # Keep question content out of the public diagnostic.
        return INVALID
    return None if bank.questions else EMPTY
