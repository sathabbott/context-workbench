"""Real installer and commands in temporary installations. No client sessions."""
import hashlib
import os
from pathlib import Path
import runpy
import shlex
import shutil
import stat
import subprocess

import workbench_scope as scope

suite = runpy.run_path(str(Path(__file__).with_name("run-tests")))
FIXTURES = Path(__file__).parent / "fixtures"
V05 = (FIXTURES / "personal-v05.txt").read_text()
SHORT = (FIXTURES / "personal-short.txt").read_text()
V05_PREFIX, delimiter, rules = (FIXTURES / "project-v05.txt").read_text().partition(scope.PROJECT_BEGIN)
V05_BLOCK = delimiter + rules.removesuffix("\n")
STEP = """- Step 1 · Once check 1 below confirms the file, read
  `~/.agents/context-workbench/templates/WORKBENCH.md` in full in a
  separate call, unless you already have since startup or compaction.
  It holds the shared rules for skills, roles and context files.
"""
DEV = V05.replace("- Step 2a", STEP + "- Step 2a")
HOME = scope.HOME_SCOPE + scope.HOME_GUIDANCE
REMINDER = """**At the agreed stop or release** (`workbench-roles`), end that duty.
Keep promised rechecks until done or released. The writer records once
what ended, who received what and who’s next or “none”. If someone else
must save or a save fails, give the user a note for the writer and warn
that others may still send work.

**Before sending or acting on a request between chats** (`workbench-handoff`),
check the current assignment and latest decision for the recipient,
revision, holds and agreed work. Route by request facts alone.
Never ping a retired assignment. If unclear, hold and ask once.

"""


PR53_BLOCK = V05_BLOCK.replace("“Hold off on running the fit”", REMINDER + "“Hold off on running the fit”", 1)


