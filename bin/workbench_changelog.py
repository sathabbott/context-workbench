"""Read the numbered changes of a Workbench CHANGELOG.

The newest entry is first. Only headings of the form
"## Change N: <title> (YYYY-MM-DD)" outside fenced code blocks count (a block
ends only at a matching fence). From the top, N runs down by one with no gap
or repeat: the first is the latest change, the last is the baseline, which
says everything a project must do to record its number. The baseline is
change BASELINE: a file that ends above it has lost that list, and nothing
numbered comes after it. Any other heading starting "## Change", or no
numbered change, makes the file unusable.
"""

import datetime
import re

CHANGE_HEADING = re.compile(r"## Change (0|[1-9][0-9]{0,8}): (.+) \((\d{4}-\d{2}-\d{2})\)")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
FENCE_CLOSE = re.compile(r" {0,3}(`{3,}|~{3,})[ \t]*")
# Folding older changes into a new baseline changes this number, as its own
# reviewed change (CONTRIBUTING.md).
BASELINE = 3


class Unusable(ValueError):
    """The numbered headings break the rule. The message names the line."""


def opens_fence(line):
    """The run of backticks or tildes that opens a fenced code block on this
    line, or None: up to three spaces, then at least three of one character;
    a backtick fence's info string holds no backtick."""
    match = FENCE.fullmatch(line)
    if match is None or (match.group(1)[0] == "`" and "`" in match.group(2)):
        return None
    return match.group(1)


def closes_fence(line, run):
    """The line closes the block opened by run: the same character, at least as
    many, and nothing after but spaces or tabs."""
    match = FENCE_CLOSE.fullmatch(line)
    return match is not None and match.group(1)[0] == run[0] and len(match.group(1)) >= len(run)


def change_range(lines):
    """(latest, baseline) for a CHANGELOG's lines, or Unusable."""
    numbers, fence = [], None
    for number, line in enumerate(lines, start=1):
        if fence:
            if closes_fence(line, fence):
                fence = None
            continue
        fence = opens_fence(line)
        indent = len(line) - len(line.lstrip(" "))
        if fence or indent > 3 or not line[indent:].startswith("## Change"):
            continue
        match = CHANGE_HEADING.fullmatch(line[indent:].rstrip())
        problem = None
        if match is None:
            problem = "not '## Change N: <title> (YYYY-MM-DD)'"
        elif not match.group(2).strip():
            problem = "an empty title"
        elif numbers and numbers[-1] == BASELINE:
            problem = f"change {match.group(1)} after change {BASELINE}, the baseline, which ends the list"
        elif numbers and int(match.group(1)) != numbers[-1] - 1:
            problem = (f"change {match.group(1)} where change {numbers[-1] - 1} comes next "
                       "(the newest change is first)")
        else:
            try:
                datetime.date.fromisoformat(match.group(3))
            except ValueError:
                problem = f"{match.group(3)} is not a date"
        if problem:
            raise Unusable(f"line {number}: {problem}")
        numbers.append(int(match.group(1)))
    if not numbers:
        raise Unusable("no numbered change")
    if numbers[-1] != BASELINE:
        raise Unusable(f"the oldest numbered change is {numbers[-1]}, but change {BASELINE}, the baseline, "
                       "must end the list")
    return numbers[0], BASELINE
