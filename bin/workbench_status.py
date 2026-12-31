"""Read the small Markdown convention for current work. Never infer permission."""
import re
from dataclasses import dataclass, field
from difflib import get_close_matches

from workbench_markdown import CODE_SPAN, LIST_ITEM, cells, loose_close, loose_fence

LABELS = "Current work|Next|Hold|Waiting for"
NEAR = LABELS.lower().split("|") + ["owner"]
FIELD = re.compile(rf"(?:\*\*({LABELS})\*\*(?:[ \t]*·|$)|(Owner):)[ \t]*(.*)")
ITEM = re.compile(r"([ \t]*)- +(?:\[([ xX])\] +)?(.*)")
EXTRA_FIELD = re.compile(rf"\*\*(?:{LABELS})\*\*\s*·")
POSSIBLE = re.compile(r"\b(?:hold|holds(?=\s*[:·])|until|do not|must not|don['’]t|embargo|"
                      r"waiting for|current work|retain|pending transfer|handoff pending|keep .{0,40}dormant)\b|"
                      r"\bowner\s*:|\*\*\s*next\b", re.I)
CLOSED = re.compile(r" {0,3}##\s+Done:", re.I)
TRANSFER = re.compile(r"\b(?:pending transfer|handoff pending)\b", re.I)
UNCHECKED = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[ \]")


def possible(text):
    if POSSIBLE.search(text):
        return True
    for name in re.findall(r"\*\*([^*\n]{2,18})\*\*", text):
        if get_close_matches(name.strip().lower(), NEAR, n=1, cutoff=0.72):
            return True
    return False


@dataclass
class Scan:
    # One entry per task, standalone hold or table row. Keep line numbers
    # rather than rebuilding a lossy summary from the masked text.
    entries: list = field(default_factory=list)
    gaps: list = field(default_factory=list)

    def gap(self, line, message, severity=0):
        self.gaps.append((line, message, severity))

    def error(self, line, message):
        self.gap(line, message, 1)

    @property
    def status(self):
        return max((severity for _, _, severity in self.gaps), default=0)


def visible(lines, result):
    """Mask inline examples, quotes and comments. Track the actual fence."""
    fence = comment = None
    in_list = False
    for number, raw in enumerate(lines[7:], 8):
        if fence:
            if loose_close(raw, fence):
                fence = None
            continue
        if not comment:
            if re.match(r"\s*(?:(?:[-+*]|\d+[.)])\s+)?>", raw):
                if possible(raw):
                    result.gap(number, "possible record in a quotation")
                yield number, ""
                continue
            # A fence may start on a list marker or in its indented body.
            item = LIST_ITEM.match(raw)
            if item:
                in_list = True
            opening = " " * item.end() + raw[item.end():] if item else raw
            fence = loose_fence(opening, in_list)
            if fence:
                start = number
                yield number, ""
                continue
        # Protect code spans before looking for comment delimiters. Use
        # a nonblank mask so a value consisting of inline code is a value.
        text = CODE_SPAN.sub(lambda m: "x" * len(m[0]), raw)
        kept = ""
        while text:
            if comment:
                hidden, end, text = text.partition("-->")
                if possible(hidden):
                    result.gap(number, "possible record in a comment")
                if end:
                    comment = None
            else:
                prefix, opening, text = text.partition("<!--")
                kept += prefix
                if opening:
                    comment = number
        if kept.strip() and not kept.startswith((" ", "\t")):
            in_list = bool(LIST_ITEM.match(kept))
        yield number, kept
    if fence:
        result.gap(start, "unclosed code fence", 2)
    if comment:
        result.gap(comment, "unclosed comment", 2)


