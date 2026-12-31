"""Filesystem boundaries and installation choices shared by the Workbench scripts."""
import datetime
import hashlib
import os
from pathlib import Path
import pwd
import re
import stat
import unicodedata


class ScopeError(ValueError):
    """The requested operation cannot be established within the selected scope."""


DEFAULT_BUDGET = 32768  # 32 KiB for lint, audit and upgrades in either installation
INSTRUCTION_FILES = ("AGENTS.override.md", "AGENTS.md")  # Codex's precedence
_INSTRUCTION_NAMES = {name.casefold() for name in INSTRUCTION_FILES}
PROJECT_STANDARD = ".agents/context-workbench/standard.md"
PROJECT_BEGIN = "<!-- BEGIN context-workbench: project rules; rerun install to update -->"
RECORD = ".agents/context-workbench-local.md"
PERSONAL_SKILLS = ".agents/workbench-personal-skills"
PROJECT_ROOTS_SETTINGS = ".agents/workbench-roots-settings"
PRIVATE_PROJECT_SETTINGS = (PERSONAL_SKILLS, PROJECT_ROOTS_SETTINGS)
BEGIN_BASIS = "<!-- BEGIN context-workbench placement -->"
END_BASIS = "<!-- END context-workbench placement -->"


def _within(path, root):
    return os.path.commonpath((path, root)) == root


def _absolute(value):
    value = os.fspath(value)
    if not value or ".." in Path(value).parts:
        raise ScopeError(f"{value!r}: use a path without '..'")
    return os.path.abspath(value)


def _lstat(path):
    """A missing component can end discovery. A denied lookup is an error."""
    try:
        return path.lstat()
    except (FileNotFoundError, NotADirectoryError):
        return None
    except OSError as error:
        raise ScopeError(f"{path}: {error.strerror}") from error


def _directory_prefix(path, require_directory=False):
    """Return the real directory prefix without crossing an ancestor symlink."""
    directory = Path(path.anchor)
    for part in path.parts[1:]:
        candidate = directory / part
        entry = _lstat(candidate)
        if entry is not None and stat.S_ISDIR(entry.st_mode):
            directory = candidate
            continue
        if require_directory:
            reason = "symlink in the permitted path" if entry and stat.S_ISLNK(entry.st_mode) else "not a directory"
            raise ScopeError(f"{candidate}: {reason}; use the real permitted directory")
        break
    return directory


POINTER = """## Context Workbench

Read and follow [WORKBENCH.md](WORKBENCH.md) in a separate tool call.
Wait for the full result before requesting any task data. Never combine
these reads or run them in parallel. If you cannot read the file, stop
and report it. After compaction, read it again before continuing.
"""
SIBLING = "WORKBENCH.md"


HOME_SCOPE = "Scope: personal home"
HOME_HELP = "See ~/.agents/context-workbench/getting-started.md — Personal home setup stopped"
HOME_POINTER = """## Context Workbench

Identify the task's installation first. For a project installation, honor
loaded restrictions and confirmed in-project parent rules. Do not follow
this home pointer or probe home. Stop if the installation is unclear.

For a personal installation, read [WORKBENCH.md](WORKBENCH.md) separately
before discovery and again after compaction. Stop on a missing or denied
required read. Only home tasks and explicit personal lookups need home's
index contents. Record automatically only when home owns the task.
"""
HOME_CLAUDE = """For a project installation, honor loaded restrictions and use only the
confirmed project rules. Do not follow the home pointer or probe home.
For a personal installation follow the imported instructions below.

@AGENTS.md
"""
HOME_GUIDANCE = """

Discovery decides whether home is active. Before activation it owns no tasks.
The checks below are for home-owned tasks. If discovery finds incomplete
setup, continue normal discovery without using home as a task root.
For a nested task follow its own checks and applicable parent rules. Skip
the home index body, topics and logs. Stop on missing required instructions.
For home-owned work use the normal recording rules. Keep records private.
Never list home. Check only home instructions, context/ and logs/. Leave
notes/ private and check nested context roots separately.
"""
HOME_FILES = (SIBLING, "AGENTS.md", "CLAUDE.md")
HOME_DIRS = ("context", "logs", "notes")
STAGED = "README.md.new"

# The entire generated home prefix after line one, in characters with LF
# endings. Keep the previous entries when publishing a new template. Sharing
# the marker or heading never suffices to authorize a replacement.
HOME_PREFIXES = (
    (6518, "785eb619c95b6e7845c67b9ced9675128648616860e104f486e01a28bafc3040"),  # v0.5.0
    (6764, "b94c41a77b0e2064ed33ef3e7c8e2f6536b8c7ef56e75625101e22da15ec392b"),  # 85e7449
    (6775, "77a6393b82a46092483e01be76ecb503e88277735c87c469bfaf2652f72be364"),  # dev
    (1992, "7b0a0419ec71a2f37696965d91b9e4cec3423426d8fec8a7696ce5dda2e49d3c"),  # short form
    (2079, "761e3a21adbf58a9288789313bb9ea5c87902cea64e346e3b0b5a940ef8c6e73"),  # explicit minimum
)


