"""Validation for options shared by Book export and publish planning."""


def is_book_numbering(value: object) -> bool:
    """Check a Book numbering mode without coercing scalar YAML values."""
    return isinstance(value, int) and not isinstance(value, bool) and value in {0, 1, 2, 3}
