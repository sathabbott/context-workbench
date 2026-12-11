"""Store a project user’s skill-directory selection without accessing those directories."""

import os
from pathlib import Path

from workbench_scope import PERSONAL_SKILLS
from workbench_private_settings import SettingsError, settings as private_settings


def directories(values):
    """Validate directory names lexically. Their accessibility is decided at lookup."""
    if not isinstance(values, list) or not values:
        raise SettingsError("select at least one absolute skill directory")
    for value in values:
        if (not isinstance(value, str) or not os.path.isabs(value)
                or ".." in Path(value).parts or "\x00" in value
                or value.splitlines() != [value]):
            raise SettingsError("use absolute, single-line skill directory paths without '..'")
    return list(dict.fromkeys(os.path.normpath(value) for value in values))


def settings(project, git, *, selected=None, clear=False):
    """Read, save or clear this account’s personal skill directories."""
    return private_settings(project, git, PERSONAL_SKILLS, "workbench-personal-skills",
                            "directories", directories, selected=selected, clear=clear) or []
