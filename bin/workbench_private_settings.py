"""Private per-account records shared by Workbench settings."""

import errno
import hashlib
import ipaddress
import json
import os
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


def nfs_file_handle(fd):
    """Get the Linux handle and mount ID for the opened directory."""
    try:
        import ctypes
        handle_at = ctypes.CDLL(None).name_to_handle_at
    except (ImportError, OSError, AttributeError):
        return None

    class FileHandle(ctypes.Structure):
        _fields_ = [("size", ctypes.c_uint), ("kind", ctypes.c_int),
                    ("data", ctypes.c_ubyte * 128)]

    handle = FileHandle()
    handle.size = len(handle.data)
    mount = ctypes.c_int()
    handle_at.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.POINTER(FileHandle),
                         ctypes.POINTER(ctypes.c_int), ctypes.c_int]
    # AT_EMPTY_PATH identifies the file already held by fd. Do not reopen a
    # name or use the handle to obtain access to anything.
    if handle_at(fd, b"", ctypes.byref(handle), ctypes.byref(mount), 0x1000):
        return None
    if not (0 < handle.size <= len(handle.data) and handle.kind > 0 and mount.value > 0):
        return None
    digest = hashlib.sha256(bytes(handle.data[:handle.size])).hexdigest()
    return str(mount.value), handle.kind, digest


def nfs_directory(fd, device):
    """Bind an NFSv4 directory handle to the server that issued it.

    The kernel mount ID and device number select current metadata. Neither
    is a persistent identity. Mountinfo is usable even when a sandbox's
    separate network namespace hides the NFS volume table.
    """
    if sys.platform != "linux":
        return None
    handle = nfs_file_handle(fd)
    if handle is None:
        return None
    mount, kind, digest = handle
    try:
        with open("/proc/self/mountinfo", encoding="utf-8", errors="surrogateescape") as mounts:
            rows = [fields for line in mounts if (fields := line.split()) and fields[0] == mount]
    except OSError:
        return None
    if len(rows) != 1 or len(rows[0]) < 10:
        return None
    fields = rows[0]
    options_start = fields[6:]
    if (fields[2] != f"{os.major(device)}:{os.minor(device)}"
            or "-" not in options_start):
        return None
    remote = options_start[options_start.index("-") + 1:]
    if len(remote) != 3 or remote[0] != "nfs4" or ":/" not in remote[1]:
        return None
    _, source, options = remote
    options = options.split(",")
    addresses = [option[5:] for option in options if option.startswith("addr=")]
    ports = [option[5:] for option in options if option.startswith("port=")]
    if len(addresses) != 1 or len(ports) > 1:
        return None
    try:
        address = str(ipaddress.ip_address(addresses[0]))
        port = int(ports[0]) if ports else 2049
    except ValueError:
        return None
    if not 0 < port <= 65535:
        return None
    return ["nfs4", address, port, source, kind, digest]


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
            except OSError:
                matches = False
            if not matches:
                raise SettingsError("the private settings location changed")
            try:
                current = os.stat(name, dir_fd=folder, follow_symlinks=False)
            except FileNotFoundError:
                current = None
            except OSError as error:
                raise SettingsError("the private settings record changed") from error
            if (entry is None) != (current is None) or (
                    entry is not None and not os.path.samestat(entry, current)):
                raise SettingsError("the private settings record changed")

        def nfs_identity():
            remote = nfs_directory(root, root_stat.st_dev)
            if remote is None:
                return None
            return [uid, project, [*remote, root_stat.st_uid], root_stat.st_ino]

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
