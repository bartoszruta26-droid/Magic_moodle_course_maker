"""Regression coverage for audit findings AUD-002/006/016/019."""
from unittest.mock import patch

import pytest

from magic_moodle.course_export import _json_value
from magic_moodle.loader import CourseLoadError, _safe_path
from magic_moodle.moodle_api import MoodleAPIError, MoodleClient, MoodleConfig


def test_config_repr_omits_secret():
    config = MoodleConfig("https://moodle.example", "audit-test-secret")
    assert "audit-test-secret" not in repr(config)
    assert config.token == "audit-test-secret"


@pytest.mark.parametrize("body", [
    b'{"id": 1, "id": 2}',
    b'{"course": {"id": 1, "id": 2}}',
    b'{"value": NaN}',
    b'{"value": Infinity}',
    b'{"value": -Infinity}',
])
def test_rest_rejects_ambiguous_or_nonfinite_json(body):
    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def read(self, size=-1):
            return body

    class Opener:
        def open(self, *args, **kwargs):
            return Response()

    client = MoodleClient(MoodleConfig("https://moodle.example", "audit-test-secret"))
    with patch("urllib.request.build_opener", return_value=Opener()):
        with pytest.raises(MoodleAPIError, match="JSON"):
            client.call("core_webservice_get_site_info")


def test_nul_path_is_rejected_by_loader(tmp_path):
    with pytest.raises(CourseLoadError):
        _safe_path(tmp_path, "invalid\x00path", "test")


def test_manifest_rejects_colliding_stringified_keys():
    with pytest.raises(ValueError, match="Powtórzony klucz"):
        _json_value({1: "first", "1": "second"})
    assert _json_value({1: "first", "2": "second"}) == {"1": "first", "2": "second"}
