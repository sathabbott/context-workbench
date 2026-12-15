"""Filesystem boundaries and installation choices shared by the Workbench scripts."""
import os
from pathlib import Path
import stat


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


def uses_project_instructions(folder):
    """Identify project Workbench wiring from a regular AGENTS.md."""
    agents = Path(folder) / "AGENTS.md"
    entry = _lstat(agents)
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
    """Return the root marker and the next field from a regular AGENTS.md's first line."""
    agents = Path(folder) / "AGENTS.md"
    entry = _lstat(agents)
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
    if uses_project_instructions(directory) or _project_metadata(directory, personal):
        return directory
    for folder in (directory, *directory.parents):
        if folder == folder.parent or folder == personal.parent.parent:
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
            _directory_prefix(Path(directory), require_directory=True)

    def boundary(self, path):
        path = _absolute(path)
        return max((root for root in self.dirs if _within(path, root)), key=len, default=None)

    def checked(self, path):
        """Reject an out-of-scope path before probing it, and links before following them."""
        path = _absolute(path)
        if not self.dirs:
            return path
        root = self.boundary(path)
        if root is None:
            raise ScopeError(f"{path}: outside the permitted directories")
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
            return cls(within)
        invoked = Path(os.path.abspath(argv0))
        personal = Path(os.environ.get("HOME", "/")) / ".agents/context-workbench"
        if invoked.parent.name == "bin":
            checkout = invoked.parent.parent
            if checkout.name == "context-workbench" and checkout.parent.name == ".agents" and checkout != personal:
                return cls([checkout.parent.parent])
        # A direct call from a project root or its named target must not silently
        # switch to a private registry when the caller omitted --within.
        source = invoked.parent.parent
        for folder in dict.fromkeys([os.getcwd(), os.path.abspath(target) if target else os.getcwd()]):
            project = _discover_project(Path(folder), source, personal)
            if project is not None:
                return cls([project])
        return cls()


def walk_tree(top, scope, fail):
    """Yield the same mutable lists as os.walk without sizing link targets."""
    if scope is None:
        yield from os.walk(top, onerror=fail)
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
        if os.path.isabs(basis) or basis == ".":
            raise ScopeError("parent rules must name a readable project-relative file")
        path = Scope([project]).checked(os.path.join(project, _single_line(basis)))
        try:
            if not stat.S_ISREG(os.lstat(path).st_mode):
                raise ScopeError(f"{path}: parent rules must be a regular file")
            with open(path, encoding="utf-8") as stream:
                if not stream.read().strip():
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
    record = scope.checked(os.path.join(project, RECORD if git else "AGENTS.md"))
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
            source = _absolute(os.path.join(project, source_name))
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
    project = _absolute(project)
    scope = scope if scope is not None and scope.dirs else Scope([project])
    from workbench_git import empty_git_mount
    masked = empty_git_mount(project, scope)
    if masked and _lstat(Path(scope.checked(os.path.join(project, RECORD)))) is not None:
        raise ScopeError(f"{project}: Git metadata is unavailable for this repository's placement check")
    _validate_saved_basis(project, source, scope, empty_git_mount=masked)
    return masked


def _validate_saved_basis(project, source, scope, *, empty_git_mount=False):
    selected, basis = _placement(project, scope, empty_git_mount=empty_git_mount)
    if source is not None and _absolute(source) != selected:
        raise ScopeError(f"{project}: use its configured Workbench at {selected}")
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
        destination = _absolute(os.path.join(relative_to, target))
    elif stat.S_ISDIR(entry.st_mode):
        destination = str(anchor)
    else:
        raise ScopeError(f"{anchor}: expected the Workbench directory or its installation link")
    if destination != selected:
        raise ScopeError(f"{anchor}: does not match the selected Workbench at {selected}")
    if _within(selected, project):
        scope.checked(selected)
    return basis


def project_block(source, nl="\n"):
    source = Path(source)
    preface = (source / "project-rules.md").read_text(encoding="utf-8").strip()
    rules = (source / "rules.md").read_text(encoding="utf-8").strip()
    rules = rules.replace("~/.agents/context-workbench/", ".agents/context-workbench/")
    return nl.join([PROJECT_BEGIN,
                    *preface.splitlines(), "", *rules.splitlines(), "<!-- END context-workbench -->"])
