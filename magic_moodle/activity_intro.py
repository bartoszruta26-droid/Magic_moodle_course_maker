"""Shared preflight for short activity introductions."""

MAX_SHORT_INTRO_CHARS = 20_000


def valid_short_intro(value: object) -> bool:
    """Check original text without rewriting it or rendering it as HTML."""
    return isinstance(value, str) and len(value) <= MAX_SHORT_INTRO_CHARS
