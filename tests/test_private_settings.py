"""Verify private settings across client mount changes."""

from builtins import __import__ as import_module
from contextlib import contextmanager
from io import StringIO
import json
import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import runpy
import tempfile
import unittest


MODULE = runpy.run_path(str(Path(__file__).resolve().parents[1] / "bin/workbench_private_settings.py"))
SETTINGS = MODULE["settings"]
ERROR = MODULE["SettingsError"]
NFS_DIRECTORY = MODULE["nfs_directory"]
ROW_41 = "101 99 0:41 / /fixture rw - nfs4 example.invalid:/export rw,addr=192.0.2.1\n"
ROW_52 = "102 99 0:52 / /fixture rw - nfs4 example.invalid:/export rw,addr=192.0.2.1\n"
MOUNTS = ROW_41 + ROW_52
DIRECTORY = ["nfs4", "192.0.2.1", 2049, "example.invalid:/export", 12, "a" * 64]
LOCATION = ".agents/test-settings"


class PrivateSettingsTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve() / "root"
        (self.root / ".agents").mkdir(parents=True)
        self.record = self.root / LOCATION / str(os.geteuid())

    def choice(self, field=None, clear=False, root=None):
        return SETTINGS(str(root or self.root), SimpleNamespace(gitdir=None), LOCATION, "settings",
                        "selection", str, selected=field, clear=clear)

    @contextmanager
    def on_device(self, number, mounts=MOUNTS, *, digest="a" * 64, inode=None, owner=None, root=None):
        """Change only the root's stat identity, consistently by name and fd."""
        root = root or self.root
        actual_stat, actual_fstat = os.stat, os.fstat
        root_info = actual_stat(root)

        def translated(info):
            if not os.path.samestat(info, root_info):
                return info
            fields = list(info)
            fields[2] = os.makedev(0, number)
            if inode is not None:
                fields[1] = inode
            if owner is not None:
                fields[4] = owner
            return os.stat_result(fields)

        def table(*args, **kwargs):
            if mounts is None:
                raise PermissionError("test mount table is hidden")
            return StringIO(mounts)

        with (patch("sys.platform", "linux"),
              patch.dict(NFS_DIRECTORY.__globals__, {
                  "open": table,
                  "nfs_file_handle": lambda fd: ({"41": "101", "52": "102"}[str(number)], 12, digest)
                  if digest else None,
              }),
              patch.object(os, "stat", lambda *args, **kwargs: translated(actual_stat(*args, **kwargs))),
              patch.object(os, "fstat", lambda fd: translated(actual_fstat(fd)))):
            yield

    def test_verified_nfs_selection_survives_device_drift(self):
        with self.on_device(41):
            self.assertEqual(self.choice("selected"), "selected")
        before = self.record.read_bytes()
        self.assertEqual(json.loads(before)["settings"], 2)
        with self.on_device(52):
            self.assertEqual(self.choice(), "selected")
        self.assertEqual(self.record.read_bytes(), before)

    def test_unverified_identity_after_device_drift_preserves_record(self):
        with self.on_device(41):
            self.choice("selected")
        before = self.record.read_bytes()
        origin = self.root.stat()
        cases = {
            "other filesystem": dict(digest="b" * 64),
            "other server": dict(mounts=MOUNTS.replace(ROW_52, ROW_52.replace("192.0.2.1", "192.0.2.2"))),
            "other export": dict(mounts=MOUNTS.replace(ROW_52, ROW_52.replace(":/export", ":/different"))),
            "other port": dict(mounts=MOUNTS.replace(ROW_52, ROW_52.rstrip() + ",port=2050\n")),
            "missing metadata": dict(mounts=None),
            "unmapped device": dict(mounts=MOUNTS.replace("0:52", "0:81")),
            "missing handle": dict(digest=None),
            "ambiguous mount": dict(mounts=MOUNTS + ROW_52),
            "changed owner": dict(owner=origin.st_uid + 1),
            "changed inode": dict(inode=origin.st_ino + 1),
        }
        for label, changes in cases.items():
            with self.subTest(label), self.on_device(52, **changes):
                with self.assertRaisesRegex(ERROR, "do not belong"):
                    self.choice()
                self.assertEqual(self.record.read_bytes(), before)
        with self.on_device(52, mounts=None):
            with self.assertRaisesRegex(ERROR, "filesystem"):
                self.choice("would replace")
        self.assertEqual(self.record.read_bytes(), before)

    def test_copied_and_recreated_location_rejected_with_device_drift(self):
        with self.on_device(41):
            self.choice("selected")
        before = self.record.read_bytes()
        origin = self.root.stat()
        moved = self.root.with_name("moved")
        self.root.rename(moved)
        with self.on_device(52, root=moved):
            with self.assertRaisesRegex(ERROR, "do not belong"):
                self.choice(root=moved)
        self.record.parent.mkdir(parents=True)
        self.record.write_bytes(before)
        self.record.chmod(0o600)
        with self.on_device(52):
            with self.assertRaisesRegex(ERROR, "do not belong"):
                self.choice()
        # Model the root-inode collision on a different mounted filesystem.
        with self.on_device(52, digest="b" * 64, inode=origin.st_ino):
            with self.assertRaisesRegex(ERROR, "do not belong"):
                self.choice()
        self.assertEqual(self.record.read_bytes(), before)

    def test_old_format_keeps_its_strict_device_and_account_binding(self):
        with self.on_device(41, ""):
            self.choice("old")
            self.assertEqual(self.choice(), "old")
        before = self.record.read_bytes()
        self.assertEqual(json.loads(before)["settings"], 1)
        with self.on_device(52):
            with self.assertRaisesRegex(ERROR, "do not belong"):
                self.choice()
        self.assertEqual(self.record.read_bytes(), before)
        with self.on_device(41):
            self.assertEqual(self.choice(), "old")
            self.choice("new")
        new = self.record.read_bytes()
        changed = json.loads(new)
        changed["project"][0] += 1
        self.record.write_text(json.dumps(changed))
        with self.on_device(52):
            with self.assertRaisesRegex(ERROR, "unrecognized"):
                self.choice()
        self.assertEqual(json.loads(self.record.read_bytes()), changed)

    def test_directory_replacement_during_lookup_and_save_is_refused(self):
        for action in (None, "overwrite"):
            with self.subTest(action):
                with self.on_device(41):
                    self.choice("saved")
                before = self.record.read_bytes()
                moved = self.root.with_name("detached")

                def after_validation(*args):
                    self.root.rename(moved)
                    self.root.mkdir()
                    return DIRECTORY

                with self.on_device(52), patch.dict(SETTINGS.__globals__, {"nfs_directory": after_validation}):
                    with self.assertRaisesRegex(ERROR, "location changed"):
                        self.choice(action)
                self.assertFalse(self.record.exists())
                self.root.rmdir()
                moved.rename(self.root)
                self.assertEqual(self.record.read_bytes(), before)
                self.assertEqual(list(self.record.parent.iterdir()), [self.record])

    def test_atomic_replacement_during_lookup_preserves_new_record(self):
        with self.on_device(41):
            self.choice("saved")
        replacement = self.record.with_name("incoming")
        replacement.write_bytes(self.record.read_bytes().replace(b'"saved"', b'"replacement"'))
        replacement.chmod(0o600)

        def after_validation(*args):
            replacement.replace(self.record)
            return DIRECTORY

        with self.on_device(52), patch.dict(SETTINGS.__globals__, {"nfs_directory": after_validation}):
            with self.assertRaisesRegex(ERROR, "record changed"):
                self.choice()
        with self.on_device(52):
            self.assertEqual(self.choice(), "replacement")

    def test_linux_can_save_strict_settings_without_ctypes(self):
        attempts = []

        def without_ctypes(name, *args, **kwargs):
            if name == "ctypes":
                attempts.append(name)
                raise ModuleNotFoundError("_ctypes")
            return import_module(name, *args, **kwargs)

        with patch("sys.platform", "linux"), patch("builtins.__import__", without_ctypes):
            self.assertEqual(self.choice("saved"), "saved")
            self.assertIn("ctypes", attempts)
            self.assertEqual(self.choice(), "saved")
        self.assertEqual(json.loads(self.record.read_bytes())["settings"], 1)