class UpgradeTests(suite["InstallBase"]):
    def setUp(self):
        super().setUp()
        self.folder = Path(self.home)
        self.file = self.folder / "WORKBENCH.md"
        self.storage = self.folder / ".agents"
        self.storage.chmod(0o700)  # Private even under a group-sharing umask.
        self.installer = Path(self.agents, "install")
        # Only the disposable copy can treat the test folder as an account home.
        module = Path(self.bin, "workbench_scope.py")
        module.write_text(module.read_text().replace("pwd.getpwuid(os.getuid()).pw_dir", repr(self.home)))
        self.git(self.agents, "add", "-A")
        self.git(self.agents, "commit", "-qm", "disposable home")
        self.assertEqual(self.install()[0], 0)
        self.assertClean(self.install("--check"))

    def enable(self, guidance=V05, version="v0.5.0", nl="\n", extra=""):
        code, out, err = self.run_bin("context-init", "--home", self.home, "--roots-file", "none")
        self.assertEqual((code, err), (0, ""), out + err)
        first = self.marker(self.home, version) + nl
        self.current = first + self.file.read_text().partition("\n")[2].replace("\n", nl) + extra
        old = first + (HOME + guidance).replace("\n", nl) + extra
        self.file.write_bytes(old.encode())
        return old.encode()

    def backups(self):
        return list(self.storage.glob("WORKBENCH.*.bak"))

    def test_switch_then_install(self):
        old = self.enable(nl="\r\n", extra="\n# My rules\r\nKeep café.\n")
        self.file.chmod(0o640)
        child = self.folder / "work"
        child.mkdir()
        self.assertEqual(self.run_bin("context-root", child), (0, self.home + "\n", ""))
        self.assertClean(self.lint(self.home))
        self.assertProblems(self.install("--check"), "WORKBENCH.md", "backup")
        for root in (self.home, self.make_root(checkpoint=4)):
            code, out, err = self.install("--check-upgrade", root)
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertIn("Home: installer can update", out)
        self.assertEqual(self.file.read_bytes(), old)
        self.assertFalse(self.backups())
        preview = self.install("--check-upgrade", self.home, "--diff")
        self.assertEqual((preview[0], preview[2]), (0, ""), preview)
        self.assertIn("+++ proposed/WORKBENCH.md", preview[1])
        self.assertNotIn("Keep café", preview[1])
        self.assertFalse(self.backups())
        code, out, err = self.install()
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn(hashlib.sha256(self.file.read_bytes()).hexdigest(), preview[1])
        backup, = self.backups()
        self.assertIn(backup.name, out)
        self.assertEqual(backup.read_bytes(), old)
        self.assertEqual(stat.S_IMODE(backup.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(self.file.stat().st_mode), 0o640)
        self.assertEqual(self.file.read_bytes(), self.current.encode())
        self.assertClean(self.install("--check"))
        self.assertIn("already installed", self.install()[1])
        self.assertEqual(self.backups(), [backup])
        self.assertEqual(self.run_bin("context-root", child), (0, self.home + "\n", ""))

    def test_read_only_home_and_pending_wiring(self):
        if os.geteuid() == 0:
            self.skipTest("root can write through read-only permissions")
        original = self.enable()
        link = Path(self.codex_link)
        link.unlink()
        for path in (self.folder, self.storage, link.parent):
            with self.subTest(path=path):
                mode = stat.S_IMODE(path.stat().st_mode)
                path.chmod(0o500)
                try:
                    self.assertProblems(self.install("--check"), "backup", "missing")
                    code, out, err = self.install("--check-upgrade", self.home)
                    self.assertEqual((code, err), (0, ""), out + err)
                    self.assertIn("Home: installer can update", out)
                    self.assertIn("Wiring: 1 planned", out)
                    self.assertError(self.install(), "writ")
                    self.assertFalse(self.backups())
                    self.assertEqual(self.file.read_bytes(), original)
                    self.assertFalse(link.is_symlink())
                finally:
                    path.chmod(mode)

    def test_preserve_pending_and_support_candidate(self):
        self.enable(version=None)
        Path(self.changelog).write_text(self.read(self.changelog).replace("v0.6.0", "v0.6.0-rc.2"))
        self.git(self.agents, "commit", "-qam", "candidate")
        self.git(self.agents, "tag", "-a", "v0.6.0-rc.2", "-m", "candidate")
        self.assertEqual(self.install()[0], 0)
        self.assertEqual(self.file.read_text(), self.current)
        self.assertNotIn("verified", self.file.read_text().splitlines()[0])
        self.assertClean(self.install("--check"))

    def test_trial_and_rejected_forward_marker(self):
        old = self.enable(version="v0.7.0")
        self.git(self.agents, "tag", "-a", "v0.5.0", "-m", "release")
        self.git(self.agents, "commit", "--allow-empty", "-qm", "trial")
        self.assertError(self.install(), "newer")
        self.assertError(self.install("--check"), "newer")
        self.assertEqual(self.file.read_bytes(), old)
        self.file.write_bytes(old.replace(b"v0.7.0", b"v0.5.0"))
        self.assertIn("v0.5.0-1-g", self.install("--version")[1])
        self.assertEqual(self.install()[0], 0)
        self.assertClean(self.install("--check"))

    def test_newer_home_verification_requires_matching_tools_for_repair(self):
        self.enable(version="v0.6.1")
        self.file.write_text(self.current)
        self.assertClean(self.install("--check"))
        link = Path(self.codex_link)
        link.unlink()
        report = self.assertProblems(self.install("--check"), "missing", "use matching trusted tools")
        self.assertNotIn("run install", report)
        self.assertError(self.install(), "matching trusted tools")
        self.assertFalse(link.is_symlink())
        self.assertEqual(self.file.read_text(), self.current)
        self.assertFalse(self.backups())

    def test_disabled_and_interrupted(self):
        index = self.folder / "context"
        index.symlink_to(self.tmp)
        (self.folder / "CLAUDE.md").symlink_to("unrelated")
        self.assertEqual(self.install()[0], 0)
        self.assertClean(self.install("--check"))
        index.unlink()
        (self.folder / "CLAUDE.md").unlink()
        old = self.enable(version=None)
        (index / "README.md").rename(index / "README.md.new")
        self.assertClean(self.install("--check"))
        self.assertEqual(self.install()[0], 0)
        self.assertEqual(self.file.read_bytes(), old)
        self.assertFalse(self.backups())
        self.assertClean(self.run_bin("context-root", self.home))
        (index / "README.md.new").write_text("edited")
        self.assertError(self.install(), "staged index")
        self.assertFalse((index / "README.md").exists())

    def test_links_managed_edit_and_target_drift_block_all_writes(self):
        old = self.enable()
        Path(self.codex_link).unlink()
        other = self.folder / "other"
        self.file.rename(other)
        self.file.symlink_to(other)
        self.assertError(self.install(), "regular file")
        self.file.unlink()
        os.link(other, self.file)
        self.assertError(self.install("--check"), "regular file")
        self.assertError(self.install("--check-upgrade", self.make_root()), "regular file")
        other.unlink()
        self.file.write_bytes(old.replace(b"separate", b"different", 1))
        for args in [(), ("--check",), ("--check-upgrade", self.home)]:
            self.assertError(self.install(*args), "manually")
        self.file.write_bytes(old)
        template = Path(self.agents, "templates/root-WORKBENCH.md")
        template.write_text(template.read_text().replace("## Workbench version", "## Workbench version\nEdited"))
        self.assertError(self.install(), "unrecognized home template")
        self.assertFalse(self.backups())
        self.assertFalse(os.path.lexists(self.codex_link))
        self.assertEqual(self.file.read_bytes(), old)

    def test_preflight_and_later_wiring_failure(self):
        original = self.enable()
        link = Path(self.codex_link)
        link.unlink()
        link.write_text("mine")
        self.assertError(self.install(), "move yours aside")
        self.assertFalse(self.backups())
        self.assertEqual(self.file.read_bytes(), original)
        link.unlink()
        script = self.installer.read_text()
        self.installer.write_text(script.replace("os.symlink(source, link)", "os.symlink(source, link + '/missing')"))
        code, out, err = self.install()
        self.assertEqual(code, 2, out + err)
        self.assertIn("Verified private backup", out)
        self.assertIn("stopped at", err)
        self.assertEqual(self.file.read_text(), self.current)
        self.installer.write_text(script)
        self.assertEqual(self.install()[0], 0)
        self.assertClean(self.install("--check"))
        self.assertEqual(len(self.backups()), 1)

    def test_mismatched_home_and_unsafe_backup_location(self):
        old = self.enable()
        module = Path(self.bin, "workbench_scope.py")
        original = module.read_bytes()
        module.write_bytes(original.replace(repr(self.home).encode(), repr(self.tmp).encode()))
        self.assertError(self.install(), "matching HOME")
        module.write_bytes(original)
        for mode in (0o775, 0o777):
            with self.subTest(mode=oct(mode)):
                self.storage.chmod(mode)
                try:
                    for args in (("--check",), ("--check-upgrade", self.home), ()):
                        result = self.install(*args)
                        self.assertError(result, f"{mode:04o}")
                        self.assertIn("chmod go-w", result[2])
                        self.assertEqual(stat.S_IMODE(self.storage.stat().st_mode), mode)
                        self.assertFalse(self.backups())
                finally:
                    self.storage.chmod(0o700)
        self.assertEqual(self.file.read_bytes(), old)
        self.assertFalse(self.backups())

    def test_shared_rules_missing_or_linked(self):
        old = self.enable()
        shared = Path(self.agents, "templates/WORKBENCH.md")
        shared.write_text(shared.read_text().replace("## Personal startup", "## Old checks"))
        self.assertError(self.install(), "Personal startup")
        root = shared.with_name("root-WORKBENCH.md")
        saved = root.with_suffix(".saved")
        root.rename(saved)
        root.symlink_to(saved)
        self.assertError(self.install(), "symlink")
        self.assertEqual(self.file.read_bytes(), old)
        self.assertFalse(self.backups())

    def test_backup_and_replacement_failures(self):
        original = self.enable()
        script = self.installer.read_text()
        for before, after in (
            ("fd, backup = tempfile.mkstemp", "raise OSError('backup unavailable')\n        fd, backup = tempfile.mkstemp"),
            ("stream.write(original.encode())", "stream.write(b'incomplete')"),
            ("        write_if_unchanged(str(path),", "        Path(backup).write_bytes(b'changed')\n        write_if_unchanged(str(path),"),
            ("os.replace(tmp, path)", "raise OSError('interrupted')"),
        ):
            self.installer.write_text(script.replace(before, after))
            code, out, err = self.install()
            self.assertEqual(code, 2, out + err)
            self.assertIn("stopped at", err)
            self.assertEqual(self.file.read_bytes(), original)
        backups = {p: p.read_bytes() for p in self.backups()}
        self.assertIn(original, backups.values())
        self.installer.write_text(script)
        self.assertEqual(self.install()[0], 0)
        for path, body in backups.items():
            self.assertEqual(path.read_bytes(), body)
        self.assertEqual(self.file.read_text(), self.current)

    def test_failed_write_identifies_unverified_backup(self):
        old = self.enable()
        self.installer.write_text(self.installer.read_text().replace(
            "os.fsync(stream.fileno())", "raise OSError('out of space')"))
        code, out, err = self.install()
        self.assertEqual((code, out), (2, ""), out + err)
        backup, = self.backups()
        self.assertIn(backup.name, err)
        self.assertIn("unverified", err)
        self.assertIn("out of space", err)
        self.assertEqual(self.file.read_bytes(), old)

    def test_edit_or_identical_replacement_before_write(self):
        old = self.enable()
        script = self.installer.read_text()
        for action in ("path.write_text(original + 'edit')", "path.unlink(); path.write_text(original)"):
            self.file.write_bytes(old)
            self.installer.write_text(script.replace("        write_if_unchanged(str(path),",
                                                     f"        {action}\n        write_if_unchanged(str(path),"))
            code, out, err = self.install()
            self.assertEqual(code, 2, out + err)
            self.assertIn("changed", err)
            self.assertEqual(self.file.read_bytes(), old + (b"edit" if "'edit'" in action else b""))

    def test_two_personal_installers(self):
        old = self.enable()
        processes = [subprocess.Popen([str(self.installer)], env=self.env, cwd=self.tmp,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(2)]
        results = [p.communicate(timeout=60) for p in processes]
        self.assertIn(0, [p.returncode for p in processes], results)
        for p, (out, err) in zip(processes, results):
            if p.returncode:
                self.assertEqual(p.returncode, 2, out + err)
                self.assertIn(b"changed", err)
        self.assertTrue(self.backups())
        self.assertTrue(all(p.read_bytes() == old for p in self.backups()))
        self.assertEqual(self.file.read_text(), self.current)
        self.assertClean(self.install("--check"))

    def test_prefix_inventory_and_project_parity(self):
        templates = Path(suite["AGENTS"], "templates")
        intermediate = DEV.replace("Once check 1 below confirms", "Once you confirm")
        current = (templates / "root-WORKBENCH.md").read_text().partition("\n")[2]
        prefixes = [HOME + text for text in (V05, intermediate, DEV, SHORT, current)]
        self.assertEqual([(len(p), hashlib.sha256(p.encode()).hexdigest()) for p in prefixes],
                         list(scope.HOME_PREFIXES))
        for p in prefixes:
            self.assertEqual(scope.home_prefix(p + "Owner rules"), p)
            self.assertFalse(any(p.startswith(other) for other in prefixes if p != other))
        shared = (templates / "WORKBENCH.md").read_text()
        project = scope.project_block(templates.parent)
        for body in (shared, project):
            self.assertEqual(body.count(REMINDER), 1)
        # Historical inputs must stand independently of today's generator.
        self.assertTrue(scope.known_project_block(V05_BLOCK, project))
        self.assertTrue(scope.known_project_block(PR53_BLOCK, project))
        for body, digest in (
            (V05_PREFIX.removesuffix("\n"),
             "7e3216207cb0787da07bc1790b41036f15cf08a087bb19afa3ff32b6bab25d12"),
            (PR53_BLOCK, "4c5d19e94bb14112ffcfc6d81bb7e930c46736f81a2ca39e2f691ef0c37a9470"),
            (V05_BLOCK,
             "5bfd50ae4632a405b7b2ba2a932a66a5ea24275d6fa07399c9e1d67f0c3f52c9"),
            (scope.HOME_POINTER, "db6bff91ef32a5e92a664e710badc0840bfb3ee18c861dd7b0dc23aeb727bdca"),
            (scope.HOME_CLAUDE, "5a45970af056546f80bd7151e9df67a7d4b092a8f43b30a7ff2ed8cc1ca8c8cc"),
            ((templates / "index.md").read_text(),
             "87fc68eea19d968b4fed14d0ab8d9d12174f42a0a4d73e7783d8580d9682d3b3"),
        ):
            self.assertEqual(hashlib.sha256(body.encode()).hexdigest(), digest)

    def test_previous_dev_text_and_appended_rules(self):
        old = self.enable(DEV, extra="Do not touch shared files.\n")
        self.assertProblems(self.install("--check"), "backup")
        self.assertEqual(self.install()[0], 0)
        self.assertEqual(self.file.read_text(), self.current)
        self.assertEqual(self.backups()[0].read_bytes(), old)
        self.assertClean(self.install("--check"))

    def test_first_dev_text_and_home_audit(self):
        old = self.enable(DEV.replace("Once check 1 below confirms", "Once you confirm"))
        root = self.folder / "sibling"
        root.mkdir()
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        self.assertProblems(self.run_bin("context-audit", root), "backup")
        self.assertIn("Global wiring not checked", self.run_bin("context-audit", self.home)[1])
        self.assertEqual(self.install()[0], 0)
        self.assertEqual(self.backups()[0].read_bytes(), old)
        self.assertEqual(self.file.read_text(), self.current)
        self.assertClean(self.install("--check"))

    def test_empty_chain_and_unsafe_paths(self):
        self.assertClean(self.run_bin("context-root", "--chain", self.tmp))
        self.assertError(self.run_bin("context-root", "--chain", "--within", self.home, self.home))
        self.assertError(self.run_bin("context-root", "--chain", self.home + "/notes"))
        nested = self.folder / "two\nlines"
        nested.mkdir()
        self.assertError(self.run_bin("context-root", "--chain", nested))

    def test_chain_through_home_and_bad_parent(self):
        self.enable()
        root = self.folder / "my project"
        root.mkdir()
        self.assertEqual(self.run_bin("context-init", root, "--roots-file", "none")[0], 0)
        code, out, err = self.run_bin("context-root", "--chain", root)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("Skip the home index", out)
        self.assertIn(f"Task root: {root}\n", out)
        self.assertIn(f"Personal installation: {self.agents}\n", out)
        self.assertIn(f"{self.agents}/templates/WORKBENCH.md", out)
        self.assertEqual([line for line in out.splitlines() if line.startswith("Read: ")],
                         [f"Read: {folder}/{name}" for folder in (self.home, root)
                          for name in ("AGENTS.md", "WORKBENCH.md")])
        self.file.write_text("changed")
        self.assertEqual(self.run_bin("context-root", root), (0, f"{root}\n", ""))
        self.assertError(self.run_bin("context-root", "--chain", root))
        self.assertError(self.run_bin("context-root", "--chain", "--chain", root))

    def test_bare_main_with_enclosing_roots(self):
        self.enable()
        outer = self.make_root(self.folder / "parent")
        seed = self.make_repo(self.path("source"), {"file": "text\n"})
        bare = self.path("bare.git")
        self.git(self.tmp, "clone", "-q", "--bare", seed, bare)
        checkout = outer / "linked"
        self.git(bare, "worktree", "add", "-q", checkout, "-b", "feature")
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", checkout)[0], 0)
        self.assertEqual(self.run_bin("context-root", checkout), (0, f"{checkout}\n", ""))
        code, out, err = self.run_bin("context-root", "--chain", checkout)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertEqual([s for s in out.splitlines() if s.startswith(("Home:", "Root:"))],
                         [f"Home: {self.home}", f"Root: {outer}", f"Root: {checkout}"])

    def test_chain_above_worktree_in_bare_repository(self):
        seed = self.make_repo(self.path("source"), {"file": "text\n"})
        wrapper = self.folder / "project"
        wrapper.mkdir()
        self.git(self.tmp, "clone", "-q", "--bare", seed, wrapper / ".bare")
        (wrapper / ".git").write_text("gitdir: ./.bare\n")
        checkout = wrapper / "feature"
        self.git(wrapper, "worktree", "add", "-q", checkout, "-b", "feature")
        plain = wrapper / "unrooted"
        self.git(wrapper, "worktree", "add", "-q", "--detach", plain)
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", checkout)[0], 0)
        for enabled in (False, True):
            if enabled:
                self.enable()
            code, out, err = self.run_bin("context-root", "--chain", checkout)
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertEqual([s for s in out.splitlines() if s.startswith(("Home:", "Root:"))],
                             ([f"Home: {self.home}"] if enabled else []) + [f"Root: {checkout}"])
            for flags in ([], ["--chain"]):
                result = self.run_bin("context-root", *flags, plain)
                if enabled:
                    self.assertError(result, "main worktree unavailable before home fallback")
                else:
                    self.assertClean(result)
        self.assertError(self.lint(plain / "file"), "main worktree unavailable before home fallback")

    def test_submodule_inside_linked_worktree(self):
        source = self.make_repo(self.path("source"), {"text": "x\n"})
        main = self.make_repo(self.folder / "main", {"text": "y\n"})
        linked, other = self.folder / "linked", self.folder / "other"
        self.git(main, "-c", "protocol.file.allow=always", "submodule", "add", "-q", source, "sub")
        self.git(main, "commit", "-qm", "Add submodule")
        self.git(main, "worktree", "add", "-q", "--detach", linked)
        self.git(linked, "-c", "protocol.file.allow=always", "submodule", "update", "--init", "-q")
        sub = linked / "sub"
        self.git(sub, "worktree", "add", "-q", "--detach", other)
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", main)[0], 0)

        def check(expected):
            for folder in (sub, other):
                self.assertEqual(self.run_bin("context-root", folder),
                                 (0, expected[-1].removeprefix("Root: ") + "\n", ""))
                self.assertClean(self.lint(folder / "text"))
                code, out, err = self.run_bin("context-root", "--chain", folder)
                self.assertEqual((code, err), (0, ""), out + err)
                self.assertEqual([s for s in out.splitlines() if s.startswith(("Home:", "Root:"))],
                                 expected)
                self.assertNotIn(".git/", out)

        for enabled in (False, True):
            if enabled:
                self.enable()
            self.assertEqual(self.run_bin("context-root", sub), (0, f"{main}\n", ""))
            check(([f"Home: {self.home}"] if enabled else []) + [f"Root: {main}"])
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", sub)[0], 0)
        check([f"Home: {self.home}", f"Root: {main}", f"Root: {sub}"])
        (Path(main) / "context" / "README.md").write_text("broken\n")
        self.assertError(self.run_bin("context-root", "--chain", sub), "malformed context index")

    def test_version_actions(self):
        import workbench_changelog as changes
        for field, release, checkout, decision in (
            (None, "v0.6.0", "v0.6.0", "Legacy or unrecorded"),
            ("change 3", "v0.6.0", "v0.6.0", "Legacy or unrecorded"),
            ("change 4", "v0.6.0", "v0.6.0", "Stop"),
            ("version v0.6.1", "v0.6.0", "v0.6.0", "Legacy or unrecorded"),
            ("version v0.7.0", "v0.6.0", "unknown", "Stop"),
            ("verified v0.6.0", "v0.6.0", "v0.6.0", "Match"),
            ("verified v0.6.0", "v0.6.0", "v0.5.0-1-g1234567", "Minor only"),
            ("verified v0.6.0", "v0.6.1", "v0.6.1-dirty", "Minor only"),
            ("verified v0.6.3", "v0.6.0", "1234567", "Minor only"),
            ("verified v0.5.0", "v0.6.0", "unknown", "Project upgrade"),
            ("verified v0.7.0", "v0.6.0", "v0.6.0", "Stop"),
            ("verified v1.0.0", "v0.6.0", "v0.6.0", "Stop"),
            ("verified v0.6.10", "v0.6.2", "v0.6.2", "Older tools patch"),
            ("verified v0.6.2", "v0.6.10", "v0.6.10", "Verify patch"),
            ("verified v0.6.0-rc.10", "v0.6.0-rc.2", "v0.6.0-rc.2", "Stop"),
            ("verified v0.6.0", "v0.6.0-rc.1", "v0.6.0-rc.1", "Stop"),
            ("verified v0.6.0-rc.1", "v0.6.0", "v0.6.0", "Candidate"),
            ("verified v0.6.0-rc.1", "v0.6.0-rc.2", "v0.6.0-rc.2", "Candidate"),
        ):
            with self.subTest(field=field, checkout=checkout):
                version = changes.parse(release)
                history = changes.History(version, version[:2], ((*version[:2], 0, changes.FINAL),))
                minimum = (0, 6) if field and field.startswith("verified v0.6.") else None
                actual, action = changes.version_action(field, history, checkout, minimum)
                self.assertEqual(actual, decision, action)

    def test_only_required_steps_and_exact_optional_verification(self):
        import workbench_changelog as changes
        history = changes.versions([
            "## v0.9.0 (2026-12-20)", "Project upgrade: none",
            "## v0.8.0 (2026-12-19)", "Project upgrade: required",
            "## v0.7.0 (2026-12-18)", "Project upgrade: none",
            "## v0.6.0 (2026-12-17)", "Project upgrade: required",
            "## v0.5.0 (2026-12-16)", "## v0.4.0 (2026-12-15)",
        ])
        self.assertEqual(changes.version_text(history.target), "v0.8.0")
        for checkout in ("v0.9.0", "unknown", "v0.9.0-dirty"):
            decision, message = changes.version_action("verified v0.5.0", history, checkout)
            self.assertEqual(decision, "Project upgrade")
            self.assertIn("v0.6.0, v0.8.0", message)
            self.assertNotIn("v0.7", message)
            decision, _ = changes.version_action("verified v0.8.1", history, checkout, (0, 6))
            self.assertEqual(decision, "Optional verification" if checkout == "v0.9.0" else "Minor only")

    def test_personal_minimum_and_later_verification_are_independent(self):
        root = self.folder / "work"
        root.mkdir()
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        path = root / "WORKBENCH.md"
        first, _, rest = path.read_text().partition("\n")
        minimum = "Requires Workbench: v0.6"
        self.assertEqual(rest.count(minimum), 1)
        later = first + " · verified v0.7.2\n" + rest + "\nPrivate rule.\n"
        path.write_text(later)
        self.assertClean(self.lint(root))
        self.assertAdvisory(self.lint("--audit", root), "newer verification")
        for option in ("--compatibility", "--check-upgrade"):
            code, out, err = self.install(option, root)
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertIn("newer verification", out)
            self.assertNotIn("Private rule", out)
            self.assertNotIn("Final field", out)
        self.assertNotIn("proposed/WORKBENCH.md", self.install("--check-upgrade", root, "--diff")[1])
        self.assertEqual(path.read_text(), later)
        path.write_text(later + "This project\nrequires Workbench for shared work.\n")
        self.assertEqual(self.install("--compatibility", root)[0], 0)
        self.assertClean(self.lint(root))
        # A damaged declaration must stop startup even before verification
        # advances. The older marker alone would allow an absent minimum.
        line = later.splitlines().index(minimum) + 1
        for declaration in ("Requires Workbench >= v0.7", "Requires Workbench at least v0.7",
                            "Requires Workbench v0.6"):
            with self.subTest(damaged=declaration):
                bad = later.replace(minimum, declaration).replace("verified v0.7.2", "verified v0.5.0")
                path.write_text(bad)
                for option in ("--compatibility", "--check-upgrade"):
                    self.assertProblems(self.install(option, root), f"WORKBENCH.md: line {line}:")
                self.assertEqual(path.read_text(), bad)
        for declaration in ("", "Requires Workbench: v0.7", "Requires Workbench: v1.0",
                            "Requires Workbench: v0.06", "Requires Workbench v0.6", minimum + "\n" + minimum,
                            "Example\n" + minimum, "requires workbench: v0.6"):
            with self.subTest(declaration=declaration):
                bad = later.replace(minimum, declaration).replace("verified v0.7.2", "verified v0.6.1")
                path.write_text(bad)
                logs = root / "logs"
                if logs.exists():
                    logs.rmdir()
                self.assertEqual(self.install("--compatibility", root)[0], 1)
                self.assertEqual(self.install("--check-upgrade", root)[0], 1)
                self.assertEqual(self.lint("--audit", root)[0], 1)
                self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 2)
                self.assertFalse(logs.exists())
                self.assertEqual(path.read_text(), bad)
        # An example inside a code fence cannot lower the reader requirement.
        example = later.replace("## Workbench version", "~~~\n## Workbench version", 1) + "~~~\n"
        path.write_text(example)
        self.assertEqual(self.install("--compatibility", root)[0], 1)
        self.assertEqual(self.lint("--audit", root)[0], 1)
        self.assertEqual(path.read_text(), example)

    def test_undated_software_support_is_not_verification(self):
        current = Path(self.changelog)
        current.write_text("## Unreleased\n\nSoftware minor: v0.6\n\n"
                           "## v0.5.0 (2026-12-16)\n## v0.4.0 (2026-12-11)\n")
        root = self.folder / "work"
        root.mkdir()
        code, out, err = self.run_bin("context-init", "--roots-file", "none", root)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("verification pending", out)
        self.assertNotIn("Verify a release", out)
        path = root / "WORKBENCH.md"
        first, _, rest = path.read_text().partition("\n")
        for suffix in ("", " · verified v0.5.0"):
            path.write_text(first + suffix + "\n" + rest)
            original = path.read_bytes()
            code, out, err = self.install("--compatibility", root)
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertIn("Software minor: v0.6", out)
            self.assertIn("Project upgrade target: v0.5.0", out)
            self.assertNotIn("Verify a release", out)
            self.assertNotIn("Final field (v0.5", self.install("--check-upgrade", root)[1])
            self.assertAdvisory(self.lint("--audit", root), "verification")
            self.assertEqual(path.read_bytes(), original)

    def test_version_query_keeps_marker_and_original_version_output(self):
        root = self.make_root()
        Path(root, "AGENTS.md").write_text(scope.POINTER)
        path = Path(root, "WORKBENCH.md")
        self.git(self.agents, "tag", "-a", "v0.6.0", "-m", "release")
        lines = self.install("--version")[1]
        for field, expected, label in [
            ("v0.5.0", 0, "Project upgrade"), ("v0.6.0", 0, "Match"),
            ("v0.6.2", 0, "Older tools patch"), ("v0.7.0", 1, "Stop"),
            ("v1.0.0", 1, "Stop"), ("v0.05.0", 1, "Stop"),
        ]:
            declaration = "Requires Workbench: v0.6\n" if field.startswith("v0.6") else ""
            original = self.marker(root, field) + "\n\n## Workbench version\n\n" + declaration
            path.write_text(original)
            code, out, err = self.install("--compatibility", root)
            self.assertEqual((code, err), (expected, ""), out + err)
            self.assertTrue(out.startswith(lines + "Version only: " + label), out)
            self.assertEqual(path.read_text(), original)
        self.assertEqual(self.install("--version"), (0, lines, ""))
        self.assertError(self.install("--compatibility", self.path("missing")))
        self.assertError(self.install("--compatibility", root, "--check"))

    def test_audit_checks_the_instruction_pair_in_the_index(self):
        root = self.make_repo(self.folder / "work", {"README": "Private checkout\n"})
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        body = root / "WORKBENCH.md"
        body.write_text(body.read_text().replace("\n", " · verified v0.6.0\n", 1))
        self.assertClean(self.lint("--audit", root))  # both private
        self.git(root, "add", "AGENTS.md")
        self.assertClean(self.lint(root))
        self.assertClean(self.lint("--audit", root / "context"))
        out = self.assertAdvisory(self.lint("--audit", body), "Git tracks only AGENTS.md", "WORKBENCH.md")
        summary = self.run_bin("context-audit", root)
        self.assertAdvisory(summary, out.strip(), "Audit result: advisories only")
        self.assertEqual(self.git(root, "ls-files"), "AGENTS.md\nREADME\n")
        self.git(root, "add", "WORKBENCH.md")
        self.assertClean(self.lint("--audit", root))
        self.git(root, "update-index", "--force-remove", "AGENTS.md")
        self.assertAdvisory(self.lint("--audit", root), "Git tracks only WORKBENCH.md", "AGENTS.md")
        (root / ".git/index").write_bytes(b"damaged index")
        self.assertError(self.lint("--audit", body), "ls-files")

    def test_unavailable_index_does_not_hide_other_audit_findings(self):
        root = self.make_repo(self.folder / "work", {"README": "Private checkout\n"})
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        with (root / "AGENTS.md").open("a") as agents:
            agents.write("\nPermission duration: indefinite\n")
        self.assertClean(self.lint(root))
        self.assertProblems(self.lint("--audit", root), "verification unrecorded", "malformed permission marker")

        for scoped in (True, False):
            with self.subTest(scoped=scoped):
                if scoped:
                    self.git(root, "config", "core.sparseCheckout", "true")
                    args = ("--within", root, root)
                    reason = "sparse checkout is unavailable"
                else:
                    self.git(root, "config", "--unset", "core.sparseCheckout")
                    (root / ".git/index").write_bytes(b"damaged index")
                    args = (root,)
                    reason = "ls-files"
                for code, out, err in (self.lint("--audit", *args), self.run_bin("context-audit", *args)):
                    self.assertEqual(code, 2, out + err)
                    self.assertIn(reason, err)
                    self.assertIn("verification unrecorded", out)
                    self.assertIn("malformed permission marker", out)
                    self.assertNotIn("Audit result:", out)

    def test_audit_distinguishes_an_old_startup_from_custom_text(self):
        root = self.folder / "work"
        root.mkdir()
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        path = root / "WORKBENCH.md"
        first, current = path.read_text().split("\n", 1)
        verified = first + " · verified v0.6.0\n"
        extra = "Keep this private.\n"
        for rules in (current, current.replace("Read this file", "Read this whole file")):
            path.write_text(verified + rules + extra)
            self.assertClean(self.lint("--audit", root))
        path.write_text(first + " · verified v0.5.0\n" + V05)
        out = self.assertAdvisory(self.lint("--audit", root), "upgrade to v0.6.0")
        self.assertNotIn("older startup", out)
        path.write_text(verified + V05)
        self.assertProblems(self.lint("--audit", root), "missing 'Requires Workbench'")
        for rules in (V05, DEV, SHORT):
            mixed = rules.replace("## Workbench version\n", "## Workbench version\n\nRequires Workbench: v0.6\n")
            original = (verified + mixed + extra).replace("\n", "\r\n").encode()
            path.write_bytes(original)
            self.assertClean(self.lint(root))
            out = self.assertAdvisory(self.lint("--audit", root), "older startup", "verified v0.6.0")
            self.assertNotIn("Keep this private", out)
            self.assertEqual(path.read_bytes(), original)

    def test_private_personal_proposal_is_separate_from_installer_changes(self):
        root = self.folder / "work"
        root.mkdir()
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        path = root / "WORKBENCH.md"
        first = path.read_text().splitlines()[0] + " · verified v0.5.0\r\n"
        suffix = "Private decision λ\nAnother rule.\r\n"
        projected = first + path.read_text().partition("\n")[2].replace("\n", "\r\n") + suffix
        old = (first + V05.replace("\n", "\r\n") + suffix).encode()
        path.write_bytes(old)
        summary = self.install("--check-upgrade", root)
        self.assertEqual((summary[0], summary[2]), (0, ""), summary)
        self.assertIn(f"lines 2–{1 + len(V05.splitlines())}", summary[1])
        self.assertIn("Minimum: not declared -> v0.6", summary[1])
        self.assertIn("older tools", summary[1])
        self.assertNotIn("Private decision", summary[1])
        code, out, err = self.install("--check-upgrade", root, "--diff")
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("Owner proposal only", out)
        self.assertIn(hashlib.sha256(projected.encode()).hexdigest(), out)
        self.assertNotIn("Private decision", out)
        self.assertNotIn("verified v0.5.0", out)
        self.assertEqual(self.install()[0], 0)
        self.assertEqual(path.read_bytes(), old)
        path.write_bytes(projected.encode())
        summary = self.install("--check-upgrade", root)[1]
        self.assertIn("review appended rules", summary)
        self.assertNotIn("Minimum:", summary)
        self.assertEqual(path.read_bytes(), projected.encode())

    def test_preview_registered_roots_is_read_only_and_bounded(self):
        old = self.enable(extra="Keep my rule.\n")
        root = self.folder / "child"
        root.mkdir()
        self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)
        body = root / "WORKBENCH.md"
        first = body.read_text().splitlines()[0] + " · verified v0.5.0\n"
        body.write_text(first + V05)
        listing = self.storage / "context-workbench-roots.txt"
        listing.write_text(f"{root}\n{self.home}\n{root}\n")
        args = ("context-audit", "--check-upgrade")
        code, out, err = self.run_bin(*args)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("Guidance: review required (older personal startup)", out)
        self.assertIn("Minimum: not declared -> v0.6", out)
        self.assertIn("Version only: Project upgrade", out)
        self.assertIn("Guidance: older home text", out)
        self.assertEqual(out.count("Home: installer can update"), 2)
        self.assertIn("Already checked root", out)
        self.assertIn("coverage: complete", out)
        self.assertIn("Upgrade preview: complete", out)
        self.assertEqual(self.file.read_bytes(), old)
        self.assertEqual(body.read_text(), first + V05)
        self.assertFalse(self.backups())
        self.assertProblems(self.run_bin(*args, "--budget-bytes", "1", root), "Upgrade preview: blocked")
        missing = self.folder / "missing"
        listing.write_text(f"{missing}\n{root}\n")
        self.assertEqual(self.run_bin(*args, "--budget-bytes", "1")[0], 2)
        body.write_text(first + "\n## Workbench version\nKeep my custom rules.\n")
        code, out, err = self.run_bin(*args, root)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("review required (custom instructions)", out)
        self.assertNotIn(str(missing), out)
        body.write_text(first.replace("v0.5.0", "v0.7.0") + V05)
        self.assertProblems(self.run_bin(*args, root), "Version only: Stop")
        self.file.write_bytes(old.replace(b"activation", b"change", 1))
        self.assertEqual(self.run_bin(*args, self.home)[0], 2)
        self.assertFalse(self.backups())

    def test_preview_not_an_audit(self):
        root = self.make_root(checkpoint=5)
        args = ("context-audit", "--check-upgrade")
        code, out, err = self.run_bin(*args, root)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("Wiring: no changes planned", out)
        self.assertIn("adoption deferred (inline instructions)", out)
        self.assertNotIn("Audit result:", out)
        # The inline verified field is a lint violation, not a preview failure.
        self.assertProblems(self.run_bin("context-audit", root), "verified release requires", "Lint violations")
        self.assertError(self.run_bin(*args, "--memory", root))
        self.assertEqual(self.run_bin(*args, "--within", root, root)[0], 2)
        self.assertFalse(Path(root, "WORKBENCH.md").exists())