def home_prefix(text):
    """Return the exact recognized prefix of normalized text, or None."""
    for size, digest in HOME_PREFIXES:
        if len(text) >= size and hashlib.sha256(text[:size].encode()).hexdigest() == digest:
            return text[:size]
    return None


def account_home():
    return pwd.getpwuid(os.getuid()).pw_dir


def is_home(folder):
    """Protect both spellings even under a redirected HOME. Never probe an ancestor here."""
    key = unicodedata.normalize("NFD", "/" + os.path.normpath(folder).lstrip("/")).casefold()
    return any(key == unicodedata.normalize("NFD", os.path.normpath(h)).casefold()
               for h in (account_home(), os.environ.get("HOME")) if h)


def reject_home_notes(path, *, scoped=False):
    """Reject explicit private paths before scope inference can inspect descendants."""
    path = Path(os.path.abspath(path))
    for parent in path.parents:
        if path.relative_to(parent).parts[0].casefold() == "notes" and is_home(parent):
            # A scoped command cannot check home for activation.
            if scoped or home_state(parent) != "absent":
                raise ScopeError("home notes are private, unchecked")
            return


def check_home_identity(folder):
    if str(folder) != account_home() or str(folder) != os.environ.get("HOME") or str(folder) == "/":
        raise ScopeError(f"Personal setup needs the physical account home and matching HOME. {HOME_HELP}")
    if str(folder).splitlines() != [str(folder)] or " · " in str(folder):
        raise ScopeError("the home path cannot be used in a context marker")
    _directory_prefix(Path(folder), require_directory=True)


def instruction_source(source, name):
    """Read a regular instruction source inside the selected checkout."""
    path = Path(Scope([source]).checked(os.path.join(source, name)))
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ScopeError(f"{path}: expected a regular instruction source")
    return path.read_text(encoding="utf-8")


def home_instructions(folder):
    """The home-specific part of the shared root template."""
    source = Path(__file__).resolve().parent.parent
    standard = "~/.agents/context-workbench/standard.md"
    body = instruction_source(source, "templates/root-WORKBENCH.md")
    body = body.replace("{{STANDARD}}", standard).replace("{{ROOT}}", str(folder))
    first, _, rest = body.partition("\n")
    managed = HOME_SCOPE + HOME_GUIDANCE + rest
    if (len(managed), hashlib.sha256(managed.encode()).hexdigest()) != HOME_PREFIXES[-1]:
        raise ScopeError("unrecognized home template; check the trusted installation before continuing")
    body = first + "\n" + managed
    return body, HOME_POINTER, HOME_CLAUDE


def home_templates(folder, date):
    """Generate the same evidence for first publication and interrupted setup."""
    source = Path(__file__).resolve().parent.parent
    standard = "~/.agents/context-workbench/standard.md"
    index = instruction_source(source, "templates/index.md")
    index = index.replace("{{DATE}} · {{ZONE}}", date).replace("{{STANDARD}}", standard)
    return home_instructions(folder), index


