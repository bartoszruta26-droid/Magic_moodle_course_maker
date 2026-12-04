"""Small offline utilities used by repository script wrappers."""
from __future__ import annotations
import argparse
import re
import unicodedata
from pathlib import Path
import yaml
from .markdown import render_markdown
from .io_utils import atomic_write_text

def read_text(path: Path, limit: int = 10 * 1024 * 1024) -> str:
    if path.is_symlink() or not path.is_file() or path.stat().st_size > limit:
        raise ValueError(f"Invalid or oversized input: {path}")
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("Input exceeds byte limit.")
    return raw.decode("utf-8")

def convert_markdown(source: Path, output: Path, *, heading_offset: int = 0):
    if source.resolve() == output.resolve() or output.exists() or output.is_symlink():
        raise ValueError("Output must be a new file, distinct from input.")
    return atomic_write_text(output, render_markdown(read_text(source), heading_offset=heading_offset))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    md = sub.add_parser("md-html")
    md.add_argument("source", type=Path)
    md.add_argument("output", type=Path)
    md.add_argument("--heading-offset", type=int, default=0)
    args = parser.parse_args()
    try:
        if args.command == "md-html":
            convert_markdown(args.source, args.output, heading_offset=args.heading_offset)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
