"""Read Workbench releases and project verification or upgrade records."""

import datetime
import re
from typing import NamedTuple

NUMBER = r"(0|[1-9][0-9]{0,8})"
STABLE = rf"v{NUMBER}\.{NUMBER}\.{NUMBER}"
# A minor can have numbered candidates. The final release sorts after them.
VERSION = rf"v{NUMBER}\.{NUMBER}\.(?:0-rc\.([1-9][0-9]{{0,8}})|{NUMBER})"
FINAL = float("inf")
RELEASE_HEADING = re.compile(rf"## ({VERSION}) \((?P<date>\d{{4}}-\d{{2}}-\d{{2}})\)")
VERSION_HEADING = re.compile(r"##[ \t]*(?:[vV](?![A-Za-z])|[0-9]+\.[0-9]|(?i:version)[ \t]+[vV]?[0-9]|Change\b)")
LEGACY = re.compile(rf"change {NUMBER}")
CHECKPOINT = rf"verified {VERSION}|version {STABLE}|change {NUMBER}"
ADOPTION_FIELD = re.compile(r"(?:·\s*|\s+)(?:change\b|version\b|verified\b|v[0-9])", re.IGNORECASE)
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
FENCE_CLOSE = re.compile(r" {0,3}(`{3,}|~{3,})[ \t]*")
# Folding older releases into a new baseline updates this constant after review.
BASELINE = (0, 4, 0, FINAL)
MINIMUM_SINCE = (0, 6)
MINOR = rf"v{NUMBER}\.{NUMBER}"
DECLARATION = re.compile(r"(?i)(?:Software minor|Project upgrade)\s*:")


class Unusable(ValueError):
    """The release headings break the rule. The message names the line."""


class InvalidCheckpoint(ValueError):
    """The project's version field is malformed or ambiguous."""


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


def version_text(version):
    """Format a numeric Workbench version."""
    return "v" + ".".join(map(str, version[:3])) + ("" if version[3] == FINAL else f"-rc.{version[3]}")


def parse(name):
    """Return a version that sorts numerically, with candidates before the final release."""
    major, minor, candidate, patch = re.fullmatch(VERSION, name).groups()
    return int(major), int(minor), int(patch or 0), int(candidate) if candidate else FINAL


def minor_text(version):
    return f"v{version[0]}.{version[1]}"


class History(NamedTuple):
    release: tuple
    software: tuple
    upgrades: tuple  # Required checklists, oldest first.

    @property
    def target(self):
        return self.upgrades[-1]

    def newer_verification(self, field):
        """Preserve compatible rules beyond this history. Compare patches only between finals."""
        if self.software < MINIMUM_SINCE or not field or not field.startswith("verified "):
            return False
        recorded = version_checkpoint(field)
        return (recorded[:2] > self.software
                or recorded[:2] == self.software == self.release[:2]
                and recorded[3] == self.release[3] == FINAL and recorded > self.release)