def home_state(folder, *, installing=False):
    """Return absent, incomplete, pending or verified. Reject ambiguous evidence."""
    import workbench_changelog as changes

    folder = Path(folder)
    context = folder / "context"

    def fail(reason):
        raise ScopeError(f"{folder}: {reason}. {HOME_HELP}")

    def regular(path):
        entry = _lstat(path)
        if entry is None:
            return False
        if not stat.S_ISREG(entry.st_mode) or entry.st_nlink != 1:
            fail(f"expected one regular file at {path.name}")
        return True

    active = context / "README.md"
    staged = context / STAGED
    paths = [folder / name for name in HOME_FILES]
    entry = _lstat(context)
    real = entry and stat.S_ISDIR(entry.st_mode)
    if entry and not real and not installing:
        fail("expected a real context directory")
    # An unrelated context link must not opt someone into personal setup.
    # Don't follow it, and still check for displaced home instructions.
    index = _lstat(active) if real else None
    candidate = index and stat.S_ISREG(index.st_mode) and index.st_nlink == 1
    if index and not candidate and not installing:
        fail("expected one regular file at README.md")
    if not (real and _lstat(staged)) and not (candidate and has_context_header(active)):
        # An unrelated document or client link alone is a setup collision.
        # Never follow a link to decide whether its target is an instruction.
        for path in paths:
            info = _lstat(path)
            if not info or not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            if (HOME_POINTER in text or HOME_CLAUDE in text or "[WORKBENCH.md](" in text
                    or re.search(r"^(Context root:|Scope: personal home|## Workbench version)", text, re.M)):
                break
        else:
            return "absent"
    if not real:
        fail("expected a real context directory")
    check_home_identity(folder)
    if _lstat(folder / ".git") or _lstat(folder / "AGENTS.override.md"):
        fail("Git or override at home")
    for name in ("logs", "notes"):
        info = _lstat(folder / name)
        if info and not stat.S_ISDIR(info.st_mode):
            fail(f"expected a real {name} directory")
    try:
        body, agents, claude = [p.read_text(encoding="utf-8") if regular(p) else None for p in paths]
        if body is None:
            fail("missing home WORKBENCH.md")
        if not regular(active):
            if not regular(staged):
                fail("missing context index")
            pending = staged.read_text(encoding="utf-8")
            match = re.search(r"^as-of: (\d{4}-\d{2}-\d{2} · UTC[+-]\d{4})$", pending, re.M)
            if not match:
                fail("invalid staged index")
            date = match[1]
            datetime.datetime.strptime(date, "%Y-%m-%d · UTC%z")
            expected, index = home_templates(folder, date)
            prefix = (body, agents, claude)
            length = sum(item is not None for item in prefix)
            logs, notes = folder / "logs", folder / "notes"
            marker, _, managed = body.partition("\n")
            if (pending != index or marker != expected[0].partition("\n")[0]
                    or home_prefix(managed) != managed
                    or prefix[1:] != expected[1:length] + (None,) * (3 - length)
                    or set(os.listdir(context)) != {STAGED}
                    or (_lstat(notes) and not _lstat(logs))
                    or (_lstat(logs) and (length < 3 or os.listdir(logs)))):
                fail("damaged or ambiguous home setup")
            return "incomplete"
        if _lstat(staged) or not has_context_header(active):
            fail("conflicting or malformed context index")
        if (not agents or not claude or not claude.startswith(HOME_CLAUDE)
                or re.search(r"(?<!\S)@", agents + "\n" + claude[len(HOME_CLAUDE):])):
            fail("missing or changed home instructions")
        validate_pair(folder, agents, body)
        first = body.partition("\n")[0]
        field = changes.checkpoint(first, str(folder))
        if field and field.startswith("verified ") and changes.version_checkpoint(field)[0] != 0:
            fail("unknown release major")
        expected = f"Context root: {folder} · standard: ~/.agents/context-workbench/standard.md"
        if first != expected + (f" · {field}" if field else "") or (field and not field.startswith("verified ")):
            fail("invalid home marker")
        return "verified" if field else "pending"
    except (OSError, ValueError) as error:
        if HOME_HELP in str(error):
            raise
        fail(str(error))


def validate_pair(folder, text, body):
    """Use the same text checks for a planned pair and one read from disk."""
    agents, sibling = Path(folder) / "AGENTS.md", Path(folder) / SIBLING
    text = text.replace("\r\n", "\n")
    body = body.replace("\r\n", "\n")
    pointer = HOME_POINTER if is_home(folder) else POINTER
    if pointer == HOME_POINTER:
        if (body.splitlines()[1:2] != [HOME_SCOPE]
                or len(re.findall(r"^\s*Scope:", body, re.M | re.I)) != 1):
            raise ScopeError(f"{sibling}: missing or conflicting home scope")
        if not text.startswith(HOME_POINTER):
            raise ScopeError(f"{agents}: identify the installation before other instructions")
        # Preserve the generated safeguards. Allow the release field and appended rules.
        if home_prefix(body.partition("\n")[2]) is None:
            raise ScopeError(f"{sibling}: incomplete or changed home instructions; "
                             "use matching trusted tools, back up the file and review the managed text manually")
    elif HOME_SCOPE in body.splitlines() or HOME_POINTER in text:
        raise ScopeError(f"{sibling}: home instructions outside the personal home")
    if text.count(pointer) != 1 or text.count("[WORKBENCH.md](") != 1:
        raise ScopeError(f"{agents}: missing, changed or repeated Workbench pointer")
    before = text.partition(pointer)[0]
    import workbench_changelog as changes
    fence = None
    for line in before.splitlines():
        if fence:
            if changes.closes_fence(line, fence):
                fence = None
        else:
            fence = changes.opens_fence(line)
    if fence or (before and not before.endswith("\n")) or before.rfind("<!-- BEGIN ") > before.rfind("<!-- END "):
        raise ScopeError(f"{agents}: hidden or embedded Workbench pointer")
    if any(line.startswith(("Context root:", PROJECT_BEGIN, BEGIN_BASIS, "## Workbench version"))
           for line in text.splitlines()):
        raise ScopeError(f"{agents}: conflicting inline and separate Workbench instructions")
    first = body.partition("\n")[0]
    root = first.startswith("Context root: ") and " · standard: " in first
    lines = body.splitlines()
    if (sum(line.startswith("Context root: ") for line in lines) != int(root)
            or lines.count("## Workbench version") != int(root)):
        raise ScopeError(f"{sibling}: check root marker and version guidance")
    if not root and not body.startswith(PROJECT_BEGIN):
        raise ScopeError(f"{sibling}: unrecognized instructions")
    project = not root or first.split(" · ")[1:2] == [f"standard: {PROJECT_STANDARD}"]
    end = "<!-- END context-workbench -->"
    if (lines.count(PROJECT_BEGIN) != int(project) or lines.count(end) != int(project)
            or (project and lines.index(end) <= lines.index(PROJECT_BEGIN))):
        raise ScopeError(f"{sibling}: conflicting project installation block")
    if root and first.split(" · ")[1] not in (
            f"standard: {PROJECT_STANDARD}", "standard: ~/.agents/context-workbench/standard.md"):
        raise ScopeError(f"{sibling}: unknown Workbench installation")
    return root, project


