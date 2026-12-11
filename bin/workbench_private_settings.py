"""Private per-account records shared by Workbench settings."""

import errno
import json
import os
import re
import stat
import sys
from contextlib import ExitStack


class SettingsError(ValueError):
    """A private settings record could not be verified or updated."""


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


def nfs_volume(device):
    """Return kernel-provided NFSv4 identity for a directory device.

    A client mount's device number can change. An NFS filesystem ID is
    meaningful within its server, so keep the endpoint in the binding too.
    An invisible or ambiguous volume cannot authorize cross-device reads.
    """
    if sys.platform != "linux":
        return None
    local = f"{os.major(device)}:{os.minor(device)}"
    try:
        with open("/proc/fs/nfsfs/volumes", encoding="ascii") as volumes:
            if volumes.readline().split() != ["NV", "SERVER", "PORT", "DEV", "FSID", "FSC"]:
                return None
            matches = [fields for line in volumes if len(fields := line.split()) > 3
                       and fields[3] == local]
    except (OSError, UnicodeError):
        return None
    if len(matches) != 1 or len(matches[0]) != 6:
        return None
    version, server, port, _, fsid, _ = matches[0]
    if (version != "v4" or not re.fullmatch(r"[0-9a-f]{8}|[0-9a-f]{32}", server)
            or not re.fullmatch(r"[0-9a-f]{1,4}", port)
            or not re.fullmatch(r"[0-9a-f]{1,16}:[0-9a-f]{1,16}", fsid)
            or not any(int(value, 16) for value in fsid.split(":"))):
        return None
    return [version, server, port, fsid]


def settings(project, git, location, key, field, validate, *, selected=None, clear=False):
    """Read, replace or clear only the current account's local record.

    Directory descriptors keep file operations within the selected project.
    Saving uses an atomic rename so a reader sees one complete selection.
    """
    if sys.platform not in ("linux", "darwin") or not hasattr(os, "O_NOFOLLOW"):
        if clear:
            try:
                os.lstat(os.path.join(project, location))
            except FileNotFoundError:
                return None
        raise SettingsError("this platform cannot verify private account settings")
    uid = os.geteuid()
    name = str(uid)
    folder_name = os.path.basename(location)
    folder_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    if selected is not None:
        selected = validate(selected)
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
                return None
            raise
        created_folder = False
        if selected is not None:
            verify_git(git, location, name)
            try:
                os.mkdir(folder_name, 0o700, dir_fd=agents)
                created_folder = True
            except FileExistsError:
                pass
        try:
            folder = directory(folder_name, agents)
        except FileNotFoundError:
            return None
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
                raise SettingsError("invalid private settings file")
            verify_git(git, location, name)
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=folder)
        except FileNotFoundError:
            entry, fd = None, None
        root_stat = os.fstat(root)
        identity = [uid, project, root_stat.st_dev, root_stat.st_ino]
        version = 1
        saved_version = None

        def check_paths():
            # The descriptors still refer to the old directories if their
            # names were replaced during validation.
            try:
                matches = (
                    os.path.samestat(root_stat, os.stat(project, follow_symlinks=False))
                    and os.path.samestat(os.fstat(agents), os.stat(".agents", dir_fd=root, follow_symlinks=False))
                    and os.path.samestat(os.fstat(folder), os.stat(folder_name, dir_fd=agents, follow_symlinks=False))
                )
            except FileNotFoundError:
                matches = False
            if not matches:
                raise SettingsError("the private settings location changed")
            try:
                current = os.stat(name, dir_fd=folder, follow_symlinks=False)
            except FileNotFoundError:
                current = None
            if (entry is None) != (current is None) or (
                    entry is not None and not os.path.samestat(entry, current)):
                raise SettingsError("the private settings record changed")

        def nfs_identity():
            volume = nfs_volume(root_stat.st_dev)
            if volume is None:
                return None
            return [uid, project, [*volume, root_stat.st_uid], root_stat.st_ino]

        if fd is not None:
            with os.fdopen(fd, "rb") as record:
                if not os.path.samestat(entry, require_private(record.fileno(), uid)):
                    raise SettingsError("the private settings record changed")
                try:
                    saved = json.load(record)
                except (ValueError, RecursionError) as error:
                    raise SettingsError("invalid private settings record") from error
                saved_version = saved.get(key) if isinstance(saved, dict) else None
                if (type(saved_version) is not int or saved_version not in (1, 2)
                        or not isinstance(saved.get("project"), list)
                        or len(saved["project"]) != 4 or saved["project"][0] != uid):
                    raise SettingsError("unrecognized private settings record; the file was preserved")
                saved_value = validate(saved.get(field))
                if selected is None and not clear:
                    binding = nfs_identity() if saved_version == 2 else identity
                    if binding is None or saved["project"] != binding:
                        raise SettingsError("settings do not belong to this project location")
                    check_paths()
                    return saved_value
        if clear and fd is not None:
            check_paths()
            os.unlink(name, dir_fd=folder)
        if selected is None:
            return None
        binding = nfs_identity()
        if binding is not None:
            version, identity = 2, binding
        elif saved_version == 2:
            raise SettingsError("cannot verify the saved settings filesystem; the file was preserved")
        tmp = ".install-" + os.urandom(12).hex()
        flags = os.O_WRONLY | os.O_EXCL | os.O_CREAT | os.O_NOFOLLOW
        fd = os.open(tmp, flags, 0o600, dir_fd=folder)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as output:
                require_private(output.fileno(), uid)
                json.dump({key: version, "project": identity, field: selected}, output)
                output.write("\n")
            check_paths()
            os.replace(tmp, name, src_dir_fd=folder, dst_dir_fd=folder)
        except BaseException:
            os.unlink(tmp, dir_fd=folder)
            raise
        return selected


def verify_git(git, location, name):
    if not git.gitdir:
        return
    path = f"{location}/{name}"
    if (git.run("ls-files", "-z", "--", path)
            or not git.run("check-ignore", "--", path, success=(0, 1))):
        raise SettingsError("the private settings entry must be untracked and ignored by Git")
