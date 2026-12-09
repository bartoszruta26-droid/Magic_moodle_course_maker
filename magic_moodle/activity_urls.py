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

def resolve_activity_url(resource: dict, config: dict) -> tuple[str | None, str | None]:
    """Resolve the established field precedence and classify a missing or invalid URL."""
    value = (resource.get("externalurl") or resource.get("url")
             or config.get("externalurl") or config.get("url"))
    if not isinstance(value, str) or not value.strip():
        return None, "URL_ADDRESS_MISSING"
    normalized = normalize_activity_url(value)
    if normalized is None:
        return None, "URL_ADDRESS_INVALID"
    return normalized, None
