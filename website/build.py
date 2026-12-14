"""Build the reader guides from the repository's Markdown in a fresh directory."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib

from markdown_it import MarkdownIt


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CONFIG = HERE / "zensical.toml"
PROJECT = tomllib.loads(CONFIG.read_text(encoding="utf-8"))["project"]
BLOB = "https://github.com/sathabbott/context-workbench/blob/main/"


def prepare(text):
    """Adapt GitHub list indentation and expandable sections for Python Markdown."""
    lines = text.splitlines()
    items = set()
    for token in MarkdownIt().enable("table").parse(text):
        if token.type == "html_block" and token.content.startswith("<details>"):
            n = token.map[0]
            lines[n] = lines[n].replace("<details>", '<details markdown="1">', 1)
        if token.type == "inline":
            # Link to repository sources outside the guides. Only change
            # actual links, so examples in fenced code stay verbatim.
            for link in token.children:
                if link.type != "link_open":
                    continue
                href = link.attrGet("href")
                if not (href in {"LICENSE", "rules.md", "make-data.py"}
                        or href.startswith("skills/")):
                    continue
                target = "tutorial/make-data.py" if href == "make-data.py" else href
                for n in range(*token.map):
                    lines[n] = lines[n].replace(f"]({href})", f"]({BLOB}{target})")

        if token.type != "list_item_open":
            continue
        start, end = token.map
        items.add(start)
        # A bullet uses two columns, "1. " uses three. Python Markdown
        # wants four per level, including continuations and fenced code.
        width = len(token.info + token.markup) + 1
        padding = " " * (4 - width)
        for line in range(start + 1, end):
            if lines[line]:
                lines[line] = padding + lines[line]

    # Separate items so a paragraph or fence can't swallow the next item.
    for line in sorted(items, reverse=True):
        if line and lines[line - 1].strip():
            lines.insert(line, "")

    return "\n".join(lines) + "\n"


def build(output):
    """Stage only the pages in the sidebar and their assets, then build strictly."""
    with tempfile.TemporaryDirectory() as folder:
        docs = Path(folder) / "docs"
        shutil.copyfile(CONFIG, Path(folder) / CONFIG.name)
        for group in PROJECT["nav"]:
            entries, = group.values()
            for entry in entries:
                name, = entry.values()
                if name.startswith("https://"):
                    continue
                source = ROOT / name
                if source.resolve().relative_to(ROOT) != Path(name) or source.suffix != ".md":
                    raise ValueError(f"Expected a Markdown file in this repository: {name}")
                dest = docs / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(prepare(source.read_text(encoding="utf-8")), encoding="utf-8")
        shutil.copyfile(ROOT / "tutorial/spectrum.svg", docs / "tutorial/spectrum.svg")
        for name in ("reading.css", "mark.svg"):
            shutil.copyfile(HERE / name, docs / name)
        subprocess.run(
            [sys.executable, "-m", "zensical", "build", "--strict"], cwd=folder, check=True
        )
        shutil.copytree(Path(folder) / "site", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new folder for the finished site")
    args = parser.parse_args()
    if args.output.exists():
        parser.error(f"{args.output} already exists. Choose a new folder.")
    build(args.output)