def _discovery_file(path):
    """Protect record trees even before discovery has selected a root."""
    info = _lstat(path)
    if info and stat.S_ISREG(info.st_mode) and info.st_nlink != 1:
        for parent in path.parents:
            if is_home(parent) and path.relative_to(parent).parts[0].casefold() in HOME_DIRS:
                raise ScopeError("expected a regular home file with only one link")
    return info


def inline_workbench(text):
    """Without a validated pair, any Workbench instructions rule out fresh setup."""
    return ("[WORKBENCH.md](" in text or " · standard: " in text.partition("\n")[0] or any(
        line.lstrip().startswith(("Context root:", "## Workbench version", "## Context Workbench",
                                  "<!-- BEGIN context-workbench", "<!-- END context-workbench"))
        for line in text.splitlines()))


def _plain_placement_allowed(folder, body, writing):
    """May this project keep its placement block in WORKBENCH.md?"""
    if _lstat(folder / ".git") is None:
        return True
    # A sandbox can cover a confirmed plain folder with an empty .git.
    # Only reads of the exact workspace marker can use that exception.
    if writing or not body.startswith(f"Context root: {folder} · standard: "):
        return False
    return _masked_plain(folder, Scope([folder]))


def instruction_path(folder, *, writing=False):
    """Select the marker file. A damaged pair never falls back to inline rules."""
    folder = Path(folder)
    if is_home(folder):
        state = home_state(folder)
        if state in ("pending", "verified"):
            return folder / SIBLING
        if writing:
            raise ScopeError(f"Use context-init --home for a fresh home. {HOME_HELP}")
        return folder / "AGENTS.md"
    agents = folder / "AGENTS.md"
    sibling = folder / SIBLING
    entry = _discovery_file(agents)
    try:
        regular = entry and stat.S_ISREG(entry.st_mode)
        text = agents.read_text(encoding="utf-8", errors="replace") if regular else ""
        slot = _discovery_file(sibling)
        if "[WORKBENCH.md](" not in text:
            if slot is None:
                return agents
            if writing:
                raise ScopeError(f"{sibling}: existing file without a pointer, review before writing")
            if not stat.S_ISREG(slot.st_mode):
                return agents
            # Unrelated notes and shared templates are not project instructions.
            markers = (b"Context root:", PROJECT_BEGIN.encode(), BEGIN_BASIS.encode())
            with sibling.open("rb") as stream:
                if any(line.startswith(markers) for line in stream):
                    raise ScopeError(f"{agents}: missing or irregular Workbench pointer")
            return agents
        if slot is None or not stat.S_ISREG(slot.st_mode):
            raise ScopeError(f"{sibling}: missing or not a regular file")
        if _lstat(folder / "AGENTS.override.md") is not None:
            raise ScopeError(f"{agents}: AGENTS.override.md is present beside the Workbench pointer.")
        body = sibling.read_text(encoding="utf-8")
        root, project = validate_pair(folder, text, body)
        if plain_basis_range(body) and (not project or not _plain_placement_allowed(folder, body, writing)):
            raise ScopeError(f"{sibling}: unexpected private plain-workspace placement record")
        context = folder / "context"
        st = _lstat(context)
        if st is not None and not stat.S_ISDIR(st.st_mode):
            raise ScopeError(f"{context}: expected a real folder")
        index = _lstat(context / "README.md")
        if root != (index is not None) or (root and not stat.S_ISREG(index.st_mode)):
            raise ScopeError(f"{sibling}: root marker and context index must agree")
        return sibling
    except OSError as error:
        raise ScopeError(f"{error.filename or folder}: {error.strerror}") from error
    except UnicodeError as error:
        raise ScopeError(f"{folder}: expected UTF-8 instructions") from error


def uses_project_instructions(folder):
    """Identify project Workbench wiring from the selected instructions."""
    agents = instruction_path(folder)
    entry = _discovery_file(agents)
    if entry is None or not stat.S_ISREG(entry.st_mode):
        return False
    try:
        with agents.open(encoding="utf-8", errors="replace") as stream:
            first = stream.readline().rstrip("\r\n")
            field = first.split(" · ")[1:2]
            return (first.startswith("Context root: ") and field == [f"standard: {PROJECT_STANDARD}"]
                    or first in (PROJECT_BEGIN, BEGIN_BASIS)
                    or any(line.rstrip("\r\n") in (PROJECT_BEGIN, BEGIN_BASIS) for line in stream))
    except OSError as error:
        raise ScopeError(f"{agents}: {error.strerror}") from error


