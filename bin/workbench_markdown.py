"""Markdown primitives shared by lint and current work discovery."""
import datetime
import re

HEADER_KEYS = ("status", "topic", "as-of", "read-when", "superseded-by")
STATUSES = ("active", "reference", "history")
SEPARATOR_ROW = re.compile(r"^\|?(\s*:?-+:?\s*\|)+\s*:?-*:?\s*$")
AS_OF = re.compile(r"(\d{4}-\d{2}-\d{2})(?: · .+)?")
LIST_ITEM = re.compile(r"[ \t]*(?:[-*+]|\d{1,9}[.)])(?:[ \t]|$)")
OLD_NAMES = re.compile(r"##\s+Old names\b", re.IGNORECASE)
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)", re.DOTALL)
LOOSE_FENCE = re.compile(r"([ \t]*)(`{3,}|~{3,})(.*)")
LOOSE_FENCE_CLOSE = re.compile(r"([ \t]*)(`{3,}|~{3,})[ \t]*")


def header_fields(lines, standard=None):
    """Validate the first seven lines without inspecting the body."""
    if lines[0] != "---":
        return [f"no header (the first line must be ---; see {standard or 'standard.md'}, The header)"], {}
    if lines[6] != "---":
        return ["header: line 7 must be --- (exactly seven lines: ---, five keys, ---)"], {}
    problems, fields = [], {}
    for number, line in enumerate(lines[1:6], start=2):
        key, colon, value = line.partition(":")
        if not colon or key not in HEADER_KEYS:
            problems.append(f"header: line {number} is not one of {', '.join(HEADER_KEYS)}")
        elif key in fields:
            problems.append(f"header: {key} appears twice")
        elif not value.strip():
            problems.append(f"header: {key} is empty")
        else:
            fields[key] = value.strip()
    if problems:
        return problems, fields
    if fields["status"] not in STATUSES:
        problems.append("header: status must be active, reference or history")
    match = AS_OF.fullmatch(fields["as-of"])
    if match is None:
        problems.append("header: as-of must be YYYY-MM-DD, optionally followed by ' · ' and what was checked")
    else:
        try:
            fields["date"] = datetime.date.fromisoformat(match.group(1))
        except ValueError:
            problems.append(f"header: as-of {match.group(1)} is not a date")
    return problems, fields


def table_rows(lines, wanted):
    """(line number, row) for the data rows of the tables in the sections whose
    heading (the last level-1 or level-2 heading, "" before any) wanted()
    accepts. Fenced code blocks are skipped."""
    rows, table, heading, fenced = [], [], "", False

    def flush():
        body = table[2:] if len(table) >= 2 and SEPARATOR_ROW.match(table[1][1]) else table
        rows.extend((n, r) for n, r in body if not SEPARATOR_ROW.match(r))
        table.clear()

    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not fenced and stripped.startswith("|") and wanted(heading):
            table.append((number, stripped))
            continue
        flush()
        if stripped.startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced and re.match(r"#{1,2}\s", stripped):
            heading = stripped
    flush()
    return rows


def index_path_text(path):
    """Keep a possible misplaced record out of diagnostics, even without spaces."""
    return "the indexed path" if "·" in path or path.startswith("Owner:") else path


def cell_path(row, base):
    """(path, None) from a row's first cell, or (None, problem)."""
    cell = first_cell(row)
    match = re.fullmatch(r"`([^`]+)`", cell)
    path = match.group(1).strip() if match else cell
    if not path or re.search(r"[\s`\x00]", path):
        if base == "context/":
            return None, "the first cell must be a path relative to context/"
        return None, f"the first cell must be a path relative to {base}, not {cell!r}"
    parts = path.rstrip("/").split("/")
    if path.startswith("/") or ".." in parts or "." in parts or "" in parts:
        shown = index_path_text(path) if base == "context/" else path
        return None, f"{shown} is not a plain path relative to {base}"
    return path, None


def first_cell(row):
    out, i, text = [], 0, row[1:]
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            out.append(text[i:i + 2])
            i += 2
            continue
        if text[i] == "|":
            break
        out.append(text[i])
        i += 1
    return "".join(out).strip()


def cells(row):
    """All the cells of a table row (escaped pipes kept), stripped."""
    out, cell, i, text = [], [], 0, row[1:] if row.startswith("|") else row
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            cell.append(text[i:i + 2])
            i += 2
            continue
        if text[i] == "|":
            out.append("".join(cell).strip())
            cell = []
        else:
            cell.append(text[i])
        i += 1
    rest = "".join(cell).strip()
    if rest:
        out.append(rest)
    return out


def indent(text):
    return len(text.expandtabs(4))


def loose_fence(line, in_list):
    """(run, indentation) of a fence opening on this line, or None: up to 3
    spaces, or more inside a list (a backtick fence's info string holds no
    backtick)."""
    match = LOOSE_FENCE.fullmatch(line)
    if match is None or (match.group(2)[0] == "`" and "`" in match.group(3)):
        return None
    if indent(match.group(1)) > 3 and not in_list:
        return None
    return match.group(2), indent(match.group(1))


def loose_close(line, fence):
    """The line closes the fence: the same character, at least as many, at
    most 3 spaces deeper than the opening."""
    run, depth = fence
    match = LOOSE_FENCE_CLOSE.fullmatch(line)
    return (match is not None and match.group(2)[0] == run[0] and len(match.group(2)) >= len(run)
            and indent(match.group(1)) <= depth + 3)


def printable(text):
    """Text for a message, with control characters escaped."""
    return "".join(c if c.isprintable() else repr(c)[1:-1] for c in text)


def index_rows(lines):
    """Yield line, path relative to context/ and any malformed index entry."""
    for number, row in table_rows(lines, lambda heading: not OLD_NAMES.match(heading)):
        path, problem = cell_path(row, "context/")
        yield number, path, problem