class ReleaseTests(suite["Base"]):
    """Check from the supplied guide and the installed tools, never the incoming tree."""
    tag = "v0.6.0"
    notice = "Context Workbench " + tag
    root = Path(suite["AGENTS"])

    def setUp(self):
        super().setUp()
        self.remote = self.make_repo(self.path("remote"), {"CHANGELOG.md": "## v0.5.0 (2026-12-17)\n"})
        self.old = self.git(self.remote, "rev-parse", "HEAD").strip()
        self.git(self.remote, "tag", "-a", "v0.5.0", "-m", "Context Workbench v0.5.0")
        self.local = self.path("clean clone")
        self.git(self.tmp, "clone", "--no-tags", self.remote, self.local)
        self.program = Path(self.bin, "verify-release.py")

    def merge(self, message=None, changelog=None):
        """Return the new release merge ID on the disposable origin."""
        branch = "candidate-" + self.git(self.remote, "rev-parse", "HEAD").strip()
        self.git(self.remote, "switch", "-qc", branch)
        self.write(self.remote + "/CHANGELOG.md",
                   changelog or f"# Changelog\n\n## {self.tag} (2026-12-29)\n\n## Old entry edited\n")
        self.write(self.remote + "/bin/verify-release.py", 'raise SystemExit("Wrong verifier")\n')
        self.git(self.remote, "add", "-A")
        self.git(self.remote, "commit", "--allow-empty", "-qm", self.notice)
        self.git(self.remote, "switch", "-q", "main")
        self.git(self.remote, "merge", "--no-ff", "-qm", "Release", "-m", message or self.notice, branch)
        return self.git(self.remote, "rev-parse", "HEAD").strip()

    def guide_command(self):
        """Check the complete command before substituting the fixture URL and request."""
        guide = (self.root / "upgrade-v0.6.md").read_text(encoding="utf-8")
        section = guide.split("## Verify from v0.5\n")[1]
        command = section.split("```bash\n")[1].split("\n```")[0]
        words = shlex.split(command)
        self.assertEqual(words, ["python3", "-IB", "-c", self.program.read_text(encoding="utf-8"),
                                 "https://github.com/sathabbott/context-workbench.git", "latest"])
        return words[:-2]

    def check(self, *args, success=None, stop=None, origin=None, fetched_tag=None):
        """Require the same verdict and unchanged working tree on both starting paths."""
        self.assertTrue(bool(success) ^ bool(stop))
        for command in (self.guide_command(), ["python3", "-IB", self.program]):
            with self.subTest(source=command[2]):
                if fetched_tag is not None:
                    # Reach fetch even if the other verifier left a conflicting tag.
                    self.git(self.local, "update-ref", "-d", "refs/tags/" + self.tag)
                run = subprocess.run([*command, origin or self.remote, *args], cwd=self.local,
                                     env=self.env, capture_output=True, text=True, timeout=30)
                self.assertEqual(run.returncode, 1 if stop else 0, run.stdout + run.stderr)
                self.assertEqual(run.stdout.strip(), success or "")
                if stop:
                    self.assertIn("STOP. " + stop, run.stderr)
                self.assertEqual(self.git(self.local, "rev-parse", "HEAD").strip(), self.old)
                self.assertEqual(self.git(self.local, "status", "--porcelain"), "")
                if fetched_tag is not None:
                    actual = self.git(self.local, "rev-parse", "refs/tags/" + self.tag).strip()
                    self.assertEqual(actual, fetched_tag)

    def test_check_legacy_and_superseded_notice(self):
        self.check("v0.5.0", stop="Expected a final release from v0.6 onward.")
        self.merge()  # first attempt never tagged
        commit = self.merge()
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        # Later title and partial body matches must not supersede the release.
        self.git(self.remote, "commit", "--allow-empty", "-qm", self.notice, "-m", self.notice + " draft")
        self.check("latest", origin=self.path("other"), stop="Expected the agreed origin.")
        self.assertFalse(Path(self.local, ".git/FETCH_HEAD").exists())
        self.check("latest", success=f"Verified {self.tag} at {commit} on main")
        self.assertEqual(self.git(self.local, "rev-parse", self.tag), self.git(self.remote, "rev-parse", self.tag))
        self.merge()  # a later exact notice conflicts with the tag
        self.check(self.tag, stop="The latest notice for this release must be on the tagged merge.")

    def test_non_merge_notice_and_tag(self):
        self.git(self.remote, "commit", "--allow-empty", "-qm", "ordinary", "-m", self.notice)
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        self.check(self.tag, stop="The latest notice for this release must be on the tagged merge.")

    def test_tag_shape_and_subject(self):
        self.merge()
        self.git(self.remote, "tag", self.tag)
        self.check(self.tag, stop="Check the annotated tag and subject.")
        self.git(self.remote, "tag", "-a", "v0.6.1", "-m", self.notice)
        self.check("v0.6.1", stop="Check the annotated tag and subject.")

    def test_wrong_heading(self):
        self.merge(changelog="## v0.6.1 (2026-12-29)\n")
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        self.check(self.tag, stop="Check the release heading.")

    def test_heading_in_an_indented_fence(self):
        self.merge(changelog=f"  ~~~\n## {self.tag} (2026-12-29)\n  ~~~\n")
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        self.check(self.tag, stop="Check the release heading.")

    def test_missing_notice(self):
        self.merge(message=self.notice + " draft")
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        self.check(self.tag, stop="Missing release notice on main.")

    def test_conflicting_notices(self):
        self.merge(message=self.notice + "\nContext Workbench v0.6.1")
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        self.check(self.tag, stop="The latest notice for this release must be on the tagged merge.")

    def test_local_tag_is_not_public(self):
        commit = self.merge()
        self.git(self.local, "fetch", "--no-tags", "origin", "main")
        self.git(self.local, "tag", "-a", self.tag, commit, "-m", self.notice)
        original = self.git(self.local, "rev-parse", self.tag)
        self.check("--local-tag", self.tag, success=f"Local tag only: {self.tag} at {commit} on main")
        self.check(self.tag, stop="No matching final release on origin.")
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice, "-m", "Different object")
        self.check(self.tag, stop="Keep the local tag. Its object differs.")
        self.assertEqual(self.git(self.local, "rev-parse", self.tag), original)

    def test_tag_changed_after_advertisement(self):
        self.merge()
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        listing = self.git(self.local, "ls-remote", "--refs", "--tags", "origin")
        # Same merge and subject, different annotated tag object.
        self.git(self.remote, "tag", "-fa", self.tag, "-m", self.notice, "-m", "Replacement")
        replacement = self.git(self.remote, "rev-parse", "refs/tags/" + self.tag).strip()
        self.assertNotIn(replacement, listing)

        # Replay only the original listing. Fetch and all local queries use real Git.
        shim = Path(self.tmp, "git")
        shim.write_text(f"""#!/bin/sh
if [ "$1" = --no-replace-objects ] && [ "$2" = ls-remote ]; then
    printf '%s' {shlex.quote(listing)}
else
    exec {shlex.quote(shutil.which("git"))} "$@"
fi
""")
        shim.chmod(0o700)
        self.env["PATH"] = self.tmp + os.pathsep + self.env["PATH"]
        self.check(self.tag, stop="The advertised tag changed.", fetched_tag=replacement)

    def test_requested_minor(self):
        commit = self.merge()
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        self.tag = "v0.10.0"
        self.notice = "Context Workbench " + self.tag
        latest = self.merge()
        self.git(self.remote, "tag", "-a", self.tag, "-m", self.notice)
        for name in ("v0.11.0-rc.1", "v0.1234567890.0", "v0.11.0\u2028rc1"):
            self.git(self.remote, "tag", name)
        self.check("v0.6", success=f"Verified v0.6.0 at {commit} on main")
        self.check("latest", success=f"Verified {self.tag} at {latest} on main")

    def test_fetch_settings(self):
        old = "+refs/heads/testers:refs/remotes/origin/testers"
        self.check("--check-fetch", success="No explicit testers mapping.")
        self.git(self.local, "config", "--add", "remote.origin.fetch", old)
        self.check("--check-fetch", success="One local testers mapping. Check branch dependencies before any repair.")
        self.write(self.path("inherited"), "[remote \"origin\"]\n    fetch = " + old + "\n")
        self.git(self.local, "config", "include.path", self.path("inherited"))
        self.check("--check-fetch", stop="Review inherited fetch settings.")
        self.git(self.local, "config", "--unset", "include.path")
        self.git(self.local, "config", "--add", "remote.origin.fetch", old)
        self.check("latest", stop="Review missing, duplicate or custom fetch mappings.")
        self.assertFalse(Path(self.local, ".git/FETCH_HEAD").exists())

    def test_upgrade_entry_points(self):
        """Keep links from installed releases and older conversations usable."""
        root = Path(suite["AGENTS"])
        maintain = "skills/workbench-maintain/SKILL.md"
        guide = "upgrade-v0.6.md"
        for file, headings in (
            ("versioning.md", ["Update", "Choose a release", "Reinstall and check", "If main has diverged",
                               "Check settings before a return", "Verify the release on main", "Check old fetch settings"]),
            ("scripts.md", ["Preview an upgrade", "Automated audits", "Updating home"]),
            (maintain, ["Update the installation", "If the upgrade pauses", "Verify a release", "Upgrade a project"]),
            (guide, ["Verify from v0.5", "Before the switch", "Review the project rules", "Adopt v0.6 in each project",
                     "If you have already switched"]),
        ):
            text = (root / file).read_text(encoding="utf-8")
            for heading in headings:
                self.assertEqual([s.lstrip("# ") for s in text.splitlines() if s.startswith("##")].count(heading),
                                 1, f"{file}: {heading}")
        self.assertIn('<a id="update"></a>', (root / "README.md").read_text(encoding="utf-8"))
        recovery = (root / guide).read_text(encoding="utf-8").split("## If you have already switched")[1]
        self.assertIn("](#before-the-switch)", recovery)
        for file in ("README.md", "versioning.md", "CHANGELOG.md", maintain):
            text = (root / file).read_text(encoding="utf-8")
            link = ("../../" if file == maintain else "") + guide
            self.assertIn(f"]({link})", text, file)
        self.guide_command()
        for file in ("CONTRIBUTING.md", "getting-started.md", "standard.md", maintain):
            self.assertIn("versioning.md#verify-the-release-on-main", (root / file).read_text(encoding="utf-8"))
        self.assertIn("](bin/verify-release.py)", (root / "versioning.md").read_text(encoding="utf-8"))
        self.assertIn("blob/v0.5.0/CHANGELOG.md#upgrade-to-v05", recovery)
        for path in (maintain, "CHANGELOG.md"):
            self.assertIn('git show "$commit:' + path + '"', (root / "versioning.md").read_text(encoding="utf-8"))
