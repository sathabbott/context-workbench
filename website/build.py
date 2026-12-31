"""Build the reader guides from the repository's Markdown in a fresh directory."""

import argparse
from pathlib import Path
import re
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


def quote_prefix(line, depth):
    """Return the markers for the enclosing blockquotes, including indentation."""
    if not depth:
        return ""
    match = re.match(r"[ \t]*>" * depth, line)
    return match[0] if match else ""


def prepare(text):
    r"""Adapt the GitHub Markdown for the reader guides.

    >>> print(prepare('# <img src="website/mark.svg" width="32" alt=""> Context Workbench'), end="")
    # Context Workbench

    >>> print(prepare("> - Parent\n>   - Child\n> - Next"), end="")
    > - Parent
    >
    >     - Child
    >
    > - Next

    >>> print(prepare("- Parent\n  - Child"), end="")
    - Parent
    <BLANKLINE>
        - Child

    >>> prepare("[Record](templates/current-work.md)").strip() == f"[Record]({BLOB}templates/current-work.md)"
    True

    >>> example = "```text\n> - Parent\n>   - Child\n```\n"
    >>> prepare(example) == example
    True
    """
    # The site header already shows the logo next to the project name.
    text = re.sub(r'^# <img src="website/mark\.svg"[^>]*> ', '# ', text)
    lines = text.splitlines()
    separators = {}
    quote_depth = 0
    for token in MarkdownIt().enable("table").parse(text):
        if token.type in ("list_item_open", "blockquote_open"):
            # For "- > - item", separate only the outermost block on that line.
            separators.setdefault(token.map[0], quote_depth)
        if token.type in ("blockquote_open", "blockquote_close"):
            quote_depth += token.nesting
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
                if not (href in {"LICENSE", "rules.md", "templates/WORKBENCH.md",
                                 "templates/current-work.md", "bin/verify-release.py"}
                        or href.startswith(("skills/", "example/"))):
                    continue
                for n in range(*token.map):
                    lines[n] = lines[n].replace(f"]({href})", f"]({BLOB}{href})")

        if token.type != "list_item_open":
            continue
        start, end = token.map
        # A bullet uses two columns, "1. " uses three. Python Markdown
        # wants four per level, including continuations and fenced code.
        width = len(token.info + token.markup) + 1
        padding = " " * (4 - width)
        for line in range(start + 1, end):
            prefix = quote_prefix(lines[line], quote_depth)
            if lines[line].rstrip() != prefix:
                lines[line] = prefix + padding + lines[line][len(prefix):]

    # Separate blocks without ending the quote that contains them.
    for line, depth in sorted(separators.items(), reverse=True):
        if not line:
            continue
        previous = lines[line - 1].rstrip()
        prefix = quote_prefix(previous, depth)
        if previous != prefix:
            lines.insert(line, prefix)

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
        for name in ("reading.css", "reading.js", "mark.svg"):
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
