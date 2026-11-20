"""Project-local install, check and removal in disposable projects."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


WORKBENCH = Path(__file__).resolve().parents[1]
ANCHOR = Path(".agents/context-workbench")
RECORD = Path(".agents/context-workbench-local.md")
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
        for name in ("install", "rules.md", "project-rules.md"):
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
        self.install("--standalone")
        self.assert_check()
        self.assert_links()
        self.assertIn(str(self.project), (self.project / RECORD).read_text())
        self.assertNotIn(str(self.project), (self.project / "AGENTS.md").read_text())
        self.assertEqual(self.git("ls-files", "--others", "--exclude-standard").splitlines(),
                         [".gitignore", "AGENTS.md", "CLAUDE.md"])
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md")
        self.git("commit", "-qm", "portable wiring")
        before = (self.project / "AGENTS.md").read_bytes()
        with (self.source / "rules.md").open("a") as stream:
            stream.write("\nA distinguishable rules update.\n")
        self.assertIn("tracked Workbench block", self.install("--check", code=1)[0])
        self.assertIn("tracked Workbench block", self.install(code=2)[1])
        self.assertEqual((self.project / "AGENTS.md").read_bytes(), before)
        self.install("--update-rules")
        self.assert_check()
        agents = (self.project / "AGENTS.md").read_bytes()
        claude = (self.project / "CLAUDE.md").read_bytes()
        ignore = (self.project / ".gitignore").read_bytes()
        self.assertIn("repository's review process", self.install("--uninstall")[0])
        self.assertIn("nothing to remove", self.install("--uninstall")[0])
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
