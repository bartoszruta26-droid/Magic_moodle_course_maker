"""Conversion shared by JSON export and metadata preflight."""
from __future__ import annotations

import math
from datetime import date, datetime
from pathlib import Path
from typing import Any


def manifest_json_value(value: Any) -> Any:
    """Copy JSON-compatible values and reject circular container references."""
    try:
        return _convert(value, set())
    except RecursionError as error:
        raise ValueError("Struktura manifestu JSON jest zbyt głęboka.") from error


def manifest_text_is_utf8(value: str) -> bool:
    """Check that the original text can be written without substitutions."""
    try:
        value.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def _utf8_text(value: str) -> str:
    try:
        value.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ValueError("Tekst w metadanych manifestu musi dać się zapisać jako UTF-8.") from error
    return value


def _convert(value: Any, active: set[int]) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, Path):
        return _utf8_text(value.as_posix())
    if isinstance(value, (dict, list, tuple)):
        identity = id(value)
        if identity in active:
            raise ValueError("Manifest JSON nie może zawierać odwołań cyklicznych.")
        active.add(identity)
        try:
            if isinstance(value, dict):
                result: dict[str, Any] = {}
                for key, item in value.items():
                    json_key = _utf8_text(str(key))
                    if json_key in result:
                        raise ValueError("Powtórzony klucz po konwersji do JSON.")
                    result[json_key] = _convert(item, active)
                return dict(sorted(result.items()))
            return [_convert(item, active) for item in value]
        finally:
            active.remove(identity)
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Manifest JSON nie może zawierać NaN ani nieskończoności.")
    if isinstance(value, str):
        return _utf8_text(value)
    if value is None or isinstance(value, (int, float, bool)):
        return value
    raise TypeError(f"Nieobsługiwany typ danych w manifeście: {type(value).__name__}")
