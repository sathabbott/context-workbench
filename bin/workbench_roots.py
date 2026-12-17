"""Select an optional private roots list for the verified installation."""

import os
import stat
from pathlib import Path

from workbench_git import GitMetadata
from workbench_private_settings import SettingsError, settings
from workbench_scope import PROJECT_ROOTS_SETTINGS, Scope, ScopeError, validate_basis


ROOTS_LIST = "~/.agents/context-workbench-roots.txt"
PERSONAL_ROOTS_SETTINGS = ".agents/workbench-personal-roots-settings"


def checked_list(label, scope):
    """Check the selected file before Git probes, reading or registration."""
    path = os.path.expanduser(label)
    # O_NOFOLLOW on the list alone does not protect its parent directories.
    path = (scope if scope.dirs else Scope([os.path.sep])).checked(path)
    try:
        info = os.lstat(path)
        if stat.S_ISREG(info.st_mode) and info.st_nlink != 1:
            raise ScopeError("the roots list must have only one link")
    except FileNotFoundError:
        pass
    return path


def roots_file(value):
    """Validate a saved choice without opening the chosen list."""
    if value == "none":
        return value
    if (not isinstance(value, str) or not os.path.isabs(value) or ".." in Path(value).parts
            or "\0" in value or value.splitlines() != [value]):
        raise SettingsError("choose an absolute single-line roots-list path without '..', or 'none'")
    return os.path.normpath(value)


def roots_settings(project=None, scope=None, *, selected=None, clear=False):
    """Read, save or clear the choice for one verified installation and account."""
    folder = project or os.path.abspath(os.path.expanduser("~"))
    location = PROJECT_ROOTS_SETTINGS if project else PERSONAL_ROOTS_SETTINGS
    git = GitMetadata(folder, scope or Scope([folder]))
    return settings(folder, git, location, "workbench-roots-settings", "roots-file",
                    roots_file, selected=selected, clear=clear)


def configured_roots_file(chosen, scope, source, argv0, within):
    """Prefer a one-call choice; never infer a saved project from the working folder."""
    if chosen is not None:
        return chosen
    if not scope.dirs:
        return roots_settings()
    checkout = Path(os.path.abspath(argv0)).parent.parent
    if checkout.name == "context-workbench" and checkout.parent.name == ".agents":
        personal = Path(os.path.expanduser(ROOTS_LIST)).parent / "context-workbench"
        project = str(checkout.parent.parent) if checkout != personal else None
    else:
        project = None
    if project is None and within:
        if len(scope.dirs) != 1:
            raise SettingsError("ambiguous project binding; run through the installed project path")
        project = scope.dirs[0]
    if project is None:
        raise SettingsError("run from the installed project path or name its scope with --within")
    scope.checked(project)
    validate_basis(project, source=source, scope=scope)
    return roots_settings(project, scope)