def context_marker_fields(folder):
    """Return the root marker and the next field from the selected first line."""
    agents = instruction_path(folder)
    if is_home(folder) and agents.name != SIBLING:
        return "", ""
    entry = _discovery_file(agents)
    if entry is None or not stat.S_ISREG(entry.st_mode):
        return "", ""
    try:
        with agents.open(encoding="utf-8", errors="replace", newline="\n") as stream:
            first = stream.readline().rstrip("\r\n")
            if not first.startswith("Context root: "):
                return "", ""
            marker, _, rest = first.partition(" · ")
            return marker, rest.partition(" · ")[0]
    except OSError as error:
        raise ScopeError(f"{agents}: {error.strerror}") from error


def context_marker(folder):
    """Read just the root marker, without following a link."""
    return context_marker_fields(folder)[0]


def has_context_header(index):
    """Recognize a Workbench index from its opening delimiter and status key."""
    try:
        entry = _discovery_file(Path(index))
        if not entry or not stat.S_ISREG(entry.st_mode):
            return False
        with open(index, "rb") as stream:
            if stream.readline().rstrip(b"\r\n") != b"---":
                return False
            for _ in range(19):
                line = stream.readline()
                if not line or line.rstrip(b"\r\n") == b"---":
                    return False
                if line.startswith(b"status:"):
                    return True
    except OSError as error:
        raise ScopeError(f"{index}: {error.strerror}") from error
    return False


def _project_metadata(folder, personal):
    """Use local entries as a scope hint, without trusting their contents."""
    agents = folder / ".agents"
    entry = _lstat(agents)
    if entry is None or not stat.S_ISDIR(entry.st_mode):
        return False
    anchor = agents / "context-workbench"
    return _lstat(folder / RECORD) is not None or (anchor != personal and _lstat(anchor) is not None)


def _discover_project(start, source, personal):
    """Find the scoped instructions from an invocation directory or Git subdirectory."""
    directory = _directory_prefix(start)
    if is_home(directory):
        return None
    if uses_project_instructions(directory) or _project_metadata(directory, personal):
        return directory
    for folder in (directory, *directory.parents):
        if folder == folder.parent or is_home(folder):
            break
        if _lstat(folder / ".git") is not None:
            if folder != directory and (uses_project_instructions(folder) or _project_metadata(folder, personal)):
                return folder
            if folder != source:
                break
        # A plain project's local installation is discoverable without
        # reading the rules of unrelated ancestor directories.
        if folder != directory and _project_metadata(folder, personal):
            return folder
    return None


class Scope:
    """Explicit working folders. The process's own sandbox may narrow them further."""

    def __init__(self, dirs=()):
        dirs = tuple(dirs)
        if any(not os.path.isabs(d) for d in dirs):
            raise ScopeError("--within needs the absolute path of a permitted directory")
        self.dirs = tuple(dict.fromkeys(_absolute(d) for d in dirs))
        for directory in self.dirs:
            reject_home_notes(directory, scoped=True)
            _directory_prefix(Path(directory), require_directory=True)

    def boundary(self, path):
        path = _absolute(path)
        return max((root for root in self.dirs if _within(path, root)), key=len, default=None)

    def stops_search(self, folder):
        """An extra permission inside another doesn't hide the project above it.
        Keep a separate installation's boundary even before context-init.
        """
        if folder not in self.dirs:
            return False
        if folder == os.sep or self.boundary(os.path.dirname(folder)) is None or is_home(folder):
            return True
        self.checked(os.path.join(folder, ".agents"))
        personal = Path(os.environ.get("HOME", "/")) / ".agents/context-workbench"
        return uses_project_instructions(folder) or _project_metadata(Path(folder), personal)

    def placement_boundary(self, path):
        """Use the same stopping folder as discovery when no root was found."""
        folder = self.boundary(path)
        while folder is not None and not self.stops_search(folder):
            folder = self.boundary(os.path.dirname(folder))
        if folder is None:
            raise ScopeError(f"{path}: outside the permitted directories")
        return folder

    def checked(self, path):
        """Reject an out-of-scope path before probing it, and links before following them."""
        path = _absolute(path)
        if not self.dirs:
            return path
        root = self.boundary(path)
        if root is None:
            raise ScopeError(f"{path}: outside the permitted directories")
        reject_home_notes(path, scoped=True)
        current = Path(root)
        for part in (None, *Path(path).relative_to(root).parts):
            if part is not None:
                current /= part
            try:
                mode = current.lstat().st_mode
            except FileNotFoundError:
                break
            except OSError as error:
                raise ScopeError(f"{current}: {error.strerror}") from error
            if stat.S_ISLNK(mode):
                raise ScopeError(f"{current}: symlink in a scoped path; use the real permitted path")
        return path

    @classmethod
    def for_script(cls, within, argv0, target=None):
        if within:
            if target:
                reject_home_notes(target, scoped=True)
            return cls(within)
        invoked = Path(os.path.abspath(argv0))
        personal = Path(os.environ.get("HOME", "/")) / ".agents/context-workbench"
        if invoked.parent.name == "bin":
            checkout = invoked.parent.parent
            if checkout.name == "context-workbench" and checkout.parent.name == ".agents" and checkout != personal:
                if target:
                    reject_home_notes(target, scoped=True)
                return cls([checkout.parent.parent])
        # A direct call from a project folder or its named target must not silently
        # switch to a private registry when the caller omitted --within.
        source = invoked.parent.parent
        for folder in dict.fromkeys([os.getcwd(), os.path.abspath(target) if target else os.getcwd()]):
            reject_home_notes(folder)
            project = _discover_project(Path(folder), source, personal)
            if project is not None:
                return cls([project])
        return cls()


