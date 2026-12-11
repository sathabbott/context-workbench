"""Read Workbench release headings and project adoption checkpoints."""

import datetime
import re

NUMBER = r"(0|[1-9][0-9]{0,8})"
VERSION = rf"v{NUMBER}\.{NUMBER}\.{NUMBER}"
RELEASE_HEADING = re.compile(rf"## ({VERSION}) \((\d{{4}}-\d{{2}}-\d{{2}})\)")
VERSION_HEADING = re.compile(r"##[ \t]*(?:[vV](?![A-Za-z])|[0-9]+\.[0-9]|(?i:version)[ \t]+[vV]?[0-9]|Change\b)")
LEGACY = re.compile(rf"change {NUMBER}")
ADOPTION_FIELD = re.compile(r"(?:change|version)\b|[vV][0-9]", re.IGNORECASE)
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
FENCE_CLOSE = re.compile(r" {0,3}(`{3,}|~{3,})[ \t]*")
# Folding older releases into a new baseline updates this constant after review.
BASELINE = (0, 4, 0)


class Unusable(ValueError):
    """The release headings break the rule. The message names the line."""


class InvalidCheckpoint(ValueError):
    """The project's adoption field is malformed or ambiguous."""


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
    """Format a numeric release or adoption version."""
    return "v" + ".".join(str(part) for part in version)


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
            raise Unusable(f"line {number}: expected '## vMAJOR.MINOR.PATCH (YYYY-MM-DD)'")
        name, major, minor, patch, date = match.groups()
        version = int(major), int(minor), int(patch)
        try:
            datetime.date.fromisoformat(date)
        except ValueError as e:
            raise Unusable(f"line {number}: {date} is not a date") from e
        if releases and (version >= releases[-1] or releases[-1] == BASELINE):
            raise Unusable(f"line {number}: {name} is not a release before {version_text(releases[-1])}")
        if version[0] != BASELINE[0]:
            raise Unusable(f"line {number}: no major-version transition is defined for {name}")
        if expected_minor is None:
            expected_minor = version[1]
        if version[1] != expected_minor:
            raise Unusable(f"line {number}: missing the project upgrade entry {version_text((version[0], expected_minor, 0))}")
        if version[2] == 0:
            expected_minor -= 1
        releases.append(version)
    if not releases or releases[-1] != BASELINE:
        raise Unusable(f"the baseline {version_text(BASELINE)} must end the release entries")
    return releases


def adoption_target(release):
    """Return the minor's project upgrade target for a release."""
    return (*release[:2], 0)


def checkpoint(first):
    """Return the adoption field exactly as written, or None when unrecorded."""
    if not first.startswith("Context root: "):
        return None
    fields = first.split(" · ")[1:]
    if not fields or (len(fields) == 1 and not ADOPTION_FIELD.match(fields[0].strip())):
        return None
    field = fields[-1]
    if (len(fields) > 2
            or (len(fields) == 2 and ADOPTION_FIELD.match(fields[0].strip()))
            or not re.fullmatch(rf"version {VERSION}|change {NUMBER}", field)):
        raise InvalidCheckpoint("the adoption checkpoint must be a single final ' · version vMAJOR.MINOR.PATCH' "
                                "or legacy ' · change N' with no leading zeros")
    return field


def version_checkpoint(field):
    """Return the numeric version in a validated checkpoint, or None for legacy."""
    if field and field.startswith("version "):
        return tuple(int(part) for part in field.removeprefix("version v").split("."))
    return None


def checkpoint_problem(field, target):
    """Explain a newer or unsupported marker, or return None."""
    if not field:
        return None
    legacy = LEGACY.fullmatch(field)
    if legacy and int(legacy.group(1)) > 3:
        return f"legacy adoption {field} has no known version mapping; keep it and check which Workbench wrote it"
    adopted = version_checkpoint(field)
    if adopted and adopted[:2] > target[:2]:
        return (f"project adoption {version_text(adopted)} is newer than this Workbench's target "
                f"{version_text(target)}; update your Workbench and keep the existing marker")
    return None
