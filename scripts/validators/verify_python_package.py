"""Verify the locally built Python distributions without extracting archives."""
from __future__ import annotations

import argparse
import configparser
from email.parser import BytesParser
from pathlib import Path
import re
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ("webui/static/index.html", "webui/static/styles.css", "webui/static/app.js")
ENTRY_POINTS = {"magic-moodle": "magic_moodle.cli:main",
                "magic-moodle-webui": "webui.server:main",
                "magic-moodle-tui": "tui.app:main",
                "magic-moodle-desktop": "desktopgui.app:main",
                "magic-moodle-api": "api.server:main"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_metadata(raw, version):
    metadata = BytesParser().parsebytes(raw)
    require(metadata.get("Name") == "magic-moodle-course-maker", "Wrong distribution name.")
    require(metadata.get("Version") == version, "Distribution version differs from source.")


def verify(directory, root=ROOT):
    source = (root / "magic_moodle/__init__.py").read_text(encoding="utf-8")
    match = re.search(r'^__version__\s*=\s*"([^"]+)"', source, re.MULTILINE)
    require(match is not None, "Source version not found.")
    version = match.group(1)
    wheels = sorted(directory.glob("*.whl"))
    sdists = sorted(directory.glob("*.tar.gz"))
    require(len(wheels) == len(sdists) == 1, "Expected exactly one wheel and sdist.")
    with zipfile.ZipFile(wheels[0]) as wheel:
        names = wheel.namelist()
        require(len(names) == len(set(names)), "Duplicate wheel member.")
        metadata = [n for n in names if n.endswith(".dist-info/METADATA")]
        require(len(metadata) == 1, "Expected one wheel metadata file.")
        verify_metadata(wheel.read(metadata[0]), version)
        ep = metadata[0].removesuffix("METADATA") + "entry_points.txt"
        entries = configparser.ConfigParser()
        entries.read_string(wheel.read(ep).decode("utf-8"))
        require(dict(entries["console_scripts"]) == ENTRY_POINTS, "Unexpected console scripts.")
        for path in ASSETS:
            require(path in names, "Missing wheel asset: " + path)
            require(wheel.read(path) == (root / path).read_bytes(), "Changed wheel asset: " + path)
    with tarfile.open(sdists[0], "r:gz") as sdist:
        members = sdist.getmembers()
        names = [m.name for m in members]
        require(len(names) == len(set(names)), "Duplicate sdist member.")
        roots = {n.split("/", 1)[0] for n in names}
        require(len(roots) == 1, "Expected a single sdist root.")
        prefix = roots.pop() + "/"
        for path in ("PKG-INFO", *ASSETS):
            member = sdist.getmember(prefix + path)
            require(member.isfile(), "Nonregular sdist member: " + path)
            with sdist.extractfile(member) as stream:
                raw = stream.read()
            if path == "PKG-INFO":
                verify_metadata(raw, version)
            else:
                require(raw == (root / path).read_bytes(), "Changed sdist asset: " + path)
    print(f"Verified Python wheel and sdist version {version}, console scripts and WebUI assets.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    verify(parser.parse_args().directory)
