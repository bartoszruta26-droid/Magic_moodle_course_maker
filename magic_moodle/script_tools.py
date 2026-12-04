"""Small offline utilities used by repository script wrappers."""
from __future__ import annotations
import argparse
import re
import unicodedata
from pathlib import Path
import yaml
from urllib.parse import urlsplit, unquote
from markdown_it import MarkdownIt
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

def slugify(value: str) -> str:
    value = value.replace("ł", "l").replace("Ł", "L")
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")[:55].rstrip("-")
    if not slug:
        raise ValueError("No ASCII slug can be generated.")
    return slug

def validate_yaml(path: Path) -> int:
    files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.suffix.lower() in {".yaml", ".yml"})
    if not files:
        raise ValueError("No YAML files found.")
    for item in files:
        value = yaml.safe_load(read_text(item, 2 * 1024 * 1024))
        if value is None:
            raise ValueError(f"Empty YAML: {item}")
    return len(files)

def check_links(root: Path) -> list[str]:
    """Check local Markdown links and images only; never contact remote hosts."""
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a course directory.")
    problems = []
    parser = MarkdownIt("default", {"html": False})
    for source in sorted(root.rglob("*.md")):
        if source.is_symlink():
            problems.append(f"{source.relative_to(root)}: symlink source")
            continue
        for token in parser.parse(read_text(source)):
            for child in token.children or []:
                if child.type not in {"link_open", "image"}:
                    continue
                href = child.attrGet("href" if child.type == "link_open" else "src")
                if not href:
                    continue
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                path = (source.parent / unquote(url.path)).resolve()
                if not path.is_relative_to(root) or not path.exists():
                    problems.append(f"{source.relative_to(root)}: unresolved local link {href}")
    return problems

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    md = sub.add_parser("md-html")
    md.add_argument("source", type=Path)
    md.add_argument("output", type=Path)
    md.add_argument("--heading-offset", type=int, default=0)
    slug = sub.add_parser("slugify")
    slug.add_argument("text")
    yml = sub.add_parser("yaml")
    yml.add_argument("path", type=Path)
    links = sub.add_parser("links")
    links.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "md-html":
            convert_markdown(args.source, args.output, heading_offset=args.heading_offset)
        elif args.command == "slugify":
            print(slugify(args.text))
        elif args.command == "yaml":
            print(f"YAML syntax checked: {validate_yaml(args.path)} file(s)")
        elif args.command == "links":
            problems = check_links(args.root)
            for problem in problems:
                print(problem)
            print(f"Local link issues: {len(problems)}; external URLs not checked.")
            return int(bool(problems))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        parser.exit(2, f"{exc}\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