def versions(lines):
    """Validate the whole local history before returning any version fact."""
    releases, upgrades = [], []
    fence = pending = development = None
    draft = False
    expected_minor = None
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        if fence:
            if closes_fence(line, fence):
                fence = None
            continue
        # A declaration is the first nonblank line after its own heading.
        if pending == "draft":
            pending = None
            match = re.fullmatch(rf"Software minor: {MINOR}", line)
            if match:
                development = tuple(map(int, match.groups()))
                continue
        elif pending:
            if line == "Project upgrade: required" and not releases[-1][2]:
                upgrades.append((*releases[-1][:2], 0, FINAL))
            elif line != "Project upgrade: none":
                raise Unusable(f"line {number}: declare 'Project upgrade: required' or "
                               "'Project upgrade: none' after the release heading. A patch requires 'none'")
            pending = None
            continue
        fence = opens_fence(line)
        indent = len(line) - len(line.lstrip(" "))
        heading = line[indent:].rstrip()
        if fence or indent > 3:
            continue
        if heading == "## Unreleased":
            if draft or releases:
                raise Unusable(f"line {number}: use a single Unreleased heading before dated releases")
            draft = True
            pending = "draft"
            continue
        if DECLARATION.match(heading):
            raise Unusable(f"line {number}: misplaced, repeated or malformed version declaration")
        if not VERSION_HEADING.match(heading):
            continue
        match = RELEASE_HEADING.fullmatch(heading)
        if match is None:
            raise Unusable(f"line {number}: expected '## vMAJOR.MINOR.PATCH (YYYY-MM-DD)' or a minor release candidate")
        name, date = match.group(1, "date")
        version = parse(name)
        try:
            datetime.date.fromisoformat(date)
        except ValueError as e:
            raise Unusable(f"line {number}: {date} is not a date") from e
        if releases and (version >= releases[-1] or releases[-1] == BASELINE):
            raise Unusable(f"line {number}: {name} is not a release before {version_text(releases[-1])}")
        if version[3] != FINAL and releases:
            raise Unusable(f"line {number}: a candidate must be the newest entry")
        if version[0] != BASELINE[0]:
            raise Unusable(f"line {number}: no major-version transition is defined for {name}")
        if expected_minor is None:
            expected_minor = version[1]
        if version[1] != expected_minor:
            raise Unusable(f"line {number}: missing the release entry {version_text((version[0], expected_minor, 0, FINAL))}")
        if version[2] == 0:
            expected_minor -= 1
        releases.append(version)
        if version > (0, 5, 0, FINAL):
            pending = "release"
        elif not version[2]:
            upgrades.append((*version[:2], 0, FINAL))
    if pending == "release":
        raise Unusable("missing Project upgrade declaration")
    if not releases or releases[-1] != BASELINE:
        raise Unusable(f"the baseline {version_text(BASELINE)} must end the release entries")
    newest = releases[0]
    if development and (development != (newest[0], newest[1] + 1) or newest[3] != FINAL):
        raise Unusable("Software minor must name the next minor after the latest final release")
    return History(newest, development or newest[:2], tuple(reversed(upgrades)))


def checkpoint(first, root_path=None):
    """Return the version field exactly as written, or None when unrecorded."""
    # A stale or mistyped root cannot invalidate the version field.
    # Split on the exact separator. A looser one should trigger review,
    # never instructions to erase the version.
    root, *fields = first.split(" · ")
    # A loose separator may be inside root. Ignore heading text before
    # the first dot, but inspect the full line when the dot is missing.
    start = max(0, first.find("·"))
    if (not first.lstrip().lower().startswith("context root")
            and " · standard: " not in first and not ADOPTION_FIELD.search(first, start)):
        return None
    # A folder name can itself end in "version vX.Y.Z". With no
    # standard field, compare the name to the actual folder first.
    dot_root = re.match(r"\s*context\s+root:\s*\.\s", root, re.IGNORECASE)
    hidden = ("·" in root or dot_root) and ADOPTION_FIELD.search(root)
    if fields and re.match(r"\s*standard\s*:", fields[0], re.IGNORECASE):
        hidden = hidden or ADOPTION_FIELD.search(fields.pop(0))
    elif root != f"Context root: {root_path}":
        hidden = hidden or re.search(rf"\s(?:{CHECKPOINT})$", root)
    if not hidden and not fields:
        return None
    if hidden or len(fields) != 1 or not re.fullmatch(CHECKPOINT, fields[0]):
        raise InvalidCheckpoint("use a single final ' · verified vMAJOR.MINOR.PATCH' or "
                                "' · verified vMAJOR.MINOR.0-rc.N' with N from 1 and no leading zeros. "
                                "Preserve legacy ' · version vMAJOR.MINOR.PATCH' or ' · change N' until upgrade")
    return fields[0]


def version_checkpoint(field):
    """Both forms identify the minor. Only 'verified' attests to the exact release."""
    if field and field.startswith(("verified ", "version ")):
        return parse(field.split(" ")[1])
    return None


