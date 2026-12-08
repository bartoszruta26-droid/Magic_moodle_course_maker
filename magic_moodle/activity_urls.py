"""Shared validation for external Moodle activity addresses."""

from urllib.parse import urlsplit


def normalize_activity_url(value: str) -> str | None:
    """Return a trimmed, absolute HTTP(S) URL, without making a request."""
    normalized = value.strip()
    if any(character.isspace() for character in normalized):
        return None
    try:
        parts = urlsplit(normalized)
        if parts.scheme.lower() not in {"http", "https"} or not parts.hostname:
            return None
        port = parts.port
        if port is not None and not 1 <= port <= 65535:
            return None
    except ValueError:
        return None
    return normalized