def walk_tree(top, scope, fail):
    """Yield the same mutable lists as os.walk without sizing link targets."""
    if is_home(top):
        raise ScopeError("Refusing to walk the home directory")
    if scope is None:
        for folder, dirs, files in os.walk(top, onerror=fail):
            if any(is_home(os.path.join(folder, child)) for child in dirs):
                raise ScopeError("home inside a broader scan, unchecked")
            yield folder, dirs, files
        return
    scope.checked(top)
    try:
        with os.scandir(top) as entries:
            dirs, files = [], []
            for entry in entries:
                names = dirs if entry.is_dir(follow_symlinks=False) else files
                names.append(entry.name)
    except OSError as e:
        fail(e)
    yield top, dirs, files
    for name in dirs:
        yield from walk_tree(os.path.join(top, name), scope, fail)


def select_instruction(d, scope, changing=()):
    """(path, size) of the instruction file Codex selects in d, or None. Sized
    through a symlink, as Codex reads it."""
    for name in INSTRUCTION_FILES:
        path = os.path.join(d, name)
        try:
            if scope is not None:
                scope.checked(path)
            st = os.stat(path)
        except (FileNotFoundError, NotADirectoryError):
            # Installation can make a dangling link readable, including through a case alias.
            if changing and os.path.islink(path):
                raise ScopeError(f"{path}: unresolved link while changing instructions; cannot predict its size")
            continue
        except OSError as e:
            raise ScopeError(f"{path}: {e.strerror}") from e
        if stat.S_ISREG(st.st_mode):
            if any(os.path.exists(other) and os.path.samestat(st, os.stat(other)) for other in changing):
                raise ScopeError(f"{path}: shares a changing instruction file; cannot predict a fixed size")
            if st.st_size:
                return path, st.st_size
    return None


def instruction_chain(d, top, scope, changing=()):
    """The instruction files Codex loads together in working directory d, with
    their sizes."""
    if top is None:
        selected = select_instruction(d, scope)
        return [selected] if selected else []
    dirs = [d]
    while dirs[-1] != top and _within(dirs[-1], top):
        dirs.append(os.path.dirname(dirs[-1]))
    return [s for s in (select_instruction(x, scope, changing if x != top else ()) for x in reversed(dirs)) if s]


def has_instructions(names):
    # Only a candidate filter. The canonical lookup decides on this filesystem.
    return any(name.casefold() in _INSTRUCTION_NAMES for name in names)


def instruction_descendants(folder, root, scope, in_installation):
    """Yield directories in this repository whose chains include folder."""
    def fail(error):
        raise ScopeError(f"{error.filename or folder}: {error.strerror}") from error

    for path, dirs, files in walk_tree(folder, scope, fail):
        if path != folder and ".git" in dirs + files:
            dirs[:] = []
            continue
        if path == root:
            dirs[:] = [d for d in dirs if d != "notes" and not (scope and d == ".workbench-tmp")]
        dirs[:] = sorted(d for d in dirs if d != ".git" and not in_installation(os.path.join(path, d)))
        if path != folder and has_instructions(files):
            yield path


def plain_basis_range(text):
    """Return the offsets of the managed placement block, excluding surrounding newlines."""
    starts, ends = [], []
    offset = 0
    for line in text.splitlines(keepends=True):
        value = line.rstrip("\r\n")
        if value == BEGIN_BASIS:
            starts.append(offset)
        if value == END_BASIS:
            ends.append(offset + len(value))
        offset += len(line)
    if not starts and not ends:
        return None
    if len(starts) != 1 or len(ends) != 1 or ends[0] < starts[0]:
        raise ScopeError("malformed or repeated Workbench placement block")
    return starts[0], ends[0]


def _single_line(value):
    if not value or value.splitlines() != [value] or "\x00" in value:
        raise ScopeError("a Workbench placement value must fit on one line")
    return value


