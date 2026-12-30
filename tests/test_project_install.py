"""Project-local install, check and removal in disposable projects."""
import hashlib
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

    def paired(self, first, *, project=None, policy="", rules="", nl="\n"):
        """A v0.5 pair, never an inline conversion by the incoming installer."""
        from test_upgrades import V05_BLOCK, V05_PREFIX
        from workbench_scope import project_block
        root = project or self.project
        agents = root / "AGENTS.md"
        if rules:
            agents.write_bytes(rules.encode())
        self.install("--standalone", "--update-rules", project=root)
        body = root / "WORKBENCH.md"
        old = body.read_text().replace(project_block(self.source), V05_BLOCK)
        if not policy:
            policy = V05_PREFIX.partition("\n")[2].strip()
        prefix = first + "\n\n" + policy.rstrip("\n") + "\n\n"
        body.write_bytes((prefix + old).replace("\n", nl).encode())
        (root / "context").mkdir(exist_ok=True)
        (root / "context/README.md").write_text("---\nstatus: active\n---\n")
        return agents, body

    def test_first_setup_previews_all_three_files_privately(self):
        for git in (False, True):
            root = self.project / ("tracked" if git else "plain")
            root.mkdir()
            if git:
                self.git("init", "-q", project=root)
            agents, claude, body = [root / name for name in ("AGENTS.md", "CLAUDE.md", "WORKBENCH.md")]
            owners = b"# Owner\r\nKeep this rule private.\r\n"
            agents.write_bytes(owners)
            claude.write_bytes(b"Notes \x1b[2J")
            parent = root / "private-placement-name"
            parent.write_text("# Parent policy\n")
            if git:
                self.git("add", "AGENTS.md", "CLAUDE.md", project=root)
            flags = ("--parent-rules", parent.name)
            summary, _ = self.install(*flags, "--check-upgrade", project=root)
            private, _ = self.install(*flags, "--check-upgrade", "--diff", project=root)
            self.assertNotIn("Keep this rule", summary + private)
            self.assertNotIn("Notes", summary)
            self.assertNotIn(parent.name, summary + private)
            self.assertNotIn("\x1b", private)
            self.assertIn(r"-'Notes \x1b[2J'", private)
            self.assertFalse(body.exists())
            self.assertFalse((root / ".agents").exists())
            self.assertFalse((root / ".gitignore").exists())
            self.assertEqual(agents.read_bytes(), owners)
            self.assertEqual(claude.read_bytes(), b"Notes \x1b[2J")
            self.install(*flags, "--update-rules", project=root)
            for path in (agents, body, claude):
                self.assertIn(f"+++ proposed/{path.name}", private)
                self.assertIn(hashlib.sha256(path.read_bytes()).hexdigest(), private)
            self.assertTrue(agents.read_bytes().endswith(owners))
            self.assertEqual(claude.read_bytes(), b"Notes \x1b[2J\n\n@AGENTS.md\n")
            self.assert_check(project=root)
            self.assertIn("placement", self.install(*flags, "--check-upgrade", "--diff",
                                                     project=root, code=2)[1])

    def test_unrecognized_project_block_stops_writes_and_settings(self):
        self.install("--standalone")
        body = self.project / "WORKBENCH.md"
        changed = body.read_bytes().replace(b"## Choosing", b"owner rule \x1b\n## Choosing", 1)
        self.assertNotEqual(body.read_bytes(), changed)
        body.write_bytes(changed)
        pending = self.project / LINKS[0]
        pending.unlink()
        (self.project / "CLAUDE.md").unlink()
        for args in ((), ("--update-rules",), ("--uninstall",), ("--roots-file", "none"),
                     ("--personal-skill-dir", str(self.folder))):
            self.assertIn("edited", self.install(*args, code=2)[1])
        summary = self.install("--check-upgrade", code=1)[0]
        private = self.install("--check-upgrade", "--diff", code=1)[0]
        self.assertIn("--diff", summary)
        self.assertNotIn("owner rule", summary)
        self.assertIn(r"-'owner rule \x1b\n'", private)
        self.assertNotIn("\x1b", private)
        self.assertNotIn("Parent rules: standalone", private)
        self.assertEqual(body.read_bytes(), changed)
        self.assertFalse(pending.is_symlink())
        self.assertTrue((self.project / LINKS[1]).is_symlink())
        self.assertFalse((self.project / "CLAUDE.md").exists())
        self.assertFalse((self.project / PERSONAL_RECORDS).exists())
        self.assertFalse((self.project / ".agents/workbench-roots-settings").exists())

    def test_retry_first_setup_with_only_its_source_link(self):
        self.git("init", "-q")
        agents = self.project / "AGENTS.md"
        original = b"# Local rules\r\nPreserve this file.\r\n"
        agents.write_bytes(original)
        runner = """
import os, runpy, sys
from unittest.mock import patch
symlink = os.symlink
def interrupt(target, path):
    symlink(target, path)
    raise OSError("simulated interruption after source link")
sys.argv = sys.argv[1:]
with patch.object(os, "symlink", interrupt):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""
        args = [self.source / "install", "--project", self.project, "--standalone"]
        result = subprocess.run([sys.executable, "-IB", "-c", runner, *args], cwd=self.folder,
                                env=self.env, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 2, result)
        self.assertIn("simulated interruption after source link", result.stderr)
        self.assertEqual((self.project / ANCHOR).resolve(), self.source)
        self.assertEqual(agents.read_bytes(), original)
        self.assertFalse((self.project / "WORKBENCH.md").exists())
        self.assertFalse((self.project / RECORD).exists())
        self.install(code=2)
        self.install("--uninstall", code=2)
        self.assertEqual(agents.read_bytes(), original)
        self.install("--standalone", "--check-upgrade", "--diff")
        self.assertEqual(agents.read_bytes(), original)
        self.install("--standalone")
        self.assert_check()
        self.assert_links()
        self.assertTrue(agents.read_bytes().endswith(original))

        # A different branch can drop the pair but leave local placement.
        record = self.project / RECORD
        saved = record.read_bytes()
        agents.write_bytes(original)
        body = self.project / "WORKBENCH.md"
        body.unlink()
        for options, code in ((("--standalone",), 2), (("--check-upgrade", "--diff"), 1)):
            out, err = self.install(*options, code=code)
            self.assertIn("Restore both files", out + err)
            self.assertEqual(record.read_bytes(), saved)
            self.assertEqual(agents.read_bytes(), original)
            self.assertFalse(body.exists())
            self.assert_links()

    def test_project_change_after_preview_and_during_refresh(self):
        _, body = self.paired(f"Context root: {self.project} · standard: .agents/context-workbench/standard.md")
        original = body.read_bytes()
        preview = self.install("--check-upgrade", "--diff")[0]
        self.assertIn("+++ proposed/WORKBENCH.md", preview)
        competing = original.replace(b"## Choosing", b"My new rule\n## Choosing", 1)
        body.write_bytes(competing)
        self.install("--update-rules", code=2)
        self.assertEqual(body.read_bytes(), competing)

        body.write_bytes(original)
        body.chmod(0o640)
        runner = """
