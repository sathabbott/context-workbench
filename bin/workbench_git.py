"""Read the Git paths needed for scoped Workbench discovery."""

import os
import stat
import subprocess

from workbench_scope import ScopeError


def metadata_stat(path, scope):
    """Look up a permitted metadata path without following symlinks."""
    try:
        return os.lstat(scope.checked(path))
    except (FileNotFoundError, NotADirectoryError):
        return None
    except OSError as e:
        raise ScopeError(f"{path}: cannot inspect Git metadata: {e.strerror}") from e


def check_alternates(path, scope):
    """An empty regular file names no alternate object store."""
    info = metadata_stat(path, scope)
    if info is None:
        return
    refused = f"{path}: alternate object stores are unavailable in scoped Git checks"
    if not stat.S_ISREG(info.st_mode) or info.st_size:
        raise ScopeError(refused)
    # Inspect the same file without following a replacement link or waiting on a FIFO.
    try:
        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
        with os.fdopen(os.open(path, flags), "rb", buffering=0) as marker:
            opened = os.fstat(marker.fileno())
            if (not stat.S_ISREG(opened.st_mode) or not os.path.samestat(info, opened)
                    or opened.st_size or marker.read(1) != b""):
                raise ScopeError(refused)
            current = metadata_stat(path, scope)
            if (current is None or not os.path.samestat(opened, current)
                    or current.st_size or current.st_ctime_ns != info.st_ctime_ns):
                raise ScopeError(f"{path}: Git alternates changed during the check")
    except OSError as error:
        raise ScopeError(f"{path}: cannot verify empty Git alternates: {error.strerror}") from error


def read_pointer(path, scope, prefix=""):
    """Return the directory or file named by a Git metadata pointer."""
    info = metadata_stat(path, scope)
    if info is None or not stat.S_ISREG(info.st_mode):
        raise ScopeError(f"{path}: Git metadata pointer is missing or not a regular file")
    try:
        with open(path, encoding="utf-8", errors="surrogateescape") as file:
            value = file.read().rstrip("\r\n")
    except OSError as e:
        raise ScopeError(f"{path}: cannot read Git metadata: {e.strerror}") from e
    target = value[len(prefix):]
    if not value.startswith(prefix) or not target or any(c in target for c in "\r\n\0"):
        raise ScopeError(f"{path}: invalid Git metadata pointer")
    # Git can write relative pointers to ancestors. Validate each path on
    # the way up so normalizing a pointer cannot hide a symlink component.
    base = os.path.dirname(path)
    if not os.path.isabs(target):
        while target == ".." or target.startswith("../"):
            base = os.path.dirname(base)
            target = target[3:]
    return scope.checked(os.path.join(base, target))


def git_paths(project, scope):
    """Return the current and common Git directories, or (None, None)."""
    entry = os.path.join(project, ".git")
    info = metadata_stat(entry, scope)
    if info is None:
        return None, None
    if stat.S_ISDIR(info.st_mode):
        gitdir = entry
    else:
        gitdir = read_pointer(entry, scope, "gitdir: ")
    common_pointer = os.path.join(gitdir, "commondir")
    common = (read_pointer(common_pointer, scope)
              if metadata_stat(common_pointer, scope) is not None else gitdir)
    for directory in (gitdir, common):
        info = metadata_stat(directory, scope)
        if info is None or not stat.S_ISDIR(info.st_mode):
            raise ScopeError(f"{directory}: Git metadata directory is unavailable")
    return gitdir, common