def minimum(text, heading="## Workbench version"):
    """A single declaration in its managed slot. Earlier instructions lack it."""
    lines = text.splitlines()
    # In the managed slot, even a damaged declaration needs review.
    # Elsewhere an owner's wrapped sentence may start with "requires Workbench for ...".
    found = []
    previous = None
    for n, line in enumerate(lines):
        if not line.strip():
            continue
        prefix = re.match(r"\s*requires\s+workbench\b", line, re.I)
        if prefix and (previous == heading or re.match(r"\s*(?:[:=]|v?\d|$)", line[prefix.end():], re.I)):
            found.append((n, previous))
        previous = line
    if not found:
        return None
    n, prior = found[0]
    match = re.fullmatch(rf"Requires Workbench: {MINOR}", lines[n])
    fence = None
    for line in lines[:n]:
        if not fence:
            fence = opens_fence(line)
        elif closes_fence(line, fence):
            fence = None
    if fence or not match or len(found) != 1 or prior != heading or lines.count(heading) != 1:
        raise InvalidCheckpoint(f"line {n + 1}: use one 'Requires Workbench: vMAJOR.MINOR' inside the managed instructions")
    result = tuple(map(int, match.groups()))
    if result < MINIMUM_SINCE:
        raise InvalidCheckpoint("the minimum for these instructions cannot be below Workbench v0.6")
    return result


def checkpoint_problem(field, software, minimum=None):
    """Compare required readers to local capability, never to the last checklist."""
    legacy = LEGACY.fullmatch(field or "")
    if legacy and int(legacy.group(1)) > 3:
        return f"legacy {field} has no known version mapping; keep it and check which Workbench wrote it"
    recorded = version_checkpoint(field)
    if recorded and recorded[0] != software[0]:
        return f"unsupported major in {field}. Keep the marker and ask the owner for a supported transition"
    if minimum and (minimum[0] != software[0] or minimum > software[:2]):
        return (f"project requires Workbench {minor_text(minimum)}. This checkout supports {minor_text(software)}. "
                "Update the tools before continuing")
    if recorded and recorded[:2] > software[:2]:
        if not minimum or not field.startswith("verified ") or recorded[3] != FINAL:
            return (f"project {field} is newer than this Workbench's software minor {minor_text(software)}. "
                    f"Keep the marker and update your Workbench. Check the minimum before continuing")
    if recorded and field.startswith("verified ") and recorded[:2] >= MINIMUM_SINCE and not minimum:
        return f"missing 'Requires Workbench' minimum, so keep {field} and restore the reviewed rules"
    return None


def version_action(field, info, checkout, minimum=None):
    """Decide compatibility only. The caller has already checked tag consistency."""
    release = info.release
    problem = checkpoint_problem(field, info.software, minimum)
    if problem:
        return "Stop", problem
    recorded = version_checkpoint(field)
    if not field or not field.startswith("verified "):
        if checkout != version_text(release) or release[:2] != info.software:
            return "Legacy or unrecorded", "check prior steps. Continue independent work. No verification on this checkout"
        return "Legacy or unrecorded", ("offer Upgrade a project, or Verify a release for proven fresh setup. "
                                        "Keep the existing field until approved")
    if recorded[:2] > info.software:
        return "Compatible newer verification", (f"project {field} requires {minor_text(minimum)}. "
                                                "Keep the rules and marker. Use matching trusted tools before editing")
    steps = [version_text(v) for v in info.upgrades if v[:2] > recorded[:2]]
    if steps:
        return "Project upgrade", (f"offer Upgrade a project for {', '.join(steps)} in this order. "
                                   "Defer the upgrade and dependent work until approved")
    if checkout != version_text(release) or release[:2] != info.software:
        return "Minor only", "continue independent work. Do not infer a patch, verify or change the field"
    if recorded == release:
        return "Match", "no version action"
    if recorded[3] != FINAL or release[3] != FINAL:
        if recorded > release:
            return "Stop", "earlier checkout. Keep the private field and update the tools first"
        return "Candidate", "keep private. Ask the owner for checklist review and verification approval"
    if recorded > release:
        return "Older tools patch", "recommend updating. Ask once whether to update here, elsewhere or keep it"
    if recorded[:2] < release[:2]:
        return "Optional verification", "continue. Offer Verify a release. Keep the field until checks pass"
    return "Verify patch", "start Verify a release in workbench-maintain. Keep the field until checks pass"
