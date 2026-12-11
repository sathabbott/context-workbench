"""Verify private settings across client mount changes."""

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
VOLUME = MODULE["nfs_volume"]
HEADER = "NV SERVER PORT DEV FSID FSC\n"
VOLUMES = HEADER + "v4 c0000201 801 0:41 acbd:344 no\nv4 c0000201 801 0:52 acbd:344 no\n"
LOCATION = ".agents/test-settings"


class PrivateSettingsTests(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(folder).resolve() / "root"
        (self.root / ".agents").mkdir(parents=True)
        self.record = self.root / LOCATION / str(os.geteuid())

    def choice(self, field=None, clear=False, root=None):
        return SETTINGS(str(root or self.root), SimpleNamespace(gitdir=None), LOCATION, "settings",
                        "selection", str, selected=field, clear=clear)

    @contextmanager
    def on_device(self, number, volumes=VOLUMES, *, inode=None, owner=None, root=None):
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
            if volumes is None:
                raise PermissionError("test volume table is hidden")
            return StringIO(volumes)

        with (patch("sys.platform", "linux"),
              patch.dict(VOLUME.__globals__, {"open": table}),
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
        row = "v4 c0000201 801 0:52 acbd:344 no\n"
        cases = {
            "other filesystem": dict(volumes=VOLUMES.replace(row, row.replace("acbd:344", "acbd:345"))),
            "other server": dict(volumes=VOLUMES.replace(row, row.replace("c0000201", "c0000202"))),
            "other port": dict(volumes=VOLUMES.replace(row, row.replace("801", "802"))),
            "missing metadata": dict(volumes=None),
            "unmapped device": dict(volumes=VOLUMES.replace(row, "")),
            "zero filesystem ID": dict(volumes=VOLUMES.replace(row, row.replace("acbd:344", "0:0"))),
            "ambiguous mapping": dict(volumes=VOLUMES + row),
            "changed owner": dict(owner=origin.st_uid + 1),
            "changed inode": dict(inode=origin.st_ino + 1),
        }
        for label, changes in cases.items():
            with self.subTest(label), self.on_device(52, **changes):
                with self.assertRaisesRegex(ERROR, "do not belong"):
                    self.choice()
                self.assertEqual(self.record.read_bytes(), before)
        with self.on_device(52, volumes=None):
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
        with self.on_device(52, HEADER + "v4 c0000201 801 0:52 acbd:345 no\n",
                            inode=origin.st_ino):
            with self.assertRaisesRegex(ERROR, "do not belong"):
                self.choice()
        self.assertEqual(self.record.read_bytes(), before)

    def test_old_format_keeps_its_strict_device_and_account_binding(self):
        with self.on_device(41, HEADER):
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
                    return ["v4", "c0000201", "801", "acbd:344"]

                with self.on_device(52), patch.dict(SETTINGS.__globals__, {"nfs_volume": after_validation}):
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
            return ["v4", "c0000201", "801", "acbd:344"]

        with self.on_device(52), patch.dict(SETTINGS.__globals__, {"nfs_volume": after_validation}):
            with self.assertRaisesRegex(ERROR, "record changed"):
                self.choice()
        with self.on_device(52):
            self.assertEqual(self.choice(), "replacement")
