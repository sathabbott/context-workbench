"""Read Workbench releases and project verification or upgrade records."""

import datetime
import re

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


def versions(lines):
    """Return the changelog releases, newest first, through the baseline."""
    releases, fence = [], None
    expected_minor = None
    for number, line in enumerate(lines, start=1):
        if fence:
            if closes_fence(line, fence):
                fence = None
            continue
        fence = opens_fence(line)
        indent = len(line) - len(line.lstrip(" "))
        heading = line[indent:].rstrip()
        if fence or indent > 3 or not VERSION_HEADING.match(heading):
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
            raise Unusable(f"line {number}: missing the project upgrade entry {version_text((version[0], expected_minor, 0, FINAL))}")
        if version[2] == 0:
            expected_minor -= 1
        releases.append(version)
    if not releases or releases[-1] != BASELINE:
        raise Unusable(f"the baseline {version_text(BASELINE)} must end the release entries")
    return releases


def adoption_target(release):
    """Return the minor's project upgrade target for a release."""
    return (*release[:2], 0, FINAL)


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


def checkpoint_problem(field, target):
    """Explain a newer or unsupported marker, or return None."""
    if not field:
        return None
    legacy = LEGACY.fullmatch(field)
    if legacy and int(legacy.group(1)) > 3:
        return f"legacy {field} has no known version mapping; keep it and check which Workbench wrote it"
    recorded = version_checkpoint(field)
    if recorded and recorded[:2] > target[:2]:
        return (f"project {field} is newer than this Workbench's target "
                f"{version_text(target)}; update your Workbench and keep the project marker")
    return None


def version_action(field, release, checkout):
    """Decide compatibility only. The caller has already checked tag consistency."""
    problem = checkpoint_problem(field, adoption_target(release))
    if problem:
        return "Stop", problem
    recorded = version_checkpoint(field)
    if not field or not field.startswith("verified "):
        if recorded and recorded[:2] == release[:2] and checkout != version_text(release):
            return "Legacy or unrecorded", "check prior steps. Do not repeat a completed upgrade or record a trial"
        return "Legacy or unrecorded", ("offer Upgrade a project, or Verify a release for proven fresh setup. "
                                        "Keep the existing field until approved")
    if recorded[:2] < release[:2]:
        return "Project upgrade", "offer Upgrade a project. Defer the upgrade and dependent work until approved"
    if checkout != version_text(release):
        return "Minor only", "continue independent work. Do not infer a patch or change the field"
    if recorded == release:
        return "Match", "no version action"
    if recorded[3] != FINAL or release[3] != FINAL:
        if recorded > release:
            return "Stop", "earlier checkout. Keep the private field and update the tools first"
        return "Candidate", "keep private. Ask the owner for checklist review and verification approval"
    if recorded > release:
        return "Older tools patch", "recommend updating. Ask once whether to update here, elsewhere or keep it"
    return "Verify patch", "start Verify a release in workbench-maintain. Keep the field until checks pass"