def _validate_parent(project, basis):
    if basis != "standalone":
        if os.path.isabs(basis) or basis == "." or ".." in Path(basis).parts:
            raise ScopeError("parent rules must name a readable project-relative file without '..'")
        path = Scope([project]).checked(os.path.join(project, _single_line(basis)))
        try:
            if not stat.S_ISREG(os.lstat(path).st_mode):
                raise ScopeError(f"{path}: parent rules must be a regular file")
            with open(path, encoding="utf-8") as stream:
                parent_rules = stream.read()
                if "[WORKBENCH.md](" in parent_rules:
                    raise ScopeError(f"{path}: supply current self-contained parent rules, not a copied pointer")
                if not parent_rules.strip():
                    raise ScopeError(f"{path}: empty parent rules")
        except (OSError, UnicodeDecodeError) as error:
            raise ScopeError(f"{path}: cannot read parent rules: {getattr(error, 'strerror', None) or error}") from error
    return basis


def basis_text(project, basis, source):
    """The placement block stored privately for this copy. Internal sources move with it."""
    project = _single_line(_absolute(project))
    source = _single_line(_absolute(source))
    if _within(source, project):
        source = os.path.relpath(source, project)
    return "\n".join([BEGIN_BASIS, f"Project: {project}", f"Workbench: {source}",
                      f"Parent rules: {_single_line(basis)}", END_BASIS])


def read_git_basis(text):
    """Decode the generated record, rejecting extra content before a write or removal."""
    lines = text.splitlines()
    labels = ("Project: ", "Workbench: ", "Parent rules: ")
    if (len(lines) != 5 or lines[0] != BEGIN_BASIS or lines[-1] != END_BASIS or
            any(not line.startswith(label) for line, label in zip(lines[1:4], labels))):
        raise ScopeError("invalid Workbench placement record; preserve it and check its contents")
    return tuple(_single_line(line[len(label):]) for line, label in zip(lines[1:4], labels))


def _placement(project, scope=None, *, empty_git_mount=False):
    project = _absolute(project)
    scope = scope if scope is not None and scope.dirs else Scope([project])
    from workbench_git import GitMetadata
    metadata = None if empty_git_mount else GitMetadata(project, scope)
    git = metadata is not None and metadata.gitdir is not None
    record = scope.checked(os.path.join(project, RECORD) if git else instruction_path(project))
    try:
        if not stat.S_ISREG(os.lstat(record).st_mode):
            raise ScopeError(f"{record}: expected a regular file")
        if git:
            if metadata.run("ls-files", "-z", "--", RECORD, ".agents/context-workbench"):
                raise ScopeError(f"{project}: project installation or placement record is tracked; run local setup")
            if not metadata.run("check-ignore", "--", RECORD, success=(0, 1)).strip():
                raise ScopeError(f"{record}: private placement record must be ignored")
        with open(record, encoding="utf-8") as stream:
            contents = stream.read()
    except FileNotFoundError:
        contents = ""
    except (OSError, UnicodeDecodeError) as error:
        raise ScopeError(f"{record}: {getattr(error, 'strerror', None) or error}") from error
    span = plain_basis_range(contents)
    if span:
        start, end = span
        recorded, source_name, basis = read_git_basis(contents if git else contents[start:end])
        if recorded == project:
            try:
                source = _absolute(os.path.join(project, source_name))
            except ScopeError:
                raise ScopeError(f"{project}: invalid Workbench source in placement record") from None
            if git and source != project and _within(source, project):
                if metadata.run("ls-files", "-z", "--", os.path.relpath(source, project)):
                    raise ScopeError(f"{project}: project Workbench source is tracked; run local setup")
            return source, _validate_parent(project, basis)
    raise ScopeError(f"{project}: project location or parent rules unconfirmed; rerun project setup with --standalone or --parent-rules FILE")


def project_source(project, scope=None):
    """Return the source selected when this copy's placement was confirmed."""
    return _placement(project, scope)[0]


def validate_basis(project, standalone=False, parent_rules=None, source=None, scope=None):
    project = _absolute(project)
    if standalone and parent_rules is not None:
        raise ScopeError("choose --standalone or --parent-rules FILE")
    if standalone or parent_rules is not None:
        return _validate_parent(project, "standalone" if standalone else parent_rules)
    return _validate_saved_basis(project, source, scope)


def validate_read_basis(project, source, scope):
    """Verify placement for a read-only check. Return True for a masked plain folder."""
    return read_placement(project, source, scope)[0]


def read_placement(project, source, scope):
    """Return the masking decision and confirmed parent rules together."""
    project = _absolute(project)
    scope = scope if scope is not None and scope.dirs else Scope([project])
    masked = _masked_plain(project, scope)
    return masked, _validate_saved_basis(project, source, scope, empty_git_mount=masked)