def empty_git_mount(project, scope):
    """Some Linux sandboxes mount a read-only empty directory at a plain project's .git."""
    entry = os.path.join(project, ".git")
    info = metadata_stat(entry, scope)
    if info is None or not stat.S_ISDIR(info.st_mode):
        return False
    try:
        fd = os.open(entry, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            return bool(os.fstatvfs(fd).f_flag & os.ST_RDONLY) and not os.listdir(fd)
        finally:
            os.close(fd)
    except OSError as error:
        raise ScopeError(f"{entry}: cannot inspect Git metadata: {error.strerror}") from error


def git_directory(project, scope):
    """Return the common Git directory for a project top, or None."""
    return git_paths(project, scope)[1]


def repository_top(start, scope):
    """Find the nearest Git top within the declared boundary."""
    boundary = scope.boundary(start)
    if boundary is None:
        raise ScopeError(f"{start}: outside the permitted directories")
    directory = start
    while True:
        if metadata_stat(os.path.join(directory, ".git"), scope) is not None:
            return directory
        if directory == boundary:
            return None
        directory = os.path.dirname(directory)


def main_worktree(project, scope):
    """Return the main checkout if project is linked, otherwise project."""
    gitdir, common = git_paths(project, scope)
    if gitdir is None:
        raise ScopeError(f"{project}: no Git metadata for this checkout")
    if gitdir == common:
        return project
    if os.path.basename(common) != ".git":
        raise ScopeError(f"{common}: main worktree cannot be established within scope")
    main = os.path.dirname(common)
    if scope.boundary(main) is None:
        raise ScopeError(f"{main}: main worktree is outside the permitted directories")
    return scope.checked(main)


def worktree_entries(project, scope):
    """Return checkout paths without asking Git to load repository config."""
    common = git_directory(project, scope)
    main = main_worktree(project, scope)
    entries = [["worktree " + main]]
    folder = os.path.join(common, "worktrees")
    info = metadata_stat(folder, scope)
    if info is None:
        return entries
    if not stat.S_ISDIR(info.st_mode):
        raise ScopeError(f"{folder}: Git worktree metadata is not a directory")
    try:
        names = sorted(os.listdir(folder))
    except OSError as e:
        raise ScopeError(f"{folder}: cannot list Git worktree metadata: {e.strerror}") from e
    for name in names:
        pointer = os.path.join(folder, name, "gitdir")
        target = read_pointer(pointer, scope)
        if os.path.basename(target) != ".git":
            raise ScopeError(f"{pointer}: expected a pointer to a worktree's .git file")
        entries.append(["worktree " + os.path.dirname(target)])
    return entries


class GitMetadata:
    """Read-only Git index and ignore queries within the declared scope."""

    def __init__(self, project, scope):
        self.project = project
        self.gitdir, self.common = git_paths(project, scope)
        if self.gitdir is None:
            return
        if empty_git_mount(project, scope):
            raise ScopeError(f"{project}: .git is empty and read-only; Git tracking and ignore checks "
                             "are unavailable here. Run the project installation check in your terminal.")
        for folder, basename in ((self.gitdir, "index"), (self.gitdir, "HEAD"),
                                 (self.common, "info/exclude"), (self.common, "refs"),
                                 (self.common, "objects"), (self.common, "packed-refs")):
            scope.checked(os.path.join(folder, basename))
        alternates = os.path.join(self.common, "objects", "info", "alternates")
        check_alternates(alternates, scope)
        for folder in dict.fromkeys([self.gitdir, self.common]):
            for name in os.listdir(folder):
                if name.startswith("sharedindex."):
                    scope.checked(os.path.join(folder, name))
        for path in (os.path.join(self.common, "config"), os.path.join(self.gitdir, "config.worktree")):
            if metadata_stat(path, scope) is None:
                continue
            names = self.run("config", "--file", path, "--no-includes", "--name-only", "--list").lower().splitlines()
            if any(name.startswith(("include.", "includeif.")) for name in names):
                raise ScopeError(f"{path}: Git config includes are unavailable in scoped index and ignore checks")
            if any(name in ("core.sparsecheckout", "index.sparse") for name in names):
                for name in ("core.sparseCheckout", "index.sparse"):
                    value = self.run("config", "--file", path, "--no-includes", "--type=bool", "--get",
                                     name, success=(0, 1)).strip()
                    if value == "true":
                        raise ScopeError(f"{path}: sparse checkout is unavailable in scoped index and ignore checks")

    def run(self, *args, input_text=None, success=(0,)):
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS="0",
                   GIT_NO_LAZY_FETCH="1")
        if args[0] == "config":
            # Parse only the explicit --file. Repository discovery could load
            # an include before we have a chance to reject it.
            env["GIT_DIR"] = os.devnull
        else:
            env.update(GIT_DIR=self.gitdir, GIT_COMMON_DIR=self.common, GIT_WORK_TREE=self.project)
        literal = ["--literal-pathspecs"] if args[0] == "ls-files" else []
        command = ["git", "-C", self.project, "-c", f"core.excludesFile={os.devnull}",
                   "-c", "core.fsmonitor=false", *literal, *args]
        try:
            data = os.fsencode(input_text) if input_text is not None else None
            result = subprocess.run(command, input=data, capture_output=True, env=env, timeout=30)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise ScopeError(f"git {' '.join(args)}: {e}") from e
        if result.returncode not in success:
            raise ScopeError(f"git {' '.join(args)} failed in {self.project}: "
                             f"{os.fsdecode(result.stderr).strip()}")
        return os.fsdecode(result.stdout)
