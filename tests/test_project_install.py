"""Project-local install, check and removal in disposable projects."""
import json
import os
from pathlib import Path
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest


WORKBENCH = Path(__file__).resolve().parents[1]
ANCHOR = Path(".agents/context-workbench")
RECORD = Path(".agents/context-workbench-local.md")
PERSONAL_RECORDS = Path(".agents/workbench-personal-skills")
LINKS = (Path(".agents/skills/workbench-setup"), Path(".claude/skills/workbench-setup"))


class ProjectInstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()
        self.source = self.folder / "Workbench source"
        self.copy_source(self.source)
        self.project = self.folder / "My project"
        self.project.mkdir()
        self.home = self.folder / "Unrelated home"
        self.home.mkdir()
        (self.home / ".gitconfig").write_text("invalid config, must never be read\n")
        self.env = os.environ.copy()
        self.env.update(HOME=str(self.home), CODEX_HOME="invalid-relative-home",
                        CLAUDE_CONFIG_DIR="invalid-relative-home",
                        GIT_AUTHOR_NAME="Test", GIT_AUTHOR_EMAIL="test@example.invalid",
                        GIT_COMMITTER_NAME="Test", GIT_COMMITTER_EMAIL="test@example.invalid")

    @staticmethod
    def copy_source(path):
        path.mkdir(parents=True)
        for name in ("install", "rules.md", "project-rules.md", "CHANGELOG.md"):
            shutil.copy2(WORKBENCH / name, path / name)
        for name in ("bin", "templates", "skills"):
            shutil.copytree(WORKBENCH / name, path / name)

    def git(self, *args, project=None):
        return subprocess.run(["git", "-C", project or self.project, *args], check=True,
                              env=self.env | {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"},
                              capture_output=True, text=True, timeout=30).stdout

    def install(self, *args, code=0, source=None, project=None):
        prefix = [str((source or self.source) / "install"), "--project", str(project or self.project)]
        result = subprocess.run([*prefix, *args], cwd=self.folder, env=self.env, capture_output=True,
                                text=True, timeout=30)
        self.assertEqual(result.returncode, code, (result.stdout, result.stderr))
        return result.stdout, result.stderr

    def assert_check(self, source=None, project=None):
        self.assertEqual(self.install("--check", source=source, project=project), ("", ""))

    def assert_links(self, source=None, project=None):
        for relpath in LINKS:
            link = (project or self.project) / relpath
            self.assertFalse(os.path.isabs(os.readlink(link)))
            self.assertEqual(link.resolve(), (source or self.source) / "skills" / link.name)

    def test_plain_shared_source_and_uninstall(self):
        agents = self.project / "AGENTS.md"
        claude = self.project / "CLAUDE.md"
        mine = b"# My notes\r\n\r\nThe first note.\r\n"
        agents.write_bytes(mine)
        claude.write_text("@other.md\n\n@AGENTS.md\n\nMy Claude notes.\n")
        self.source.chmod(0o555)
        self.addCleanup(self.source.chmod, 0o755)
        self.install("--standalone")
        self.assert_check()
        self.assert_links()
        self.assertTrue(agents.read_bytes().startswith(mine))
        self.assertIn("Parent rules: standalone", agents.read_text())
        self.assertIn("nothing to do: already installed", self.install()[0])
        other = self.folder / "Second project"
        other.mkdir()
        self.install("--standalone", project=other)
        self.assert_check(project=other)
        self.install("--uninstall")
        self.install("--uninstall")
        self.assertFalse((self.project / ANCHOR).is_symlink())
        self.assertEqual(agents.read_bytes(), mine)
        self.assertEqual(claude.read_text(), "@other.md\n\n@AGENTS.md\n\nMy Claude notes.\n")
        self.assert_links(project=other)
        self.assert_check(project=other)
        self.assertEqual(sorted(path.name for path in self.home.iterdir()), [".gitconfig"])

    def test_refresh_over_budget_stops_before_wiring(self):
        self.install("--standalone")
        agents = self.project / "AGENTS.md"
        original = agents.read_bytes()
        agents.write_bytes(original + b"x" * (32768 - len(original)))
        before = agents.read_bytes()
        link = self.project / LINKS[0]
        link.unlink()  # A pending step before the rules write must not be applied.
        with (self.source / "rules.md").open("a") as stream:
            stream.write("x\n")
        self.assertIn("over the budget", self.install(code=2)[1])
        self.assertEqual(agents.read_bytes(), before)
        self.assertFalse(link.is_symlink())
        self.install("--budget-bytes", "32770")
        self.assertEqual(agents.stat().st_size, 32770)
        self.assert_links()
        self.assert_check()

    def test_tracked_preview_and_refresh_use_the_tightest_chain(self):
        self.git("init", "-q")
        agents = self.project / "AGENTS.md"
        agents.write_text("Context root: . · standard: .agents/context-workbench/standard.md · version v0.4.0\n")
        self.install("--standalone")
        self.git("add", "AGENTS.md")
        before = agents.read_bytes()
        with (self.source / "project-rules.md").open("a") as stream:
            stream.write("λ\n")
        refresh = len(before) + 3
        child = self.project / "child"
        for directory, name, size in (
            ("child", "AGENTS.md", 50000), ("child", "AGENTS.override.md", 50),
            ("child/grandchild", "AGENTS.md", 101), ("sibling", "AGENTS.md", 150),
            ("nested/.git", "unused", 0), ("nested", "AGENTS.md", 50000),
            (".workbench-tmp", "AGENTS.md", 50000), (PERSONAL_RECORDS, "AGENTS.md", 50000),
        ):
            folder = self.project / directory
            folder.mkdir(parents=True, exist_ok=True)
            (folder / name).write_bytes(b"x" * size)
        too_small = ("--budget-bytes", str(refresh + 150))
        out, err = self.install("--check-upgrade", *too_small, code=1)
        self.assertEqual(err, "")
        self.assertIn(f"Limiting directory: {child / 'grandchild'}", out)
        self.assertIn(f"Refresh: {refresh} bytes, {refresh + 151} together, 1 over the budget", out)
        # A paused upgrade can leave the checkout ahead of the tracked
        # rules. The preview and the wiring check must leave them intact.
        self.assertIn("tracked Workbench block", self.install("--check", code=1)[0])
        self.assertEqual(agents.read_bytes(), before)
        self.assertIn("tracked Workbench block", self.install(code=2)[1])
        self.assertIn("over the budget", self.install("--update-rules", *too_small, code=2)[1])
        self.assertEqual(agents.read_bytes(), before)
        self.install("--update-rules", "--budget-bytes", str(refresh + 151))
        self.assertEqual(agents.stat().st_size, refresh)
        self.assert_check()

    def test_preview_of_plain_rules_counts_actual_line_endings(self):
        agents = self.project / "AGENTS.md"
        first = f"Context root: {self.project} · standard: .agents/context-workbench/standard.md"
        agents.write_bytes((first + "\r\n\r\nA lone carriage return\rhere.\r\n").encode())
        self.install("--standalone")
        before = agents.read_bytes()
        self.assertEqual(before.count(b"\r\n"), before.count(b"\n"))
        with (self.source / "rules.md").open("a") as stream:
            stream.write("x\n")
        for pointer in (b"See context/details.md\n", b"See context/details.md\r\n"):
            agents.write_bytes(before + pointer)
            original = agents.read_bytes()
            out, _ = self.install("--check-upgrade")
            self.assertEqual(agents.read_bytes(), original)
            self.install()
            refreshed = agents.read_bytes()
            self.assertIn(f"Refresh: {len(refreshed)} bytes", out)
            if pointer.endswith(b"\r\n"):
                self.assertEqual(len(refreshed), len(original) + 3)
            else:
                self.assertLess(len(refreshed), len(original))
            preview = self.install("--check-upgrade", "--budget-bytes", str(len(refreshed)), code=1)[0]
            self.assertIn("Guidance:", preview)
            self.assertIn("over the budget", preview)
            self.assertEqual(agents.read_bytes(), refreshed)

    def test_empty_override_does_not_hide_refresh_overflow(self):
        self.git("init", "-q")
        agents = self.project / "AGENTS.md"
        agents.write_text("Context root: . · standard: .agents/context-workbench/standard.md\n")
        self.install("--standalone")
        before = agents.read_bytes()
        with (self.source / "rules.md").open("a") as stream:
            stream.write("x\n")
        pending = self.project / LINKS[0]
        pending.unlink()
        child = self.project / "child"
        child.mkdir()
        (child / "AGENTS.override.md").touch()
        instructions = child / "AGENTS.md"
        instructions.write_bytes(b"x" * (32768 - len(before) - 1))
        self.assertIn("32769 together, 1 over", self.install("--check-upgrade", code=1)[0])
        self.assertIn("over the budget", self.install(code=2)[1])
        self.assertEqual(agents.read_bytes(), before)
        self.assertFalse(pending.is_symlink())
        instructions.write_bytes(instructions.read_bytes()[:-1])
        self.assertIn(f"Refresh: {len(before) + 2} bytes, 32768 together", self.install("--check-upgrade", code=1)[0])
        self.install()
        self.assert_links()
        self.assertEqual(agents.stat().st_size + instructions.stat().st_size, 32768)
        instructions.unlink()
        instructions.symlink_to("../AGENTS.md")
        self.assertIn("symlink", self.install("--check-upgrade", code=2)[1])

    def test_lowercase_refresh_at_the_limit(self):
        self.git("init", "-q")
        agents = self.project / "AGENTS.md"
        agents.write_text("Context root: . · standard: .agents/context-workbench/standard.md\n")
        self.install("--standalone")
        child = self.project / "child"
        child.mkdir()
        for name in ("AGENTS.md", "AGENTS.override.md"):
            before = agents.read_bytes()
            with (self.source / "rules.md").open("a") as stream:
                stream.write("x\n")
            instructions = child / name.lower()
            instructions.write_bytes(b"x" * (32769 - len(before) - 2))
            if (child / name).exists():
                self.assertIn("32769 together, 1 over", self.install("--check-upgrade", code=1)[0])
                self.assertIn("over the budget", self.install(code=2)[1])
                self.assertEqual(agents.read_bytes(), before)
                instructions.write_bytes(instructions.read_bytes()[:-1])
                self.assertIn("32768 together", self.install("--check-upgrade", code=1)[0])
            else:
                self.assertIn("up to 32768 for AGENTS.md", self.install("--check-upgrade")[0])
            self.install()
            self.assertEqual(agents.stat().st_size, len(before) + 2)
            instructions.unlink()

    def test_preview_preserves_scope_and_placement_checks(self):
        self.install("--standalone")
        self.assertIn("second root", self.install("--check-upgrade", str(self.home), code=2)[1])
        self.assertIn("--update-rules", self.install("--check-upgrade", "--update-rules", code=2)[1])
        self.assertIn("placement", self.install("--check-upgrade", "--standalone", code=2)[1])
        agents = self.project / "AGENTS.md"
        agents.write_text(agents.read_text().replace(str(self.project), str(self.home)))
        self.assertIn("location or parent rules unconfirmed", self.install("--check-upgrade", code=2)[1])
        agents.unlink()
        agents.symlink_to(self.home / ".gitconfig")
        self.assertIn("symlink", self.install("--check-upgrade", code=2)[1])

    def test_missing_and_moved_plain_confirmation(self):
        local = self.project / "Tools" / "Shared Workbench"
        self.copy_source(local)
        rules = self.project / "Parent rules.md"
        rules.write_text("# Applicable rules\n")
        self.assertIn("unconfirmed", self.install(code=2, source=local)[1])
        self.assertFalse((self.project / "AGENTS.md").exists())
        self.install("--parent-rules", rules.name, source=local)
        self.assert_check(source=local)
        self.assertEqual((self.project / "CLAUDE.md").read_bytes(), (local / "templates/root-CLAUDE.md").read_bytes())
        self.assertTrue((self.project / ANCHOR).is_symlink())
        moved = self.folder / "Moved project"
        self.project.rename(moved)
        moved_source = moved / local.relative_to(self.project)
        self.assert_links(source=moved_source, project=moved)
        self.assertIn("unconfirmed", self.install("--check", source=moved_source, project=moved, code=2)[1])
        self.install("--parent-rules", rules.name, source=moved_source, project=moved)
        self.assert_check(source=moved_source, project=moved)

    def test_git_setup_privacy_tracked_block_update_and_removal(self):
        self.git("init", "-q")
        (self.project / ".gitignore").write_text("/cache/\n")
        roles = self.source / "skills/workbench-roles"
        links = [self.project / link.parent / roles.name for link in LINKS]
        previous = self.folder / "new roles"
        roles.rename(previous)
        rules = self.source / "rules.md"
        current = rules.read_bytes()
        rules.write_text("# Previous rules\n")
        agent_file = self.project / "AGENTS.md"
        mine = b"# Project rules\nKeep the fit paused.\n"
        agent_file.write_bytes(mine)
        self.install("--standalone")
        self.assert_check()
        self.assert_links()
        self.assertIn(str(self.project), (self.project / RECORD).read_text())
        self.assertNotIn(str(self.project), (self.project / "AGENTS.md").read_text())
        self.assertEqual(self.git("ls-files", "--others", "--exclude-standard").splitlines(),
                         [".gitignore", "AGENTS.md", "CLAUDE.md"])
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md")
        self.git("commit", "-qm", "portable wiring")
        before = agent_file.read_bytes()
        ignore_before = (self.project / ".gitignore").read_bytes()
        self.assertFalse(any(os.path.lexists(link) for link in links))
        previous.rename(roles)
        rules.write_bytes(current)
        self.assertIn("tracked Workbench block", self.install("--check", code=1)[0])
        self.assertIn("tracked Workbench block", self.install(code=2)[1])
        self.assertEqual(agent_file.read_bytes(), before)
        self.assertEqual((self.project / ".gitignore").read_bytes(), ignore_before)
        self.assertFalse(any(os.path.lexists(link) for link in links))
        self.install("--update-rules")
        self.assert_check()
        for link in links:
            self.assertFalse(os.path.isabs(os.readlink(link)))
            self.assertEqual(link.resolve(), roles)
            self.git("check-ignore", "-q", str(link.relative_to(self.project)))
            for name in ("SKILL", "plan", "lead", "coord", "impl", "review"):
                self.assertTrue((link / f"{name}.md").read_text().strip())
        agents = agent_file.read_bytes()
        self.assertTrue(agents.startswith(mine))
        self.assertNotIn(b"# Previous rules", agents)
        self.assertIn(current.replace(b"~/.agents/context-workbench/", b".agents/context-workbench/"), agents)
        self.assertNotIn(str(self.project).encode(), agents)
        self.assertIn("Parent rules: standalone", (self.project / RECORD).read_text())
        claude = (self.project / "CLAUDE.md").read_bytes()
        ignore = (self.project / ".gitignore").read_bytes()
        self.assertTrue(ignore.startswith(ignore_before))
        self.assertIn("repository's review process", self.install("--uninstall")[0])
        self.assertIn("nothing to remove", self.install("--uninstall")[0])
        self.assertFalse(any(os.path.lexists(link) for link in links))
        self.assertFalse((self.project / RECORD).exists())
        self.assertFalse((self.project / ANCHOR).is_symlink())
        self.assertTrue(all(not (self.project / link).is_symlink() for link in LINKS))
        self.assertEqual((self.project / "AGENTS.md").read_bytes(), agents)
        self.assertEqual((self.project / ".gitignore").read_bytes(), ignore)
        self.assertEqual((self.project / "CLAUDE.md").read_bytes(), claude)

    def test_git_uninstall_removes_untracked_rules_block(self):
        self.git("init", "-q")
        agents = self.project / "AGENTS.md"
        claude = self.project / "CLAUDE.md"
        notes = b"# Keep these instructions\r\n\r\nProject rules.\r\n"
        agents.write_bytes(notes)
        claude.write_text("@AGENTS.md\n\nClaude-only notes.\n")
        self.install("--standalone")
        self.assertNotEqual(agents.read_bytes(), notes)
        self.install("--uninstall")
        self.assertIn("nothing to remove", self.install("--uninstall")[0])
        self.assertEqual(agents.read_bytes(), notes)
        self.assertEqual(claude.read_text(), "@AGENTS.md\n\nClaude-only notes.\n")
        self.assertFalse((self.project / RECORD).exists())
        self.assertTrue(all(not (self.project / link).is_symlink() for link in LINKS))

    def test_git_copy_and_linked_worktree_require_confirmation(self):
        self.git("init", "-q")
        self.install("--standalone")
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md")
        self.git("commit", "-qm", "portable wiring")
        clone = self.folder / "Fresh clone"
        self.git("clone", "-q", str(self.project), str(clone))
        self.assertIn("unconfirmed", self.install(code=2, project=clone)[1])
        parent_rules = clone / "Parent rules.md"
        parent_rules.write_text("# Different enclosing rules\n")
        self.install("--parent-rules", parent_rules.name, project=clone)
        self.assert_check(project=clone)
        linked = self.folder / "Linked worktree"
        self.git("worktree", "add", "-qb", "linked", str(linked))
        self.assertIn("outside the permitted directories", self.install("--standalone", code=2, project=linked)[1])
        self.assertIn("unconfirmed", self.install("--within", str(self.project), code=2, project=linked)[1])
        self.install("--standalone", "--within", str(self.project), project=linked)
        self.assertEqual(self.install("--check", "--within", str(self.project), project=linked), ("", ""))
        self.assert_check()

    def test_git_custom_source_must_already_be_ignored(self):
        self.git("init", "-q")
        local = self.project / "private software"
        self.copy_source(local)
        self.assertIn("must already be ignored", self.install("--standalone", source=local, code=2)[1])
        self.assertFalse((self.project / ".gitignore").exists())
        (self.project / ".git/info/exclude").write_text("/private software/\n")
        self.install("--standalone", source=local)
        self.assert_check(source=local)
        self.assertNotIn(local.name, (self.project / ".gitignore").read_text())
        self.assertFalse(os.path.isabs(os.readlink(self.project / ANCHOR)))
        self.assert_links(source=local)

    def test_moved_git_project_reconfirms_and_retains_standard_checkout(self):
        self.git("init", "-q")
        local = self.project / ANCHOR
        self.copy_source(local)
        self.install("--standalone", source=local)
        self.assert_check(source=local)
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md")
        self.git("commit", "-qm", "portable wiring")
        moved = self.folder / "Moved Git project"
        self.project.rename(moved)
        moved_source = moved / ANCHOR
        self.assert_links(source=moved_source, project=moved)
        self.assertIn("unconfirmed", self.install("--check", code=2, source=moved_source, project=moved)[1])
        self.install("--standalone", source=moved_source, project=moved)
        self.assert_check(source=moved_source, project=moved)
        self.install("--uninstall", source=moved_source, project=moved)
        self.assertTrue((moved_source / "install").is_file())
        self.assertEqual(self.git("check-ignore", "-q", str(ANCHOR), project=moved), "")

    def test_git_alternates_must_be_absent_or_verifiably_empty(self):
        self.git("init", "-q")
        self.install("--standalone")
        self.assert_check()
        marker = self.project / ".git/objects/info/alternates"
        marker.touch()
        self.assert_check()
        marker.chmod(0)
        if not os.access(marker, os.R_OK):
            self.assertIn("cannot verify empty Git alternates", self.install("--check", code=2)[1])
        marker.chmod(0o600)

        for contents in (b"\n", b"another-store\n"):
            with self.subTest(contents=contents):
                marker.write_bytes(contents)
                self.assertIn("alternate object stores", self.install("--check", code=2)[1])
                self.assertEqual(marker.read_bytes(), contents)
        marker.unlink()
        marker.symlink_to(self.project / "other-file")
        self.assertIn("symlink", self.install("--check", code=2)[1])
        marker.unlink()
        marker.mkdir()
        self.assertIn("alternate object stores", self.install("--check", code=2)[1])
        marker.rmdir()
        os.mkfifo(marker)
        self.assertIn("alternate object stores", self.install("--check", code=2)[1])

    def test_preflight_conflicts_do_not_write(self):
        override = self.project / "AGENTS.override.md"
        override.write_text("# Override\n")
        self.assertIn("merge the required contents", self.install("--standalone", code=2)[1])
        self.assertEqual(list(self.project.iterdir()), [override])
        override.unlink()
        anchor = self.project / ANCHOR
        anchor.parent.mkdir()
        anchor.symlink_to(self.home)
        self.assertIn("conflicts with the checkout", self.install("--standalone", code=2)[1])
        self.assertFalse((self.project / "CLAUDE.md").exists())
        anchor.unlink()
        self.git("init", "-q")
        record = self.project / RECORD
        record.write_text("private record\n")
        self.git("add", str(RECORD))
        self.assertIn("tracked by Git", self.install("--standalone", code=2)[1])
        self.assertEqual(record.read_text(), "private record\n")
        self.assertFalse((self.project / ".gitignore").exists())

    def test_symlinked_client_directory_is_rejected(self):
        (self.project / ".claude").symlink_to(self.home, target_is_directory=True)
        self.assertIn("symlink in a scoped path", self.install("--standalone", code=2)[1])
        self.assertFalse((self.project / ANCHOR).exists())
        self.assertEqual(sorted(path.name for path in self.home.iterdir()), [".gitconfig"])

    def test_shared_software_symlink_does_not_grant_access(self):
        skill = self.source / "skills/workbench-setup/SKILL.md"
        skill.unlink()
        skill.symlink_to(self.home / ".gitconfig")
        self.assertIn("symlink in a scoped path", self.install("--standalone", code=2)[1])
        self.assertFalse((self.project / ANCHOR).exists())

    def test_check_reports_missing_link_without_repairing(self):
        self.install("--standalone")
        link = self.project / LINKS[0]
        link.unlink()
        stdout, _ = self.install("--check", code=1)
        self.assertIn(str(link), stdout)
        self.assertFalse(link.is_symlink())
        self.install()
        self.assert_check()

    def personal_record(self, project=None):
        """The current account's private record in a disposable project."""
        return (project or self.project) / PERSONAL_RECORDS / str(os.geteuid())

    def assert_personal_choice(self, *paths, warning=False, project=None):
        """Check the effective JSON choice and keep diagnostics free of personal paths."""
        stdout, stderr = self.install("--show-personal-skills", project=project)
        self.assertEqual(json.loads(stdout), list(map(str, paths)))
        self.assertEqual(bool(stderr), warning, stderr)
        self.assertNotIn(str(self.personal_record(project)), stderr)
        self.assertNotIn("Synthetic personal", stderr)

    def test_personal_choice_lifecycle(self):
        first = self.folder / "Synthetic personal first"
        second = self.folder / "Synthetic personal second"
        for git_root in (False, True):
            with self.subTest(git_root=git_root):
                project = self.folder / ("Git project" if git_root else "Plain project")
                project.mkdir()
                if git_root:
                    self.git("init", "-q", project=project)
                self.install("--standalone", project=project)
                self.assert_personal_choice(project=project)
                record = self.personal_record(project)
                self.assertFalse(record.parent.exists())
                shared = [project / "AGENTS.md", project / "CLAUDE.md"]
                if git_root:
                    shared.extend((project / RECORD, project / ".gitignore"))
                original = [path.read_bytes() for path in shared]
                self.install("--personal-skill-dir", str(first), "--personal-skill-dir", str(second), project=project)
                self.assert_personal_choice(first, second, project=project)
                info = record.lstat()
                self.assertTrue(stat.S_ISREG(info.st_mode))
                self.assertEqual(info.st_uid, os.geteuid())
                self.assertEqual(info.st_mode & 0o077, 0)
                if git_root:
                    relative = str(record.relative_to(project))
                    self.git("check-ignore", "-q", relative, project=project)
                    self.assertEqual(self.git("ls-files", "--", relative, project=project), "")
                other = record.with_name(str(os.geteuid() + 1))
                other.write_text("synthetic second account's private file\n")
                other.chmod(0o600)

                self.install("--personal-skill-dir", str(second), project=project)
                self.assert_personal_choice(second, project=project)
                self.install(project=project)
                self.assert_check(project=project)
                self.assert_personal_choice(second, project=project)
                self.install("--no-personal-skills", project=project)
                self.assertFalse(record.exists())
                self.assert_personal_choice(project=project)
                self.assertEqual([path.read_bytes() for path in shared], original)
                self.assertEqual(other.read_text(), "synthetic second account's private file\n")

                self.install("--personal-skill-dir", str(first), project=project)
                self.install("--uninstall", project=project)
                self.assertFalse(record.exists())
                self.assertEqual(other.read_text(), "synthetic second account's private file\n")
                if git_root:
                    self.git("check-ignore", "-q", str(other.relative_to(project)), project=project)
                self.install("--standalone", project=project)
                self.assert_personal_choice(project=project)

    def test_personal_choice_requires_wiring_and_absolute_paths(self):
        selected = self.folder / "Synthetic personal missing"
        self.assert_personal_choice(warning=True)
        self.install("--personal-skill-dir", str(selected), code=2)
        self.assertFalse((self.project / "AGENTS.md").exists())
        self.install("--standalone")
        self.install("--personal-skill-dir", "relative skills", code=2)
        self.assert_personal_choice()
        self.assertFalse(self.personal_record().exists())

    def test_unsafe_personal_records_default_to_project_only(self):
        self.install("--standalone")
        selected = self.folder / "Synthetic personal missing"
        self.install("--personal-skill-dir", str(selected))
        record = self.personal_record()
        older = record.read_bytes()
        record.chmod(0o644)
        self.assert_personal_choice(warning=True)
        for action in ("--no-personal-skills", "--uninstall"):
            self.install(action, code=2)
            self.assertEqual(record.read_bytes(), older)
            self.assert_links()
        record.chmod(0o600)
        record.write_text(f"obsolete or malformed record with {selected}\n")
        self.assert_personal_choice(warning=True)
        self.install("--no-personal-skills", code=2)
        self.assertTrue(record.read_text().startswith("obsolete or malformed"))
        elsewhere = self.folder / "Copied record"
        elsewhere.write_bytes(older)
        elsewhere.chmod(0o600)
        record.unlink()
        record.symlink_to(elsewhere)
        self.assert_personal_choice(warning=True)
        record.unlink()
        elsewhere.rename(record.with_name(str(os.geteuid() + 1)))
        self.assert_personal_choice()

    @unittest.skipUnless(sys.platform == "darwin", "macOS extended file permissions")
    def test_macos_extended_file_permissions_disable_personal_skills(self):
        self.install("--standalone")
        selected = self.folder / "Synthetic personal selection"
        self.install("--personal-skill-dir", str(selected))
        record = self.personal_record()
        subprocess.run(["/bin/chmod", "+a", "everyone allow read", record], check=True)
        self.assert_personal_choice(warning=True)
        subprocess.run(["/bin/chmod", "-N", record], check=True)
        self.assert_personal_choice(selected)

    def test_personal_choice_does_not_follow_project_copies(self):
        selected = self.folder / "Synthetic personal selection"
        self.install("--standalone")
        self.install("--personal-skill-dir", str(selected))
        record = self.personal_record()
        moved = self.folder / "Moved project"
        self.project.rename(moved)
        self.install("--standalone", project=moved)
        self.assert_personal_choice(warning=True, project=moved)

        # The old path is available again, but a new directory has a different identity.
        self.project.mkdir()
        self.install("--standalone")
        record.parent.mkdir(exist_ok=True)
        shutil.copy2(self.personal_record(moved), record)
        self.assert_personal_choice(warning=True)

        self.install("--personal-skill-dir", str(selected), project=moved)
        self.assert_personal_choice(selected, project=moved)
        self.assert_personal_choice(warning=True)

    def test_git_personal_choice_must_be_ignored_and_untracked(self):
        self.git("init", "-q")
        selected = self.folder / "Synthetic personal selection"
        self.install("--standalone")
        self.install("--personal-skill-dir", str(selected))
        record = self.personal_record()
        private_bytes = record.read_bytes()
        relative = str(record.relative_to(self.project))
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md")
        self.git("commit", "-qm", "portable wiring")
        clone = self.folder / "Fresh Git clone"
        self.git("clone", "-q", str(self.project), str(clone))
        self.assertFalse(self.personal_record(clone).exists())
        self.install("--standalone", project=clone)
        self.assert_personal_choice(project=clone)

        self.git("add", "-f", "--", relative)
        self.assert_personal_choice(warning=True)
        for action in ((), ("--uninstall",)):
            _, message = self.install(*action, code=2)
            self.assertIn("tracked by Git", message)
            self.assertNotIn(relative, message)
        self.assert_links()
        self.git("rm", "--cached", "--", relative)
        self.assert_personal_choice(selected)
        with (self.project / ".gitignore").open("a") as ignore:
            ignore.write(f"\n!/{PERSONAL_RECORDS}/\n!/{relative}\n")
        self.assertIn(relative, self.git("ls-files", "--others", "--exclude-standard", "--", relative))
        self.assert_personal_choice(warning=True)
        self.assertEqual(record.read_bytes(), private_bytes)

    def test_refresh_adds_ignore_protection_to_an_older_installation(self):
        self.git("init", "-q")
        self.install("--standalone")
        # Recreate the older install's ignore block, which predated optional personal settings.
        ignore = self.project / ".gitignore"
        lines = ignore.read_text().splitlines(keepends=True)
        ignore.write_text("".join(line for line in lines if str(PERSONAL_RECORDS) not in line))
        selected = self.folder / "Synthetic personal selection"
        self.assert_personal_choice()
        self.install("--personal-skill-dir", str(selected), code=2)
        self.assertFalse(self.personal_record().exists())
        self.install()
        self.install("--personal-skill-dir", str(selected))
        self.assert_personal_choice(selected)
        self.install("--no-personal-skills")
        self.assert_personal_choice()

    def test_project_commands_do_not_probe_selected_directory(self):
        selected = self.folder / "Synthetic personal directory"
        selected.mkdir()
        (selected / "SKILL.md").write_text("A readable fixture outside project scope.\n")
        source = self.project / ANCHOR
        self.copy_source(source)
        trace = self.folder / "Python filesystem trace"
        guard = self.folder / "guard.py"
        guard.write_text("""\
import builtins
from functools import partial
import io
import os
import runpy
import sys

trace, selected, script, *arguments = sys.argv[1:]
private_records = os.environ.get("TRACE_PRIVATE_RECORDS")
opened_paths = {}

def log(message):
    with original_open(trace, "a") as output:
        print(message, file=output)

def guarded(module, operation):
    def checked(path=".", *args, **kwargs):
        absolute = None
        if isinstance(path, int):
            absolute = opened_paths.get(path)
        elif path is not None:
            base = opened_paths.get(kwargs.get("dir_fd"), os.getcwd())
            absolute = os.path.abspath(os.path.join(base, os.fsdecode(path)))
        if absolute is not None:
            if os.path.commonpath((absolute, selected)) == selected:
                log(f"access {operation.__name__} {absolute}")
                raise SystemExit("selected directory accessed")
            if (private_records and operation.__name__ in ("open", "listdir", "scandir")
                    and os.path.commonpath((absolute, private_records)) == private_records):
                log(f"access {operation.__name__} {absolute}")
                raise SystemExit("private records accessed")
        result = operation(path, *args, **kwargs)
        if module is os and operation.__name__ == "open" and absolute is not None:
            opened_paths[result] = absolute
        return result
    # Python 3.9 and 3.10 store os functions on a pathlib class. Keep this unbound.
    return partial(checked)

def close(fd):
    opened_paths.pop(fd, None)
    original_close(fd)

original_open = builtins.open
original_close = os.close
os.close = close
log(f"script {os.path.basename(script)}")
for index, argument in enumerate(arguments):
    if (argument == f"--within={selected}"
            or (argument == "--within" and arguments[index + 1:index + 2] == [selected])):
        log("scope widened to the selected directory")
for module, operations in ((builtins, ("open",)), (io, ("open",)),
                           (os, ("open", "stat", "lstat", "access", "readlink", "listdir", "scandir"))):
    for name in operations:
        setattr(module, name, guarded(module, getattr(module, name)))
sys.argv = [script, *arguments]
runpy.run_path(script, run_name="__main__")
""")
        # Use the scripts' usual env shebang so nested Python commands are traced as well.
        shim = self.folder / "python3"
        prefix = shlex.join([sys.executable, "-IB", str(guard), str(trace), str(selected)])
        shim.write_text(f'#!/bin/sh\nshift\nexec {prefix} "$@"\n')
        shim.chmod(0o700)
        env = self.env | {"PATH": os.pathsep.join((str(self.folder), self.env["PATH"]))}

        def command(program, *args, code=0, scripts=None, guard_records=False):
            trace.write_text("")
            command_env = env | {"TRACE_PRIVATE_RECORDS": str(self.project / PERSONAL_RECORDS)} if guard_records else env
            proc = subprocess.run([program, *args], cwd=self.project, env=command_env, text=True,
                                  capture_output=True, timeout=30)
            self.assertEqual(proc.returncode, code, (proc.stdout, proc.stderr, trace.read_text()))
            if scripts is not None:
                self.assertEqual(trace.read_text().splitlines(), [f"script {name}" for name in scripts])
                self.assertEqual(proc.stderr, "")
            return proc.stdout

        control = self.folder / "trace-control"
        control.write_text("""\
#!/usr/bin/env -S python3 -IB
import os
from pathlib import Path
import sys

parent = Path(sys.argv[1]).parent
fd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY)
try:
    os.stat(Path(sys.argv[1]).name, dir_fd=fd)
finally:
    os.close(fd)
""")
        control.chmod(0o700)
        command(control, selected, code=1)
        self.assertIn("access stat", trace.read_text())

        installer = source / "install"
        project_options = ("--project", self.project)
        scope = ("--within", self.project)
        for args in (("--standalone",), ("--personal-skill-dir", selected), (), ("--check",)):
            output = command(installer, *project_options, *args, scripts=["install"], guard_records=args == ("--check",))
            self.assertNotIn(str(selected), output)
        choice = command(installer, *project_options, "--show-personal-skills", scripts=["install"])
        self.assertEqual(json.loads(choice), [str(selected)])

        output = command(source / "bin/context-init", *scope, self.project, scripts=["context-init"], guard_records=True)
        self.assertNotIn(str(selected), output)
        agents = self.project / "AGENTS.md"
        self.assertIn("Fresh setup:", output)
        first, rest = agents.read_text().split("\n", 1)
        self.assertTrue(first.endswith(".agents/context-workbench/standard.md"))
        release = output.split("upgrade target ")[1].split(")")[0]
        agents.write_text(f"{first} · verified {release}\n{rest}")
        lint = source / "bin/context-lint"
        self.assertEqual(command(lint, "--audit", *scope, scripts=["context-lint"], guard_records=True), "")
        self.assertEqual(command(lint, "--audit", *scope, self.project / PERSONAL_RECORDS, self.personal_record(),
                                 scripts=["context-lint"], guard_records=True), "")
        output = command(source / "bin/context-audit", *scope, self.project,
                         scripts=["context-audit", "context-root", "context-lint", "install"], guard_records=True)
        self.assertNotIn(str(selected), output)

    def test_repository_config_includes_are_unavailable(self):
        self.git("init", "-q")
        self.git("config", "--local", "include.path", str(self.home / ".gitconfig"))
        self.assertIn("Git config includes are unavailable", self.install("--standalone", code=2)[1])
        self.assertFalse((self.project / ANCHOR).exists())

    def test_personal_checkout_uses_compatibility_link(self):
        # These personal commands use only the disposable home.
        (self.home / ".gitconfig").unlink()
        for name in ("CODEX_HOME", "CLAUDE_CONFIG_DIR"):
            del self.env[name]
        for name in (".agents", ".codex", ".claude"):
            (self.home / name).mkdir()
        anchor = self.home / ANCHOR
        anchor.symlink_to(self.source, target_is_directory=True)
        self.git("init", "-q", project=self.source)
        self.git("add", ".", project=self.source)
        self.git("commit", "-qm", "Workbench source", project=self.source)

        def personal(*args):
            return subprocess.run([self.source / "install", *args], cwd=self.folder, env=self.env, check=True,
                                  capture_output=True, text=True, timeout=30)

        personal()
        self.assertEqual(personal("--check").stdout, "")
        self.assertTrue((self.home / LINKS[0]).is_symlink())
        self.assertIn("@~/.agents/context-workbench/rules.md", (self.home / ".claude/CLAUDE.md").read_text())
        personal("--uninstall")
        self.assertTrue(anchor.is_symlink())
        self.assertTrue(self.source.is_dir())


if __name__ == "__main__":
    unittest.main()
