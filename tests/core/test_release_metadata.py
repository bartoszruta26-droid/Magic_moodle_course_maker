"""Keep independent release tracks explicit and mirrored plugin metadata aligned."""
import json
from pathlib import Path
import re
import sys

import pytest

from magic_moodle import __version__

ROOT = Path(__file__).resolve().parents[2]


def test_chatgpt_plugin_manifests_agree():
    directory = ROOT / "plugins" / "magic-moodle-course-maker-plugin"
    public = json.loads((directory / "plugin.json").read_text(encoding="utf-8"))
    codex = json.loads((directory / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    for field in ("name", "version", "repository", "description"):
        assert public[field] == codex[field], field
    assert re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", public["version"])


def test_readme_matches_independent_source_versions():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    plugin = json.loads((ROOT / "plugins/magic-moodle-course-maker-plugin/plugin.json").read_text(encoding="utf-8"))
    php = (ROOT / "moodle-plugin/local/magicmoodle/version.php").read_text(encoding="utf-8")
    release = re.search(r"\$plugin->release\s*=\s*'([^']+)'", php).group(1)
    build = re.search(r"\$plugin->version\s*=\s*(\d+)", php).group(1)
    assert f"| Rdzeń Python | {__version__} |" in readme
    assert f"| Pakiet ChatGPT | {plugin['version']} |" in readme
    row = next(line for line in readme.splitlines() if line.startswith("| Dodatek Moodle"))
    assert release in row and build in row


@pytest.mark.skipif(sys.version_info < (3, 11), reason="stdlib tomllib starts with Python 3.11")
def test_python_version_from_single_source():
    import tomllib
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert "version" in data["project"]["dynamic"]
    assert data["tool"]["setuptools"]["dynamic"]["version"]["attr"] == "magic_moodle.__version__"
