"""Store a project user's skill-directory selection without accessing those directories."""

import errno
import json
import os
from pathlib import Path
import stat
import sys
from contextlib import ExitStack

from workbench_scope import PERSONAL_SKILLS


class SettingsError(Exception):
    """A private settings record could not be verified or updated."""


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


def require_private(fd, uid):
    info = os.fstat(fd)
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != uid
            or info.st_mode & 0o077):
        raise SettingsError("the settings file is not a private regular file owned by this account")
    if sys.platform == "darwin":
        # A macOS extended ACL can grant access in addition to the Unix mode.
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        libc.acl_get_fd_np.restype = ctypes.c_void_p
        acl = libc.acl_get_fd_np(fd, 0x100)  # ACL_TYPE_EXTENDED from sys/acl.h
        if acl is not None:
            libc.acl_free(ctypes.c_void_p(acl))
            raise SettingsError("the settings file has an extended access list")
        if ctypes.get_errno() != errno.ENOENT:
            raise SettingsError("cannot verify private access to the settings file")
    return info


def settings(project, git, *, selected=None, clear=False):
    """Read, replace or clear only the current account's local record.

    Directory descriptors keep file operations within the selected project.
    Saving uses an atomic rename so a reader sees one complete selection.
    """
    if sys.platform not in ("linux", "darwin") or not hasattr(os, "O_NOFOLLOW"):
        if clear:
            try:
                os.lstat(os.path.join(project, PERSONAL_SKILLS))
            except FileNotFoundError:
                return []
        raise SettingsError("this platform cannot verify private account settings")
    uid = os.geteuid()
    name = str(uid)
    folder_name = os.path.basename(PERSONAL_SKILLS)
    folder_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    if selected is not None:
        selected = directories(selected)
    with ExitStack() as files:
        def directory(path, parent=None):
            fd = os.open(path, folder_flags, dir_fd=parent)
            files.callback(os.close, fd)
            return fd

        root = directory(project)
        try:
            agents = directory(".agents", root)
        except FileNotFoundError:
            if selected is None:
                return []
            raise
        created_folder = False
        if selected is not None:
            verify_git(git, name)
            try:
                os.mkdir(folder_name, 0o700, dir_fd=agents)
                created_folder = True
            except FileExistsError:
                pass
        try:
            folder = directory(folder_name, agents)
        except FileNotFoundError:
            return []
        if created_folder:
            # Users who share write access to .agents can create their own
            # records, even when the first user has a private default umask.
            parent, current = os.fstat(agents), os.fstat(folder)
            if current.st_uid != uid:
                raise SettingsError("the settings directory changed during setup")
            mode = parent.st_mode & 0o777
            if current.st_gid != parent.st_gid:
                mode &= ~0o070
            os.fchmod(folder, mode | stat.S_ISVTX | (current.st_mode & stat.S_ISGID))
        try:
            entry = os.stat(name, dir_fd=folder, follow_symlinks=False)
            if not stat.S_ISREG(entry.st_mode) or entry.st_uid != uid or entry.st_nlink != 1:
                raise SettingsError("invalid personal skill settings file")
            verify_git(git, name)
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=folder)
        except FileNotFoundError:
            fd = None
        root_stat = os.fstat(root)
        identity = [uid, project, root_stat.st_dev, root_stat.st_ino]
        if fd is not None:
            with os.fdopen(fd, "rb") as record:
                if not os.path.samestat(entry, require_private(record.fileno(), uid)):
                    raise SettingsError("the personal skill record changed")
                try:
                    saved = json.load(record)
                except (ValueError, RecursionError) as error:
                    raise SettingsError("invalid private settings record") from error
                if (not isinstance(saved, dict) or saved.get("workbench-personal-skills") != 1
                        or not isinstance(saved.get("project"), list)
                        or len(saved["project"]) != 4 or saved["project"][0] != uid):
                    raise SettingsError("unrecognized personal skill record; the file was preserved")
                saved_dirs = directories(saved.get("directories"))
                if selected is None and not clear:
                    if saved["project"] != identity:
                        raise SettingsError("settings do not belong to this project location")
                    return saved_dirs
        if clear and fd is not None:
            os.unlink(name, dir_fd=folder)
        if selected is None:
            return []
        tmp = ".install-" + os.urandom(12).hex()
        flags = os.O_WRONLY | os.O_EXCL | os.O_CREAT | os.O_NOFOLLOW
        fd = os.open(tmp, flags, 0o600, dir_fd=folder)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as output:
                require_private(output.fileno(), uid)
                json.dump({"workbench-personal-skills": 1, "project": identity, "directories": selected}, output)
                output.write("\n")
            os.replace(tmp, name, src_dir_fd=folder, dst_dir_fd=folder)
        except BaseException:
            os.unlink(tmp, dir_fd=folder)
            raise
        return selected


def verify_git(git, name):
    if not git.gitdir:
        return
    path = f"{PERSONAL_SKILLS}/{name}"
    if (git.run("ls-files", "-z", "--", path)
            or not git.run("check-ignore", "--", path, success=(0, 1))):
        raise SettingsError("the private settings entry must be untracked and ignored by Git")