def table(rows, done, result):
    """Recognize only independent, labelled rows in simple pipe tables."""
    if not rows:
        return
    header = cells(rows[0][1])
    separator = cells(rows[1][1]) if len(rows) > 1 else []
    valid = (len(header) == len(separator) and len(header) >= 2
             and all(re.fullmatch(r":?-+:?", cell) for cell in separator))
    for offset, (number, line) in enumerate(rows):
        values = cells(line)
        fields = [FIELD.fullmatch(cell) for cell in values]
        first = fields[0] if fields else None
        if not first:
            if any(fields):
                result.error(number, "labelled row must start with Current work or Hold")
            elif possible(line) and not (valid and offset < 2):
                result.gap(number, "check possible work in an unlabelled row")
            continue
        if done and not any(f and f[1] == "Hold" for f in fields) and not TRANSFER.search(line):
            continue
        if not valid or offset < 2 or len(values) != len(header):
            result.error(number, "check the table header, separator and cell count")
        if first[1] not in ("Hold", "Current work"):
            result.error(number, "row must start with Current work or Hold")
        if any(f and EXTRA_FIELD.search(f[3]) for f in fields):
            result.error(number, "use only one field per cell")
        if any(f and not f[3].strip() for f in fields):
            result.error(number, "empty field in a row")
        owners = [f for f in fields if f and f[2]]
        if len(owners) > 1:
            result.error(number, "duplicate task owner")
        if first[1] == "Current work" and not owners:
            result.gap(number, "missing task owner")
        if any(f and (f[1] == "Current work" or first[1] == "Hold") for f in fields[1:]):
            result.error(number, "use a separate row for each independent record")
        if any(f and f[1] == "Next" for f in fields[1:]):
            result.gap(number, "check the step owner separately from the task owner")
        if done:
            result.gap(number, "review a restriction or transfer in a closed section")
        result.entries.append([rows[0][0], number] if valid and offset >= 2 else [number])


@dataclass
class Item:
    number: int
    depth: int
    label: str
    box: str
    value: str
    owner: bool = False
    continuation: list = field(default_factory=list)

    @property
    def checked(self):
        return self.box in ("x", "X")


def record(items, done, result):
    """A checked step is history. A hold below it still has to be shown."""
    if not items:
        return
    parents = {}
    entry = []
    for item in items:
        n, level, kind = item.number, item.depth, item.label
        parents = {d: p for d, p in parents.items() if d < level}
        parent = parents.get(level - 2)
        closed = done or item.checked or any(p.checked for p in parents.values())
        if closed:
            if kind == "Hold" or item.box == " " or TRANSFER.search(item.value):
                result.gap(n, "review surviving work under a checked item or closed heading")
                for p in parents.values():
                    entry.extend([p.number, *p.continuation])
            else:
                if possible(item.value):
                    result.gap(n, "check closed text for a surviving restriction")
                parents[level] = item
                continue
        if EXTRA_FIELD.search(item.value):
            result.error(n, "use a separate bullet for each field")
        if not item.value.strip():
            result.error(n, "empty " + kind)
        if item.box and kind not in ("Current work", "Next"):
            result.error(n, "only Current work and Next take a checkbox")
        if level == 0:
            if kind not in ("Current work", "Hold"):
                result.error(n, "orphan field, expected Current work or Hold")
        elif (not parent or parent.label not in ("Current work", "Next")
              or kind == "Current work" or (kind == "Next" and parent.label != "Current work")):
            result.error(n, "bad nesting, use two spaces per level under a task or step")
        elif kind == "Owner":
            if parent.owner:
                result.error(n, "duplicate owner for one task or step")
            parent.owner = True
        parents[level] = item
        entry.extend([n, *item.continuation])
    entry = set(entry)
    for item in items:
        if (item.number in entry and item.label in ("Current work", "Next")
                and not item.checked and not item.owner and not done):
            result.gap(item.number, "missing owner for this task or step")
    if entry:
        result.entries.append(sorted(entry))


def scan(lines, *, index=False):
    """Scan an active file after its seven-line header has been checked."""
    result = Scan()
    done = False
    rows, items = [], []
    for n, line in visible(lines, result):
        stripped = line.strip()
        if stripped.startswith("|"):
            record(items, done, result)
            items.clear()
            rows.append((n, stripped))
            continue
        table(rows, done, result)
        rows.clear()
        bullet = ITEM.fullmatch(line)
        label = FIELD.fullmatch(bullet[3]) if bullet else None
        if label:
            if not bullet[1]:
                record(items, done, result)
                items.clear()
            if "\t" in bullet[1]:
                result.error(n, "use spaces for nested fields")
            items.append(Item(n, len(bullet[1]), label[1] or label[2], bullet[2], label[3]))
            continue
        if (items and stripped and not bullet and line.startswith(" " * (items[-1].depth + 2))
                and not FIELD.fullmatch(stripped) and not UNCHECKED.match(line)
                and not stripped.startswith((">", "* ", "+ ", "**"))):
            items[-1].continuation.append(n)
            items[-1].value += " " + stripped
            continue
        record(items, done, result)
        items.clear()
        if re.match(r" {0,3}#{1,2}\s", line):
            done = bool(CLOSED.match(line))
        if (done and UNCHECKED.match(line)) or possible(line):
            result.gap(n, "check for work or restrictions outside the record format")
    record(items, done, result)
    table(rows, done, result)
    if index:
        for entry in result.entries:
            result.error(entry[0], "move live records from the index to an active file")
    return result