def _masked_plain(project, scope):
    """Recognize a sandbox mask without overlooking a repository's private record."""
    from workbench_git import empty_git_mount
    masked = empty_git_mount(project, scope)
    if masked and _lstat(Path(scope.checked(os.path.join(project, RECORD)))) is not None:
        raise ScopeError(f"{project}: Git metadata is unavailable for this repository's placement check")
    return masked


def _validate_saved_basis(project, source, scope, *, empty_git_mount=False):
    selected, basis = _placement(project, scope, empty_git_mount=empty_git_mount)
    if source is not None and _absolute(source) != selected:
        raise ScopeError(f"{project}: use its configured Workbench checkout")
    scope = Scope([project])
    anchor = Path(scope.checked(os.path.join(project, ".agents"))) / "context-workbench"
    try:
        entry = anchor.lstat()
    except FileNotFoundError:
        raise ScopeError(f"{anchor}: project installation missing; run the selected installer") from None
    if stat.S_ISLNK(entry.st_mode):
        target, relative_to = os.readlink(anchor), anchor.parent
        while target == ".." or target.startswith("../"):
            relative_to = relative_to.parent
            target = target[3:]
        try:
            destination = _absolute(os.path.join(relative_to, target))
        except ScopeError:
            raise ScopeError(f"{anchor}: invalid Workbench installation link") from None
    elif stat.S_ISDIR(entry.st_mode):
        destination = str(anchor)
    else:
        raise ScopeError(f"{anchor}: expected the Workbench directory or its installation link")
    if destination != selected:
        raise ScopeError(f"{anchor}: does not match the selected Workbench checkout")
    if _within(selected, project):
        scope.checked(selected)
    return basis


def root_template(project):
    return "project-WORKBENCH.md" if project else "root-WORKBENCH.md"


def rule_minimum(body, project, *, generated=False):
    import workbench_changelog as changes
    minimum = changes.minimum(body, PROJECT_BEGIN if project else "## Workbench version")
    if generated and not minimum:
        raise changes.InvalidCheckpoint("missing 'Requires Workbench' minimum in the installation template")
    return minimum


PROJECT_BLOCKS = {
    "5bfd50ae4632a405b7b2ba2a932a66a5ea24275d6fa07399c9e1d67f0c3f52c9",  # v0.5.0
    "4c5d19e94bb14112ffcfc6d81bb7e930c46736f81a2ca39e2f691ef0c37a9470",  # PR 53
}


def old_project_startup(policy):
    """Exact v0.5 startup between the root marker and the project block."""
    raw = policy.replace("\r\n", "\n")
    return hashlib.sha256(raw.encode()).hexdigest() == "fb09e31142798c656406448e3d1817dd521e24e389b24dfdb38f0fd8ff3f270c"


def known_project_block(section, current=None):
    """Exact generated rules only, without the final line ending or private placement."""
    text = section.replace("\r\n", "\n").removesuffix("\n")
    return text == current or hashlib.sha256(text.encode()).hexdigest() in PROJECT_BLOCKS


def has_old_startup(body, project, minimum):
    """Audit only. Adding a valid minimum alone cannot refresh old instructions."""
    body = body.replace("\r\n", "\n")
    # The caller checked the declaration and its exact slot. Ignore it and
    # adjacent blank lines only to compare the remaining text to known copies.
    slot = PROJECT_BEGIN if project else "## Workbench version"
    before, _, rest = body.partition(slot + "\n")
    if project and old_project_startup(before):
        return True
    declaration = f"Requires Workbench: v{minimum[0]}.{minimum[1]}"
    rules = rest.partition(declaration + "\n")[2].lstrip("\n")
    if project:
        block, end, _ = rules.partition("<!-- END context-workbench -->")
        return known_project_block(slot + "\n" + block + end)
    return home_prefix(HOME_SCOPE + HOME_GUIDANCE + before + slot + "\n\n" + rules) is not None


def project_block(source, nl="\n"):
    preface = instruction_source(source, "project-rules.md").strip()
    rules = instruction_source(source, "templates/WORKBENCH.md").strip()
    # Project installs keep their scoped checks and never inherit changes
    # to personal startup. Everything outside this section is still shared.
    start = "\n- **Personal home, if enabled.**"
    end = "\n<!-- End personal startup -->"
    if rules.count(start) != 1 or rules.count(end) != 1 or rules.index(end) < rules.index(start):
        raise ScopeError("check the personal startup section in templates/WORKBENCH.md")
    # The project preface already covers placement, scoped discovery and
    # the version check. Keep only the common skill and recording rules.
    skills = "## Choosing a Workbench skill"
    if rules.count(skills) != 1:
        raise ScopeError("check the shared skills section in templates/WORKBENCH.md")
    rules = rules[rules.index(skills):rules.index(start)] + rules.partition(end)[2]
    rules = rules.replace("~/.agents/context-workbench/", ".agents/context-workbench/")
    return nl.join([PROJECT_BEGIN,
                    *preface.splitlines(), "", *rules.splitlines(), "<!-- END context-workbench -->"])
