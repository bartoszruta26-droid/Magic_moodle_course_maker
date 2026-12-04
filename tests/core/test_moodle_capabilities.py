from magic_moodle.moodle_capabilities import inspect_capabilities


def test_capability_probe_is_read_only_and_distinguishes_companion():
    class Fake:
        def site_info(self):
            return {"release": "4.1.8", "version": "2022112808",
                    "functions": [{"name": "core_course_get_contents"},
                                  {"name": "local_magicmoodle_create_book"}],
                    "private": "do not return"}
        def __getattr__(self, name):
            raise AssertionError("Unexpected call: " + name)
    result = inspect_capabilities(Fake())
    assert result["release"] == "4.1.8"
    assert result["standard_available"] == ["core_course_get_contents"]
    assert result["companion_available"] == ["local_magicmoodle_create_book"]
    assert "local_magicmoodle_create_quiz" in result["pilot_missing"]
    assert "private" not in result
    assert result["remote_writes"] == 0


import pytest
from magic_moodle.moodle_api import MoodleAPIError


@pytest.mark.parametrize("functions", [None, {}, [None], [{"name": 123}]])
def test_probe_rejects_malformed_inventory(functions):
    class Fake:
        def site_info(self):
            return {"functions": functions}
    with pytest.raises(MoodleAPIError, match="inventory"):
        inspect_capabilities(Fake())
