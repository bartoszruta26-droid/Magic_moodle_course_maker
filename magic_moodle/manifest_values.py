"""Conversion shared by JSON export and metadata preflight."""
from __future__ import annotations

import math
from datetime import date, datetime
from pathlib import Path
from typing import Any


def manifest_json_value(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, Path):
        return value.as_posix()
    if isinstance(value, dict):
        result: dict[str, Any] = {}
        for key, item in value.items():
            json_key = str(key)
            if json_key in result:
                raise ValueError("Powtórzony klucz po konwersji do JSON.")
            result[json_key] = manifest_json_value(item)
        return dict(sorted(result.items()))
    if isinstance(value, (list, tuple)):
        return [manifest_json_value(item) for item in value]
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Manifest JSON nie może zawierać NaN ani nieskończoności.")
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise TypeError(f"Nieobsługiwany typ danych w manifeście: {type(value).__name__}")
