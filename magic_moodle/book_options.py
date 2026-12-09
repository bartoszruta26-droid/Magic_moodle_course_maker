"""Validation for options shared by Book export and publish planning."""

MAX_BOOK_CHAPTERS = 200


def is_book_numbering(value: object) -> bool:
    """Check a Book numbering mode without coercing scalar YAML values."""
    return isinstance(value, int) and not isinstance(value, bool) and value in {0, 1, 2, 3}


def normalized_book_source_id(value: object) -> str | None:
    """Return a valid explicit Book chapter key, without modifying metadata."""
    key = value.strip() if isinstance(value, str) else ""
    if 1 <= len(key) <= 100 and all(
        ch.isascii() and (ch.isalnum() or ch in "._-") for ch in key
    ):
        return key
    return None
