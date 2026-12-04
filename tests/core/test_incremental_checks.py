from magic_moodle.incremental_checks import select


def fixture(tmp_path):
    files = {
        "magic_moodle/__init__.py": "",
        "magic_moodle/a.py": "VALUE = 1",
        "magic_moodle/b.py": "from .a import VALUE",
        "magic_moodle/c.py": "OTHER = 2",
        "tests/core/test_b.py": "from magic_moodle import b",
        "tests/core/test_c.py": "from magic_moodle.c import OTHER",
    }
    for name, source in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")
    return tmp_path


def test_transitive_import_impact(tmp_path):
    result = select(fixture(tmp_path), ["magic_moodle/a.py"])
    assert result["mode"] == "focused"
    assert result["tests"] == ["tests/core/test_b.py"]
    assert result["affected_modules"] == ["magic_moodle.a", "magic_moodle.b"]
    assert result["full_ci_required"]


def test_unknown_or_removed_path_never_suppresses_tests(tmp_path):
    root = fixture(tmp_path)
    for paths in (["pyproject.toml"], ["magic_moodle/removed.py"], []):
        result = select(root, paths)
        assert result["mode"] == "full"
        assert len(result["tests"]) == 2


def test_dynamic_import_is_conservatively_affected(tmp_path):
    root = fixture(tmp_path)
    (root / "magic_moodle/c.py").write_text("import importlib\nimportlib.import_module('magic_moodle.a')", encoding="utf-8")
    result = select(root, ["magic_moodle/a.py"])
    assert result["mode"] == "full"


def test_changed_test_selected(tmp_path):
    result = select(fixture(tmp_path), ["tests/core/test_c.py"])
    assert result["tests"] == ["tests/core/test_c.py"]
    assert result["full_ci_required"]