import os, runpy, sys
from pathlib import Path
from unittest.mock import patch
chmod = os.chmod
path = Path(sys.argv[3], "WORKBENCH.md")
def edit_during_write(temp, mode):
    chmod(temp, mode)
    if Path(temp).name.startswith(".install-"):
        with path.open("ab") as stream:
            stream.write(b"Later edits\\n")
sys.argv = sys.argv[1:]
with patch.object(os, "chmod", edit_during_write):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""
        result = subprocess.run([sys.executable, "-IB", "-c", runner, str(self.source / "install"),
                                 "--project", str(self.project), "--update-rules"],
                                cwd=self.folder, env=self.env, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 2, (result.stdout, result.stderr))
        self.assertIn("changed during install", result.stderr)
        self.assertEqual(body.read_bytes(), original + b"Later edits\n")
        self.assertFalse(list(self.project.glob(".install-*")))
        retry = self.install("--check-upgrade", "--diff")[0]
        self.assertNotEqual(retry, preview)
        self.install("--update-rules")
        self.assertIn(hashlib.sha256(body.read_bytes()).hexdigest(), retry)
        self.assertTrue(body.read_bytes().endswith(b"Later edits\n"))
        self.assertEqual(stat.S_IMODE(body.stat().st_mode), 0o640)
        self.assert_check()

    def test_reject_unreadable_conversion_before_wiring(self):
        cases = ("## Workbench version ", "## Workbench version notes",
                 "~~~\nContext root: example\n~~~", "See <!-- BEGIN example -->")
        for i, text in enumerate(cases):
            for flag in ("--update-rules", "--check-upgrade"):
                with self.subTest(text=text, flag=flag):
                    root = self.project / f"test{i}{flag}"
                    root.mkdir()
                    marker = f"Context root: {root} · standard: .agents/context-workbench/standard.md"
                    original = f"{marker}\n{text}\n# Project\n"
                    path = root / "AGENTS.md"
                    if flag == "--check-upgrade":
                        self.install("--standalone", project=root)
                        original += (root / "WORKBENCH.md").read_text()
                        (root / "WORKBENCH.md").unlink()
                    (root / "context").mkdir()
                    (root / "context/README.md").write_text("---\nstatus: active\n---\n")
                    path.write_text(original)
                    before = set(os.listdir(root))
                    args = ("--standalone", flag) if flag == "--update-rules" else (flag,)
                    code = 1 if flag == "--check-upgrade" else 2
                    out, err = self.install(*args, project=root, code=code)
                    self.assertIn("AGENTS.md: conflicting inline", out + err)
                    self.assertIn("v0.5.0", out + err)
                    self.assertEqual(path.read_text(), original)
                    self.assertEqual(set(os.listdir(root)), before)

    def test_move_keeps_section_boundaries(self):
        (self.project / "context").mkdir()
        (self.project / "context/README.md").write_text("---\nstatus: active\n---\n")
        marker = f"Context root: {self.project} · standard: .agents/context-workbench/standard.md"
        text = "\n# Project\n\n"
        policy = "## Workbench version\nKeep my choice\n~~~\n# comment\n~~~\n"
        other = "<!-- BEGIN other -->\n## Private\nKeep this\n<!-- END other -->\n"
        path = self.project / "AGENTS.md"
        path.write_text(marker + "\n" + text + policy + other)
        old = path.read_bytes()
        self.install("--standalone", "--update-rules", code=2)
        self.assertEqual(path.read_bytes(), old)
        self.assertFalse((self.project / "WORKBENCH.md").exists())
        self.assertFalse((self.project / ".agents").exists())

    def test_title_after_preamble(self):
        path = self.project / "AGENTS.md"
        mine = "\nSee below.\n\n# Project\n"
        path.write_text(mine)
        self.install("--standalone")
        self.assertTrue(path.read_text().startswith("\nSee below.\n\n## Context Workbench\n"))
        self.install("--uninstall")
        self.assertEqual(path.read_text(), mine)

    def test_first_tracked_install_explains_review(self):
        self.git("init", "-q")
        path = self.project / "AGENTS.md"
        path.write_text("# User instructions\n")
        self.git("add", "AGENTS.md")
        self.assertIn("edit tracked AGENTS.md", self.install("--standalone", code=2)[1])
        self.install("--standalone", "--update-rules")
        self.assert_check()

    def test_remove_pointer_preserves_mixed_newlines(self):
        path = self.project / "AGENTS.md"
        path.write_bytes(b"# Project\r\n")
        self.install("--standalone")
        path.write_bytes(path.read_bytes() + b"Updated\n")
        self.install("--uninstall")
        self.assertEqual(path.read_bytes(), b"# Project\r\nUpdated\n")

    def test_unowned_sibling_and_copied_parent(self):
        sibling = self.project / "WORKBENCH.md"
        sibling.write_text("My own notes\n")
        self.install("--standalone", code=2)
        self.assertEqual(list(self.project.iterdir()), [sibling])
        self.assertEqual(sibling.read_text(), "My own notes\n")
        sibling.unlink()
        parent = self.project / "parent.md"
        parent.write_text("[WORKBENCH.md](WORKBENCH.md)\n")
        self.assertIn("self-contained", self.install("--parent-rules", parent.name, code=2)[1])
        self.assertEqual(list(self.project.iterdir()), [parent])

    def test_index_without_marker_stops_before_wiring(self):
        (self.project / "context").mkdir()
        (self.project / "context/README.md").write_text("---\nstatus: active\n---\n")
        for args in ((), ("--update-rules",)):
            self.assertIn("must agree", self.install("--standalone", *args, code=2)[1])
            self.assertEqual(list(self.project.iterdir()), [self.project / "context"])

    def test_edited_untracked_rules_need_review(self):
        agents = self.project / "AGENTS.md"
        mine = "<!-- BEGIN user -->\n# Rules\n<!-- END user -->\n"
        agents.write_text(mine)
        self.install("--standalone")
        self.assertTrue(agents.read_text().startswith(mine + "\n## Context Workbench"))
        sibling = self.project / "WORKBENCH.md"
        edited = sibling.read_text().replace("## Choosing", "Keep this rule.\n## Choosing")
        self.assertNotEqual(edited, sibling.read_text())
        sibling.write_text(edited)
        for args in ((), ("--uninstall",)):
            self.install(*args, code=2)
            self.assertEqual(sibling.read_text(), edited)

    def test_project_migration_keeps_marker_policy_and_user_text(self):
        from test_upgrades import V05_PREFIX

        (self.project / "context").mkdir()
        (self.project / "context/README.md").write_text("---\nstatus: active\n---\n")
        marker = f"Context root: {self.project} · standard: .agents/context-workbench/standard.md · version v0.4.0"
        user = "# My project\n\n## Privacy\nKeep all records local.\n"
        policy = (V05_PREFIX.partition("\n")[2].lstrip("\n").partition("With permission to edit")[0]
                  + "Show the owner the proposed first line. Require approval of the exact edit.\n")
        path = self.project / "AGENTS.md"
        old = marker + "\n" + policy + user
        path.write_text(old)
        self.install("--standalone", code=2)
        self.assertEqual(path.read_text(), old)
        self.install("--standalone", "--update-rules", code=2)
        self.assertEqual(path.read_text(), old)
        path.unlink()
        (self.project / "context/README.md").unlink()
        path, body = self.paired(marker, policy=policy, rules=user, nl="\r\n")
        before = body.read_bytes()
        summary, _ = self.install("--check-upgrade")
        self.assertIn("custom startup", summary)
        self.assertIn("Use --diff privately", summary)
        self.assertIn("Minimum: not declared -> v0.6", summary)
        self.assertIn("older tools", summary)
        self.assertNotIn("Require approval", summary)
        self.assertEqual(body.read_bytes(), before)
        self.install("--update-rules")
        summary, _ = self.install("--check-upgrade")
        self.assertIn("custom startup", summary)
        self.assertNotIn("current project startup", summary)
        self.assertNotIn("Use --diff privately", summary)
        self.assertIn("WORKBENCH.md: no changes", summary)
        self.assertNotIn("Minimum:", summary)
        self.assertNotIn("Require approval", summary)
        self.assertTrue(body.read_bytes().startswith((marker + "\n\n" + policy + "\n").replace("\n", "\r\n").encode()))
        self.assertTrue(body.read_text().startswith(marker + "\n"))
        self.assertIn(policy, body.read_text())
        self.assertNotIn("Keep all records local", body.read_text())
        self.assertIn(user, path.read_text())
        self.assertNotIn("Context root:", path.read_text())
        self.assert_check()
        before = (body.read_bytes(), path.read_bytes())
        self.install()
        self.assertEqual((body.read_bytes(), path.read_bytes()), before)
        self.install("--uninstall")
        self.assertEqual((body.read_bytes(), path.read_bytes()), before)

    def test_plain_to_git_keeps_private_record_out(self):
        self.install("--standalone")
        self.git("init", "-q")
        before = (self.project / "WORKBENCH.md").read_bytes()
        self.assertIn("plain-workspace", self.install("--standalone", code=2)[1])
        self.assertEqual((self.project / "WORKBENCH.md").read_bytes(), before)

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
        self.assertTrue(agents.read_bytes().endswith(mine))
        self.assertIn("Parent rules: standalone", (self.project / "WORKBENCH.md").read_text())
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
        agents, _ = self.paired(f"Context root: {self.project} · standard: .agents/context-workbench/standard.md")
        original = agents.read_bytes()
        agents.write_bytes(original + b"x" * (32770 - len(original)))
        before = agents.read_bytes()
        link = self.project / LINKS[0]
        link.unlink()  # A pending step before the rules write must not be applied.
        with (self.source / "templates/WORKBENCH.md").open("a") as stream:
            stream.write("x\n")
        self.assertIn("over the budget", self.install("--update-rules", code=2)[1])
        self.assertEqual(agents.read_bytes(), before)
        self.assertFalse(link.is_symlink())
        self.install("--update-rules", "--budget-bytes", "32770")
        self.assertEqual(agents.stat().st_size, 32770)
        self.assert_links()
        self.assert_check()

    def test_tracked_preview_and_refresh_use_the_tightest_chain(self):
        self.git("init", "-q")
        agents, _ = self.paired("Context root: . · standard: .agents/context-workbench/standard.md · version v0.4.0")
        self.git("add", "AGENTS.md")
        before = agents.read_bytes()
        with (self.source / "project-rules.md").open("a") as stream:
            stream.write("λ\n")
        refresh = len(before)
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
        self.assertIn("'child/AGENTS.override.md' (50) + 'child/grandchild/AGENTS.md' (101)", out)
        self.assertIn(f"Peak automatic chain: {refresh + 151} bytes", out)
        self.assertIn("truncation risk", out)
        self.assertNotIn("sibling/AGENTS.md", out)
        self.assertNotIn("'child/AGENTS.md'", out)
        self.assertIn("WORKBENCH.md separately:", out)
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

    def change_rules(self, addition):
        """The incoming test checkout recognizes its own previous generated block."""
        from workbench_scope import project_block
        digest = hashlib.sha256(project_block(self.source).encode()).hexdigest()
        with (self.source / "bin/workbench_scope.py").open("a") as module:
            module.write(f"\nPROJECT_BLOCKS.add({digest!r})\n")
        with (self.source / "project-rules.md").open("a") as stream:
            stream.write("\n" + addition + "\n")

    def test_tracked_project_preserves_work_through_candidate_and_final_refreshes(self):
        self.git("init", "-q")
        self.git("init", "-q", project=self.source)
        marker = "Context root: . · standard: .agents/context-workbench/standard.md"
        policy = "## Workbench version\nReview the approved upgrade before changing the field.\n"
        rules = "# Project rules\nDo not clear the project owner's hold.\n"
        field = "change 3"
        agents, body = self.paired(f"{marker} · {field}", policy=policy, rules=rules)
        self.git("add", "AGENTS.md")

        for release in ("v0.6.0-rc.2", "v0.6.0-rc.10", "v0.6.0"):
            with self.subTest(release=release):
                (self.source / "CHANGELOG.md").write_text(
                    f"## {release} (2026-12-20)\nProject upgrade: required\n"
                    "## v0.5.0 (2026-12-16)\n## v0.4.0 (2026-12-11)\n")
                self.change_rules(f"# Rules for {release}")
                self.git("add", "-A", project=self.source)
                self.git("commit", "-qm", release, project=self.source)
                self.git("tag", "-a", release, "-m", release, project=self.source)
                version = subprocess.run([self.source / "install", "--version"], cwd=self.folder, env=self.env,
                                         capture_output=True, text=True, timeout=30)
                self.assertEqual((version.returncode, version.stdout, version.stderr),
                                 (0, f"Checkout: {release}\nProject upgrade target: v0.6.0\nSoftware minor: v0.6\n", ""))
                out, _ = self.install("--check-upgrade")
                self.assertIn(f"Final field ({release}, size only):", out)
                self.install("--update-rules")
                self.git("add", "AGENTS.md", "WORKBENCH.md")
                # The historical checklist reads its marker from the current layout.
                self.assertTrue(body.read_text().startswith(f"{marker} · {field}\n"))
                self.assertNotIn("Context root:", agents.read_text())
                self.assertIn(policy, body.read_text())
                self.assertIn(f"# Rules for {release}", body.read_text())
                self.assertEqual(body.read_text().count("## Workbench version"), 1)
                self.assertIn(rules, agents.read_text())
                self.assertEqual(agents.read_text().count("[WORKBENCH.md]"), 1)
                self.assert_links()
                self.assert_check()

                # Model the owner's field-only edit after their verification.
                field = f"verified {release}"
                body.write_text(f"{marker} · {field}\n" + body.read_text().partition("\n")[2])
                before = (body.read_bytes(), agents.read_bytes(), (self.project / RECORD).read_bytes())
                self.install("--update-rules")
                self.assertEqual(before, (body.read_bytes(), agents.read_bytes(), (self.project / RECORD).read_bytes()))

    def test_refresh_rejects_invalid_upgrade_fields_before_any_writes(self):
        marker = "Context root: . · standard: .agents/context-workbench/standard.md"
        valid = "version v0.4.0"
        (self.source / "CHANGELOG.md").write_text("## v0.6.0-rc.3 (2026-12-20)\nProject upgrade: required\n"
                                                  "## v0.5.0 (2026-12-16)\n## v0.4.0 (2026-12-11)\n")
        projects = []
        for field, error in (
            ("version v0.4.0 · verified v0.5.0-rc.1", "use a single final"),
            ("change 4", "no known version mapping"),
            ("verified v0.6.0-rc.999", "update the installation first"),
            ("verified v0.6.0", "update the installation first"),
        ):
            for action in ("--check-upgrade", "--update-rules"):
                project = self.folder / f"Project {len(projects)}"
                project.mkdir()
                self.git("init", "-q", project=project)
                self.paired(f"{marker} · {valid}", project=project)
                self.install("--update-rules", project=project)
                self.git("add", "AGENTS.md", "WORKBENCH.md", project=project)
                projects.append((project, field, error, action))

        self.change_rules("A pending project rule.")

        for project, field, error, action in projects:
            with self.subTest(field=field, action=action):
                self.install("--check-upgrade", project=project)
                body = project / "WORKBENCH.md"
                body.write_text(body.read_text().replace(valid, field, 1))
                ignore = project / ".gitignore"
                ignore.write_text("".join(line for line in ignore.read_text().splitlines(keepends=True)
                                          if str(PERSONAL_RECORDS) not in line))
                (project / LINKS[0]).unlink()
                (project / "CLAUDE.md").unlink()
                files = tuple(project / path for path in ("AGENTS.md", "WORKBENCH.md", ".gitignore", RECORD))
                before = [path.read_bytes() for path in files]
                blocked = field == "change 4" and action == "--check-upgrade"
                out, err = self.install(action, project=project, code=1 if blocked else 2)
                self.assertIn(error, out if blocked else err)
                self.assertEqual([path.read_bytes() for path in files], before)
                self.assertFalse((project / "CLAUDE.md").exists())
                self.assertFalse(os.path.lexists(project / LINKS[0]))
                self.assertEqual((project / LINKS[1]).resolve(), self.source / "skills/workbench-setup")
                self.assertEqual((project / ANCHOR).resolve(), self.source)

                body.write_text(body.read_text().replace(field, valid, 1))
                self.install("--update-rules", project=project)
                self.assertIn("A pending project rule.", body.read_text())
                self.assertTrue(body.read_text().startswith(f"{marker} · {valid}\n"))
                self.assert_links(project=project)
                self.assert_check(project=project)

    def test_wiring_only_repair_preserves_ahead_field(self):
        marker = f"Context root: {self.project} · standard: .agents/context-workbench/standard.md"
        _, body = self.paired(f"{marker} · version v0.4.0")
        self.install("--update-rules")
        body.write_text(body.read_text().replace("version v0.4.0", "verified v0.5.0-rc.999", 1))
        before = body.read_bytes()
        (self.project / LINKS[0]).unlink()
        self.install()
        self.assertEqual(body.read_bytes(), before)
        self.assert_links()
        self.assert_check()

    def test_interrupted_conversion_requires_manual_recovery_before_retry(self):
        self.git("init", "-q")
        agents = self.project / "AGENTS.md"
        body = self.project / "WORKBENCH.md"
        marker = "Context root: . · standard: .agents/context-workbench/standard.md · version v0.4.0"
        policy = "## Workbench version\r\nRetain the previous field until verified.\r\n"
        owner = "# Project owner\nThe owner still holds release verification.\n"
        unrelated = "## Project rules\r\nKeep λ and preserve these settings.\r\n"
        legacy = (marker + "\r\n\r\n" + policy + "\r\n" + owner + "\n" + unrelated).encode()
        agents.write_bytes(legacy)
        self.assertIn("No direct conversion", self.install("--standalone", "--update-rules", code=2)[1])
        self.assertEqual(agents.read_bytes(), legacy)
        self.assertFalse((self.project / ".agents").exists())

        # Exercise the same interruption between the two supported setup writes.
        backup = (owner + "\n" + unrelated).encode()
        agents.write_bytes(backup)
        self.git("add", "AGENTS.md")
        preview = self.install("--standalone", "--check-upgrade", "--diff")[0]

        runner = """
import os, runpy, sys
from unittest.mock import patch
replace = os.replace
def interrupt_pointer(source, destination):
    if os.path.basename(destination) == "AGENTS.md":
        raise OSError("simulated interruption before pointer replacement")
    return replace(source, destination)
sys.argv = sys.argv[1:]
with patch.object(os, "replace", interrupt_pointer):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""
        result = subprocess.run([sys.executable, "-IB", "-c", runner, str(self.source / "install"),
                                 "--project", str(self.project), "--standalone", "--update-rules"],
                                cwd=self.folder, env=self.env, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 2, (result.stdout, result.stderr))
        self.assertIn("wrote the Workbench rules", result.stdout)
        self.assertIn("simulated interruption", result.stderr)
        self.assertEqual(agents.read_bytes(), backup)
        partial = body.read_bytes()
        self.assertIn(hashlib.sha256(partial).hexdigest(), preview)
        self.assertFalse((self.project / "CLAUDE.md").exists())
        self.assertFalse((self.project / RECORD).exists())
        self.assert_links()

        def discover():
            return subprocess.run([self.source / "bin/context-root", self.project], cwd=self.project,
                                  env=self.env, capture_output=True, text=True, timeout=30)

        partial_root = discover()
        self.assertEqual((partial_root.returncode, partial_root.stdout), (2, ""), partial_root)
        self.assertIn("Workbench pointer", partial_root.stderr)
        self.install("--standalone", "--update-rules", code=2)
        self.assertEqual(agents.read_bytes(), backup)
        self.assertEqual(body.read_bytes(), partial)

        # Restore the original state using the unchanged backup and absent-file record.
        body.unlink()
        self.install("--check-upgrade", code=1)
        retry, _ = self.install("--standalone", "--check-upgrade", "--diff")
        self.assertIn(hashlib.sha256(partial).hexdigest(), retry)
        self.assertFalse(body.exists())
        # Recover the complete preimage, including the absent links and ignore file.
        for link in self.project.glob(".*/skills/workbench-*"):
            self.assertTrue(link.is_symlink())
            link.unlink()
        (self.project / ANCHOR).unlink()
        (self.project / ".gitignore").unlink()
        self.assertEqual(self.install("--standalone", "--check-upgrade", "--diff")[0], preview)
        self.install("--standalone", "--update-rules")
        self.assertEqual(body.read_bytes(), partial)
        instructions = agents.read_bytes()
        self.assertIn(owner.encode(), instructions)
        self.assertIn(unrelated.encode(), instructions)
        self.assertEqual(instructions.count(b"[WORKBENCH.md]"), 1)
        self.assertIn(hashlib.sha256(instructions).hexdigest(), preview)
        self.assertIn(b"<!-- BEGIN context-workbench: project rules", partial)
        uninitialized = discover()
        self.assertEqual((uninitialized.returncode, uninitialized.stdout, uninitialized.stderr), (0, "", ""))
        self.assert_check()
        self.install()
        self.assertEqual((body.read_bytes(), agents.read_bytes()), (partial, instructions))

        # Recreate the interrupted pair with a competing edit. Retry must preserve it.
        agents.write_bytes(backup)
        competing = partial + b"\n# A competing edit\n"
        body.write_bytes(competing)
        self.install("--standalone", "--update-rules", code=2)
        self.assertEqual(body.read_bytes(), competing)
        self.assertEqual(agents.read_bytes(), backup)

        # An older conversion could leave both a rooted inline file and a
        # competing sibling. Neither preview nor retry may repair wiring first.
        placement = (self.project / RECORD).read_bytes()
        index = self.project / "context/README.md"
        index.parent.mkdir()
        index.write_bytes(b"---\nstatus: active\n---\n")
        agents.write_bytes(legacy)
        migrated = (marker + "\r\n\r\n" + policy + "\r\n").encode() + competing
        body.write_bytes(migrated)
        missing = [self.project / path for path in ("CLAUDE.md", LINKS[0])]
        for path in missing:
            path.unlink()
        self.assertEqual(discover().returncode, 2)
        for args in (("--check-upgrade", "--diff"), ("--update-rules",)):
            out, err = self.install(*args, code=2)
            self.assertIn("existing file without a pointer", err)
            self.assertNotIn("A competing edit", out + err)
            self.assertEqual(agents.read_bytes(), legacy)
            self.assertEqual(body.read_bytes(), migrated)
            self.assertEqual(index.read_bytes(), b"---\nstatus: active\n---\n")
            self.assertEqual((self.project / RECORD).read_bytes(), placement)
            for path in missing:
                self.assertFalse(os.path.lexists(path))

    def test_private_diff_requires_one_read_only_project_preview(self):
        for flags in ((), ("--check",), ("--compatibility",), ("--uninstall",),
                      ("--check-upgrade", "--update-rules"), ("--check-upgrade", "--standalone", "--parent-rules", "p"),
                      ("--check-upgrade", self.home), ("--roots-file", "none")):
            with self.subTest(flags=flags):
                self.install("--diff", *flags, code=2)
        result = subprocess.run([self.source / "install", "--check-upgrade", self.project, "--diff"],
                                cwd=self.folder, env=self.env, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 2)
        self.assertIn("absolute path", result.stderr)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_private_preview_lists_other_changes_and_flags_inline_rules(self):
        self.git("init", "-q")
        agents, body = self.paired("Context root: . · standard: .agents/context-workbench/standard.md · version v0.4.0")
        before = body.read_bytes()
        link = self.project / LINKS[0]
        link.unlink()
        summary, _ = self.install("--check-upgrade")
        self.assertIn("Wiring: 2 planned changes", summary)
        self.assertNotIn(str(link), summary)
        private, _ = self.install("--check-upgrade", "--diff")
        self.assertIn(str(link), private)
        self.assertIn(str(body), private)
        self.assertIn("+++ proposed/WORKBENCH.md", private)
        current = body.read_text().replace("## Choosing", "Owner change\n## Choosing", 1)
        self.assertIn("Owner change", current)
        body.write_text(current)
        summary, err = self.install("--check-upgrade", code=1)
        self.assertNotIn("Owner change", summary + err)
        self.assertEqual(body.read_text(), current)
        private, _ = self.install("--check-upgrade", "--diff", code=1)
        self.assertIn(r"-'Owner change\n'", private)
        self.assertEqual(body.read_text(), current)
        body.write_bytes(before)
        self.assertEqual(body.read_bytes(), before)
        self.assertFalse(link.is_symlink())

        agents.write_bytes(before + b"\n# Local project\nKeep this private.\n")
        body.unlink()
        original = agents.read_bytes()
        private, _ = self.install("--check-upgrade", "--diff", code=1)
        self.assertIn("No direct conversion", private)
        self.assertNotIn("only additions", private)
        self.install("--update-rules", code=2)
        self.assertNotIn("Keep this private", private)
        self.assertEqual(agents.read_bytes(), original)
        self.assertFalse(body.exists())
        self.assertFalse(link.is_symlink())

    def test_preview_of_plain_rules_counts_actual_line_endings(self):
        agents = self.project / "AGENTS.md"
        first = f"Context root: {self.project} · standard: .agents/context-workbench/standard.md"
        agents, body = self.paired(first, rules="A lone carriage return\rhere.\r\n", nl="\r\n")
        before = agents.read_bytes()
        self.assertEqual(before.count(b"\r\n"), before.count(b"\n"))
        body = self.project / "WORKBENCH.md"
        original_body = body.read_bytes()
        self.assertIn(b"\r\n", original_body)
        for heading in (b"## Workbench version", b"## Choosing a Workbench skill"):
            mixed = original_body.replace(heading + b"\r\n", heading + b"\n", 1)
            self.assertNotEqual(mixed, original_body)
            body.write_bytes(mixed)
            self.assertIn("mixed", self.install("--check-upgrade", code=1)[0])
            self.assertIn("mixed", self.install("--update-rules", code=2)[1])
            self.assertEqual(body.read_bytes(), mixed)
            self.assertEqual(agents.read_bytes(), before)
        edited = original_body.replace(b"## Choosing", b"Hidden\x1b[2J\r\n## Choosing", 1)
        self.assertNotEqual(edited, original_body)
        body.write_bytes(edited)
        out, err = self.install("--check-upgrade", "--diff", code=1)
        self.assertIn(r"-'Hidden\x1b[2J\r\n'", out)
        self.assertNotIn("\x1b", out + err)
        self.assertEqual(body.read_bytes(), edited)
        body.write_bytes(original_body)
        with (self.source / "templates/WORKBENCH.md").open("a") as stream:
            stream.write("x\n")
        for pointer in (b"See context/details.md\n", b"See context/details.md\r\n"):
            agents.write_bytes(before + pointer)
            original = agents.read_bytes()
            out, _ = self.install("--check-upgrade")
            self.assertEqual(agents.read_bytes(), original)
            self.install("--update-rules")
            refreshed = agents.read_bytes()
            self.assertIn(f"Refresh: {len(refreshed)} bytes", out)
            self.assertEqual(refreshed, original)
            preview = self.install("--check-upgrade", "--budget-bytes", str(len(refreshed) - 1), code=1)[0]
            self.assertIn("WORKBENCH.md separately:", preview)
            self.assertIn("1 over the budget", preview)
            self.assertEqual(agents.read_bytes(), refreshed)

    def test_empty_override_does_not_hide_refresh_overflow(self):
        self.git("init", "-q")
        agents, body = self.paired("Context root: . · standard: .agents/context-workbench/standard.md")
        before = agents.read_bytes()
        with (self.source / "templates/WORKBENCH.md").open("a") as stream:
            stream.write("x\n")
        pending = self.project / LINKS[0]
        pending.unlink()
        child = self.project / "child"
        child.mkdir()
        (child / "AGENTS.override.md").touch()
        instructions = child / "AGENTS.md"
        instructions.write_bytes(b"x" * (32769 - len(before)))
        self.assertIn("32769 together, 1 over", self.install("--check-upgrade", code=1)[0])
        self.assertIn("over the budget", self.install("--update-rules", code=2)[1])
        self.assertEqual(agents.read_bytes(), before)
        self.assertFalse(pending.is_symlink())
        instructions.write_bytes(instructions.read_bytes()[:-1])
        self.assertIn(f"Refresh: {len(before)} bytes, 32768 together", self.install("--check-upgrade")[0])
        self.install("--update-rules")
        self.assert_links()
        self.assertEqual(agents.stat().st_size + instructions.stat().st_size, 32768)
        instructions.unlink()
        instructions.symlink_to("../AGENTS.md")
        self.assertIn("symlink", self.install("--check-upgrade", code=2)[1])

    def test_lowercase_refresh_at_the_limit(self):
        self.git("init", "-q")
        agents, body = self.paired("Context root: . · standard: .agents/context-workbench/standard.md")
        child = self.project / "child"
        child.mkdir()
        prior = body.read_bytes()
        for name in ("AGENTS.md", "AGENTS.override.md"):
            body.write_bytes(prior)
            before = agents.read_bytes()
            with (self.source / "templates/WORKBENCH.md").open("a") as stream:
                stream.write("x\n")
            instructions = child / name.lower()
            instructions.write_bytes(b"x" * (32769 - len(before)))
            if (child / name).exists():
                self.assertIn("32769 together, 1 over", self.install("--check-upgrade", code=1)[0])
                self.assertIn("over the budget", self.install("--update-rules", code=2)[1])
                self.assertEqual(agents.read_bytes(), before)
                instructions.write_bytes(instructions.read_bytes()[:-1])
                self.assertIn("32768 together", self.install("--check-upgrade")[0])
            else:
                self.assertIn("up to 32768 for AGENTS.md", self.install("--check-upgrade")[0])
            self.install("--update-rules")
            self.assertEqual(agents.stat().st_size, len(before))
            instructions.unlink()

    def test_preview_preserves_scope_and_placement_checks(self):
        self.install("--standalone")
        self.assertIn("second root", self.install("--check-upgrade", str(self.home), code=2)[1])
        self.assertIn("--update-rules", self.install("--check-upgrade", "--update-rules", code=2)[1])
        self.assertIn("placement", self.install("--check-upgrade", "--standalone", code=2)[1])
        agents = self.project / "WORKBENCH.md"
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
        from test_upgrades import REMINDER, V05_BLOCK
        agent_file = self.project / "AGENTS.md"
        mine = b"# Project rules\nKeep the fit paused.\n"
        agent_file.write_bytes(mine)
        self.install("--standalone")
        self.assert_check()
        self.assert_links()
        self.assertIn(str(self.project), (self.project / RECORD).read_text())
        self.assertNotIn(str(self.project), (self.project / "AGENTS.md").read_text())
        self.assertEqual(self.git("ls-files", "--others", "--exclude-standard").splitlines(),
                         [".gitignore", "AGENTS.md", "CLAUDE.md", "WORKBENCH.md"])
        (self.project / "WORKBENCH.md").write_text(V05_BLOCK + "\n")
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md", "WORKBENCH.md")
        self.git("commit", "-qm", "portable wiring")
        before = agent_file.read_bytes()
        ignore_before = (self.project / ".gitignore").read_bytes()
        self.assertFalse(any(os.path.lexists(link) for link in links))
        previous.rename(roles)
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
        self.assertTrue(agents.endswith(mine))
        self.assertNotIn(b"# Previous rules", agents)
        from workbench_scope import project_block
        installed = (self.project / "WORKBENCH.md").read_text()
        self.assertEqual(installed, project_block(self.source) + "\n")
        self.assertNotIn("## Personal startup", installed)
        self.assertIn(REMINDER, installed)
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
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md", "WORKBENCH.md")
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
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md", "WORKBENCH.md")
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
        self.assertIn("override present. Merge the required contents", self.install("--standalone", code=2)[1])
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
                shared = [project / "AGENTS.md", project / "CLAUDE.md", project / "WORKBENCH.md"]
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
        self.git("add", ".gitignore", "AGENTS.md", "CLAUDE.md", "WORKBENCH.md")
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
        agents = self.project / "WORKBENCH.md"
        self.assertIn("Fresh setup:", output)
        first, rest = agents.read_text().split("\n", 1)
        self.assertTrue(first.endswith(".agents/context-workbench/standard.md"))
        release = output.split("upgrade target ")[1].split(")")[0]
        agents.write_text(f"{first} · verified {release}\n{rest}")
        lint = source / "bin/context-lint"
        output = command(lint, "--audit", *scope, scripts=["context-lint"], guard_records=True)
        self.assertEqual(output, f"{agents}: audit: verification pending for the new rules. "
                         f"Keep verified {release} until checks pass\n")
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
        self.assertIn("~/.agents/context-workbench/templates/WORKBENCH.md", (self.home / ".claude/CLAUDE.md").read_text())
        personal("--uninstall")
        self.assertTrue(anchor.is_symlink())
        self.assertTrue(self.source.is_dir())


if __name__ == "__main__":
    unittest.main()
