"""Project setup and audit tests with disposable roots, sources and inventories."""

import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor


RUN_TESTS = runpy.run_path(str(Path(__file__).with_name("run-tests")))
Base = RUN_TESTS["Base"]
SOURCE = Path(RUN_TESTS["AGENTS"])


class ProjectRootTests(Base):
    minors = (6, 5, 4)

    def masked_commands(self, root, source):
        # Simulate only the filesystem flag on this directory, including in
        # the child commands started by status and audit.
        runner = Path(self.path("mount.py"))
        runner.write_text(f"""
import os, runpy, subprocess, sys
from types import SimpleNamespace

marker = os.stat({str(root / ".git")!r})
flags = os.fstatvfs
run = subprocess.run

def mount_flags(fd):
    if os.path.samestat(marker, os.fstat(fd)):
        return SimpleNamespace(f_flag=os.ST_RDONLY)
    return flags(fd)

def with_mount(command, **kwargs):
    if command[:2] == [sys.executable, "-IB"] and os.path.basename(command[2]) == "context-root":
        command = command[:2] + [__file__] + command[2:]
    elif os.path.basename(command[0]) in ("context-root", "context-lint", "install"):
        command = [sys.executable, "-IB", __file__, *command]
    return run(command, **kwargs)

os.fstatvfs = mount_flags
subprocess.run = with_mount
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
""")

        def masked(script, *args, cwd=root):
            """Run the copied command with only this project's .git marked read-only."""
            result = subprocess.run([sys.executable, "-IB", runner, source / script, *args],
                                    cwd=cwd, env=self.env, capture_output=True, text=True, timeout=30)
            return result.returncode, result.stdout, result.stderr

        return masked

    def test_personal_chain_preserves_git_discovery(self):
        # Neither checkout needs a scoped placement check to find its parent.
        for layout in ("inactive-home", "linked-directory"):
            with self.subTest(layout=layout):
                root = self.make_repo(Path(self.path(layout)), {"README.md": "Repository\n"})
                self.assert_done(self.run_bin("context-init", "--roots-file", "none", root))
                if layout == "inactive-home":
                    folder = Path(self.home, "notes")
                    folder.mkdir()
                    root = root.rename(folder / "project")
                else:
                    entry = root / ".git"
                    metadata = entry.rename(self.path("metadata"))
                    entry.symlink_to(metadata, target_is_directory=True)
                chain = self.assert_done(self.run_bin("context-root", "--chain", root, cwd=root))
                self.assertIn(f"Root: {root}\n", chain)
                self.assertIn(f"Task root: {root}\n", chain)

    def test_personal_chain_under_read_only_git_mount(self):
        from workbench_scope import RECORD

        outer = Path(self.make_root())
        root = outer / "checkout" / "plain project"
        target = root / "src"
        target.mkdir(parents=True)
        source = Path(self.agents)
        self.assert_done(self.run_bin("context-init", "--roots-file", "none", root))
        lookup = ("bin/context-root", "--chain", target)
        expected = self.local_command(source, *lookup, cwd=root)
        chain = self.assert_done(expected)
        self.assertIn(f"Root: {outer}\nRead: {outer}/AGENTS.md\nRoot: {root}\n", chain)
        self.assertIn(f"Read: {root}/WORKBENCH.md\nTask root: {root}\n", chain)

        marker = root / ".git"
        marker.mkdir()
        masked = self.masked_commands(root, source)
        self.assertError(self.local_command(source, *lookup, cwd=root), "git worktree list")
        self.assertEqual(masked(*lookup), expected)
        (marker / "HEAD").touch()
        self.assertError(masked(*lookup), "git worktree list")
        (marker / "HEAD").unlink()

        # Git can report an enclosing checkout when the local .git is empty.
        self.git(root.parent, "init", "-q")
        rules = root / "WORKBENCH.md"
        original = rules.read_text()
        for wrong in (".", str(outer)):
            rules.write_text(original.replace(str(root), wrong, 1))
            self.assertError(masked(*lookup), "marker")
        rules.write_text(original)
        # From this checkout, automatic scope discovery stops before seeing
        # the outer placement record. The personal chain must check it too.
        self.make_repo(target, {"README.md": "Nested checkout\n"})
        self.assertEqual(masked(*lookup, cwd=target), expected)
        record = root / RECORD
        self.write(record, "Repository placement\n")
        self.assertError(masked(*lookup), "Git tracking and ignore checks")
        self.assertError(masked(*lookup, cwd=target), "repository's placement check")
        record.unlink()
        record.parent.rmdir()
        record.parent.symlink_to(outer, target_is_directory=True)
        self.assertError(masked(*lookup), "symlink")
        record.parent.unlink()
        self.write(outer / "context/README.md", "damaged")
        self.assertError(masked(*lookup), "malformed")

    def test_generated_plain_pair_under_read_only_git_mount(self):
        from unittest.mock import patch
        from workbench_scope import RECORD, ScopeError, instruction_path

        root = Path(self.path("plain project"))
        source = self.project_source(root, ".agents/context-workbench")
        install = ("install", "--project", root, "--within", root)
        self.assert_done(self.local_command(source, *install, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", root, root))
        self.record_verification(root)
        rules = root / "WORKBENCH.md"
        original = rules.read_text()
        marker = root / ".git"
        marker.mkdir()
        masked = self.masked_commands(root, source)
        lookup = ("bin/context-root", "--within", root)
        self.assertError(self.local_command(source, *lookup, root), "placement")
        self.assertEqual(masked(*lookup, root), (0, str(root) + "\n", ""))
        chain = self.assert_done(masked(*lookup, "--chain", root))
        self.assertIn(f"Read: {rules}\n", chain)
        self.assertIn(f"Task root: {root}\n", chain)
        self.assertIn("Placement: standalone", chain)
        self.assertClean(masked("bin/context-lint", "--within", root, root))
        code, out, err = masked("bin/context-audit", "--within", root, root)
        self.assertEqual(code, 2, out + err)
        self.assertIn("No lint findings", out)
        self.assertIn("Git tracking and ignore checks", err)
        self.assertNotIn("Audit result:", out)
        self.assertIn("Version only: Minor only.", self.assert_done(masked(*install, "--compatibility")))
        status = self.assert_done(masked("bin/context-status", "--within", root, root))
        self.assertIn("Gaps 0 · Exit 0", status)
        for option in ("--check", "--standalone", "--update-rules"):
            self.assertError(masked(*install, option), "Git tracking and ignore checks")
        # Installation stops before the selector. Check its write guard independently.
        with patch("workbench_git.empty_git_mount", return_value=True):
            self.assertEqual(instruction_path(root), rules)
            with self.assertRaisesRegex(ScopeError, "unexpected private"):
                instruction_path(root, writing=True)
        self.assertEqual(rules.read_text(), original)

        record = root / RECORD
        record.touch()
        self.assertError(masked(*lookup, root), "repository's placement")
        record.unlink()
        for edit, error in (
            (original.replace(str(root), ".", 1), "placement"),
            (original.replace(str(root), str(root.parent), 1), "placement"),
            (original.replace(f"Project: {root}", f"Project: {root.parent}"), "unconfirmed"),
            (original.replace("Parent rules: standalone", "Parent rules: missing.md"), "parent rules"),
        ):
            self.assertNotEqual(edit, original)
            rules.write_text(edit)
            self.assertError(masked(*lookup, "--chain", root), error)
        rules.write_text(original)
        (marker / "HEAD").touch()
        self.assertError(masked(*lookup, root), "placement")
        (marker / "HEAD").unlink()
        marker.rmdir()
        marker.symlink_to(root / "logs", target_is_directory=True)
        self.assertError(masked(*lookup, root), "symlink")

    def test_project_pair_audit_uses_scoped_index_and_recognizes_old_startup(self):
        from test_upgrades import V05_BLOCK, V05_PREFIX
        from workbench_scope import PROJECT_BEGIN, project_block

        root = self.make_repo(Path(self.path("project")), {"README": "Hello\n"})
        source = self.project_source(Path(self.path("tools")))
        self.assert_done(self.local_command(source, "install", "--project", root, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", root, root))
        self.record_verification(root)
        audit = ("bin/context-lint", "--within", root, "--audit", root)
        self.git(root, "add", "WORKBENCH.md")
        self.assertAdvisory(self.local_command(source, *audit), "Git tracks only WORKBENCH.md")
        self.git(root, "add", "AGENTS.md")
        bad = Path(self.home, ".gitconfig")
        bad.write_text("[invalid\n")
        self.env["GIT_CONFIG_GLOBAL"] = str(bad)
        self.assertClean(self.local_command(source, *audit))
        path = root / "WORKBENCH.md"
        first, rest = path.read_text().split("\n", 1)
        old_block = V05_BLOCK.replace(PROJECT_BEGIN, PROJECT_BEGIN + "\nRequires Workbench: v0.6\n")
        old_prefix = V05_PREFIX.split("\n", 1)[1]
        for rules in (old_prefix + PROJECT_BEGIN + rest.split(PROJECT_BEGIN, 1)[1],
                      rest.replace(project_block(source), old_block)):
            mixed = first + "\n" + rules + "\nLocal rules.\n"
            path.write_text(mixed)
            self.assertAdvisory(self.local_command(source, *audit), "older startup", "verified v0.6.0")
            self.assertEqual(path.read_text(), mixed)
        path.write_text(mixed.replace("This block selects", "This folder uses"))
        self.assertClean(self.local_command(source, *audit))
        with (root / ".git/config").open("a") as config:
            config.write(f'[include]\n\tpath = "{bad}"\n')
        self.assertError(self.local_command(source, *audit), "Git config includes are unavailable")

    def test_offline_compatible_newer_rules_keep_wiring_checks_and_block_replacement(self):
        root = Path(self.path("project"))
        root.mkdir()
        source = self.project_source(Path(self.path("tools")))
        install = ("install", "--project", root)
        self.assert_done(self.local_command(source, *install, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", root, root))
        body = root / "WORKBENCH.md"
        first, rest = body.read_text().split("\n", 1)
        self.make_repo(source, {})
        self.git(source, "tag", "-a", "v0.6.0", "-m", "release")
        self.assertIn("Checkout: v0.6.0\n", self.assert_done(self.local_command(source, "install", "--version")))
        audit = ("bin/context-audit", "--within", root, root)
        for rules in (rest, rest.replace("## Choosing", "Later rule.\n## Choosing", 1)):
            patch = first + " · verified v0.6.1\n" + rules
            body.write_text(patch)
            self.assertIn("Older tools patch", self.assert_done(self.local_command(source, *install, "--compatibility")))
            self.assertClean(self.local_command(source, *install, "--check"))
            report = self.assert_done(self.local_command(source, *audit))
            self.assertIn("newer verification", report)
            self.assertIn("Audit result: advisories only", report)
            preview = self.assert_done(self.local_command(source, *install, "--check-upgrade", "--diff"))
            self.assertIn("newer verification", preview)
            self.assertNotIn("Later rule", preview)
            self.assertNotIn("proposed/WORKBENCH.md", preview)
            self.assertError(self.local_command(source, *install, "--update-rules"), "matching")
            self.assertError(self.local_command(source, "bin/context-init", "--within", root, root), "matching")
            self.assertEqual(body.read_text(), patch)
        newer = (first + " · verified v0.7.2\n" + rest).replace("## Choosing", "Later rule.\n## Choosing", 1)
        body.write_text(newer)
        self.assertIn("Requires Workbench: v0.6", newer)
        self.assertEqual(self.local_command(source, *install, "--check"), (0, "", ""))
        for suffix in (("--compatibility",), ("--check-upgrade",), ("--check-upgrade", "--diff")):
            out = self.assert_done(self.local_command(source, *install, *suffix))
            self.assertIn("newer verification", out)
            self.assertNotIn("Later rule", out)
            self.assertNotIn("proposed/WORKBENCH.md", out)
        out = self.assert_done(self.local_command(source, *audit))
        self.assertIn("newer verification", out)
        self.assertIn("Audit result: advisories only", out)
        self.assertIn("No installation findings", out)
        link = root / ".agents/skills/workbench-setup"
        link.unlink()
        report = self.assertProblems(self.local_command(source, *install, "--check"), "use matching trusted tools")
        self.assertNotIn("run install --project", report)
        self.assertEqual(self.local_command(source, *audit)[0], 1)
        for args in ((), ("--update-rules",), ("--uninstall",),
                     ("--no-personal-skills",), ("--reset-roots-file",)):
            self.assertError(self.local_command(source, *install, *args), "matching")
            self.assertFalse(link.is_symlink())
            self.assertEqual(body.read_text(), newer)
        for text in ("Requires Workbench: v0.7", "", "Requires Workbench: v0.6\nRequires Workbench: v0.6"):
            blocked = newer.replace("Requires Workbench: v0.6", text)
            body.write_text(blocked)
            self.assertEqual(self.local_command(source, *install, "--compatibility")[0], 1)
            self.assertEqual(self.local_command(source, *audit)[0], 1)
            self.assertError(self.local_command(source, *install, "--update-rules"))
            self.assertFalse(link.is_symlink())
            self.assertEqual(body.read_text(), blocked)

    def local_command(self, source, program, *args, cwd=None):
        command = source / program
        result = subprocess.run([command, *args], env=self.env, cwd=cwd or self.tmp, text=True,
                                capture_output=True, timeout=30)
        return result.returncode, result.stdout, result.stderr

    def assert_done(self, result):
        code, out, err = result
        self.assertEqual((code, err), (0, ""), out + err)
        return out

    def record_verification(self, root):
        """Simulate the agent's last edit for a completed setup."""
        path = root / "WORKBENCH.md"
        first, rest = path.read_text().split("\n", 1)
        path.write_text(f"{first} · verified v0.{self.latest}.0\n{rest}")

    def project_source(self, project, rel="tools/Workbench with spaces"):
        source = project / rel
        for name in ("bin", "templates", "skills"):
            shutil.copytree(SOURCE / name, source / name)
        shutil.copy2(self.changelog, source / "CHANGELOG.md")
        for name in ("install", "rules.md", "project-rules.md"):
            shutil.copy2(SOURCE / name, source / name)
        return source

    def command_without_path_access(self, source, program, forbidden, *args):
        """Run a script in Python with its filesystem access to one path guarded."""
        runner = """
import builtins
from functools import partial
import io
import os
import runpy
import sys

forbidden = os.path.abspath(sys.argv[1])

def guard(operation):
    def checked(path, *args, **kwargs):
        if not isinstance(path, int) and os.fsdecode(os.path.abspath(path)) == forbidden:
            raise SystemExit(f"{operation.__name__} accessed forbidden registry {forbidden}")
        return operation(path, *args, **kwargs)
    # Python 3.9 and 3.10 store os functions on a pathlib class. Keep this unbound.
    return partial(checked)

for module, operations in ((builtins, ("open",)), (io, ("open",)),
                           (os, ("open", "stat", "lstat", "access", "readlink"))):
    for name in operations:
        setattr(module, name, guard(getattr(module, name)))
sys.argv = sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        result = subprocess.run([sys.executable, "-IB", "-c", runner, forbidden, source / program, *args],
                                cwd=self.tmp, env=self.env, text=True, capture_output=True, timeout=30)
        return result.returncode, result.stdout, result.stderr

    def test_printed_whole_root_lint_command_runs_from_elsewhere(self):
        project = Path(self.path("fit's sample $(false); {test}"))
        more_scope = Path(self.path("permitted (& inspect)"))
        more_scope.mkdir()
        source = self.project_source(project)
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        setup = self.assert_done(self.local_command(source, "bin/context-init", "--within", project,
                                                    "--within", more_scope, project))
        command = setup.split("then: this whole-root lint command must print nothing\n    ")[1].rstrip("\n")
        self.assertIn(str(more_scope), command)
        alias = Path(self.path("logical working folder"))
        alias.symlink_to(project, target_is_directory=True)
        for cwd in (self.tmp, alias):
            with self.subTest(cwd=cwd):
                result = subprocess.run(["sh", "-c", command], cwd=cwd, env=dict(self.env, PWD=str(cwd)),
                                        text=True, capture_output=True, timeout=30)
                self.assertClean((result.returncode, result.stdout, result.stderr))

    def test_scoped_setup_and_migration_never_access_the_home_list(self):
        registry = Path(self.home, ".agents/context-workbench-roots.txt")
        self.write(registry, "/private user root\n")
        for existing in (False, True):
            with self.subTest(existing=existing):
                project = Path(self.path("existing" if existing else "new"))
                source = self.project_source(project)
                if existing:
                    self.write(project / "AGENTS.md", "# Existing instructions\n")
                    self.assertError(self.command_without_path_access(source, "bin/context-init", registry,
                                                                      "--within", project, "--standalone", project),
                                     "project install first")
                    self.assert_done(self.command_without_path_access(source, "install", registry, "--project",
                                                                     project, "--standalone"))
                result = self.command_without_path_access(source, "bin/context-init", registry,
                                                          "--within", project, "--standalone", project)
                output = self.assert_done(result)
                self.assertIn("known roots: registration disabled", output)
                self.assertTrue((project / "context/README.md").is_file())

    def test_named_audit_never_accesses_the_selected_list(self):
        project = Path(self.path("project"))
        source = self.project_source(project)
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
        self.record_verification(project)
        inventory = Path(self.path("inventory"))
        registry = inventory / "roots.txt"
        self.write(registry, "/different project\n")
        args = ("--within", project, "--within", inventory, "--roots-file", registry)
        result = self.command_without_path_access(source, "bin/context-audit", registry, *args, project)
        output = self.assert_done(result)
        self.assertIn(f"Checking root {str(project)!r}", output)
        code, out, err = self.command_without_path_access(source, "bin/context-audit", registry, *args)
        self.assertNotEqual(code, 0, out + err)
        self.assertIn("accessed forbidden registry", err)

    def test_project_refresh_shows_private_changes_only_on_request(self):
        from difflib import unified_diff
        from test_upgrades import PR53_BLOCK, V05_BLOCK, V05_PREFIX
        from workbench_scope import plain_basis_range, project_block

        for tracked in (False, True):
            with self.subTest(tracked=tracked):
                root = Path(self.path("tracked" if tracked else "plain"))
                source = self.project_source(root)
                if tracked:
                    self.git(root, "init", "-q")
                    self.write(root / ".git/info/exclude", "/tools/\n")
                project = ("install", "--project", root)
                preview = (*project, "--check-upgrade", "--within", root)
                self.assert_done(self.local_command(source, *project, "--standalone"))
                self.assert_done(self.local_command(source, "bin/context-init", "--within", root, root))
                self.record_verification(root)
                body = root / "WORKBENCH.md"
                pointer = (root / "AGENTS.md").read_bytes()
                field = f"verified v0.{self.latest}.0".encode()
                incoming = body.read_bytes().replace(field, b"verified v0.5.0", 1) + b"\nKeep my local rule.\r\n"
                first = incoming.split(b"\n", 1)[0]
                tail = incoming.split(project_block(source).encode(), 1)[1]
                old_block = V05_BLOCK if tracked else PR53_BLOCK
                previous = first + b"\n" + (V05_PREFIX.partition("\n")[2] + old_block).encode() + tail
                self.assertNotEqual(incoming, previous)
                body.write_bytes(previous)
                if tracked:
                    self.git(root, "add", "WORKBENCH.md", "AGENTS.md")
                    self.git(root, "add", ".gitignore", "CLAUDE.md", "context")
                    self.git(root, "commit", "-qm", "Before shared rules change")
                    clone = Path(self.path("fresh"))
                    self.git(root, "clone", "-q", str(root), str(clone))
                    for action in (("--check-upgrade", "--diff"), ("--update-rules",),
                                   ("--standalone", "--update-rules")):
                        self.assertError(self.local_command(source, "install", "--project", clone, *action),
                                         "unconfirmed")
                        self.assertFalse((clone / ".agents").exists())
                        self.assertEqual(self.git(clone, "status", "--porcelain", "--ignored"), "")
                self.assertEqual(self.local_command(source, *project, "--check")[0], 1)
                self.assertError(self.local_command(source, *project), "--update-rules")
                diff = self.assert_done(self.local_command(source, *preview, "--diff"))
                self.assertIn("+++ proposed/WORKBENCH.md", diff)
                def visible(data):
                    text = data.decode()
                    span = plain_basis_range(text)
                    if span:
                        text = text[:span[0]] + text[span[1]:]
                    return [repr(line) for line in text.splitlines(keepends=True)]
                expected = unified_diff(visible(previous), visible(incoming), "current/WORKBENCH.md",
                                        "proposed/WORKBENCH.md", n=0, lineterm="")
                self.assertIn("\n".join(expected) + "\n", diff)
                self.assertNotIn("Parent rules: standalone", diff)
                self.assertEqual(body.read_bytes(), previous)

                private = "Private override λ\n".encode()
                edited = previous.replace(b"## Choosing", private + b"## Choosing", 1)
                body.write_bytes(edited)
                for command in (preview, ("bin/context-audit", "--check-upgrade", "--within", root, root)):
                    summary = self.assertProblems(self.local_command(source, *command), "edited project rules")
                    self.assertIn("--diff", summary)
                    self.assertNotIn("Private override", summary)
                diff = self.assertProblems(self.local_command(source, *preview, "--diff"), "replacement blocked")
                self.assertIn("-" + repr(private.decode()), diff)
                self.assertNotIn("Parent rules: standalone", diff)
                self.assertError(self.local_command(source, *project, "--update-rules"), "edited project rules")
                self.assertEqual(body.read_bytes(), edited)
                self.assertError(self.local_command(source, *project), "--update-rules")
                self.assertEqual(body.read_bytes(), edited)

                # The owner moved the local rule out. Review that input before applying.
                body.write_bytes(previous + private)
                self.assert_done(self.local_command(source, *preview, "--diff"))
                self.assert_done(self.local_command(source, *project, "--update-rules"))
                self.assertEqual(body.read_bytes(), incoming + private)
                self.assertEqual((root / "AGENTS.md").read_bytes(), pointer)
                self.assertClean(self.local_command(source, *project, "--check"))
                repeat = self.assert_done(self.local_command(source, *preview, "--diff"))
                self.assertIn("WORKBENCH.md: no changes", repeat)
                self.assertNotIn("Private override", repeat)

    def test_starter_requires_matching_rules(self):
        from test_upgrades import PR53_BLOCK
        from workbench_scope import project_block

        root = Path(self.path("starter"))
        source = self.project_source(root)
        project = ("install", "--project", root)
        init = ("bin/context-init", "--within", root, root)
        self.assert_done(self.local_command(source, *project, "--standalone"))
        body = root / "WORKBENCH.md"
        current = body.read_bytes()
        old = current.replace(project_block(source).encode(), PR53_BLOCK.encode())
        self.assertNotEqual(current, old)
        body.write_bytes(old)
        before = set(root.iterdir())
        preview = self.assert_done(self.local_command(source, *project, "--check-upgrade", "--diff"))
        self.assertIn("Setup before context-init", preview)
        self.assertIn("+++ proposed/WORKBENCH.md", preview)
        self.assertNotIn("Final field", preview)
        self.assertError(self.local_command(source, *init), "unchanged project installation")
        self.assertEqual(set(root.iterdir()), before)
        self.assertEqual(body.read_bytes(), old)
        self.assert_done(self.local_command(source, *project, "--update-rules"))
        self.assertEqual(body.read_bytes(), current)
        self.assert_done(self.local_command(source, *init))
        self.assertClean(self.local_command(source, *project, "--check"))

    def test_scaffold_is_independent_of_install_order(self):
        for git in (False, True):
            with self.subTest(git=git):
                project = Path(self.path("git project" if git else "plain project"))
                project.mkdir()
                source = self.project_source(project)
                if git:
                    self.git(project, "init", "-q")
                    # Keep the custom source private with a local exclude.
                    self.write(project / ".git/info/exclude", "/tools/\n")
                self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
                self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
                first = tuple((project / name).read_bytes() for name in ("WORKBENCH.md", "AGENTS.md", "CLAUDE.md"))
                checkpoint = b"standard: .agents/context-workbench/standard.md"
                self.assertTrue(first[0].splitlines()[0].endswith(checkpoint))
                self.assert_done(self.local_command(source, "install", "--project", project, "--check"))
                self.assert_done(self.local_command(project / ".agents/context-workbench", "bin/context-init",
                                                    project))
                self.assertFalse(Path(self.home, ".agents/context-workbench-roots.txt").exists())
                shutil.rmtree(project)
                source = self.project_source(project)
                if git:
                    self.git(project, "init", "-q")
                    self.write(project / ".git/info/exclude", "/tools/\n")
                self.assert_done(self.local_command(source, "bin/context-init", "--within", project,
                                                    "--standalone", project))
                self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
                second = tuple((project / name).read_bytes() for name in ("WORKBENCH.md", "AGENTS.md", "CLAUDE.md"))
                self.assertTrue(second[0].splitlines()[0].endswith(checkpoint))
                self.assertEqual(first, second)
                self.assert_done(self.local_command(source, "install", "--project", project, "--check"))
                shutil.rmtree(project)

    def test_registration_denied_keeps_local_migration(self):
        project = Path(self.path("project"))
        instructions = "# My existing instructions\n"
        self.write(project / "AGENTS.md", instructions)
        private_list = Path(self.path("outside", "roots.txt"))
        self.write(private_list, "existing private information\n")
        source = self.project_source(project)
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        code, out, err = self.local_command(source, "bin/context-init", "--within", project,
                                            "--standalone", "--roots-file", private_list, project)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("outside the permitted directories", out)
        self.assertTrue((project / "AGENTS.md").read_text().endswith(instructions))
        self.assertTrue((project / "context/README.md").is_file())
        self.assertEqual(private_list.read_text(), "existing private information\n")
        self.assertFalse(Path(self.home, ".agents/context-workbench-roots.txt").exists())

    def test_explicit_git_init_rejects_tracked_installation_material(self):
        for slot in ("record", "anchor", "source"):
            with self.subTest(slot=slot):
                project = Path(self.path(slot))
                source = self.project_source(project)
                self.git(project, "init", "-q")
                if slot == "record":
                    conflict = project / ".agents/context-workbench-local.md"
                    conflict.parent.mkdir()
                    conflict.write_bytes(b"\xff")
                elif slot == "anchor":
                    conflict = project / ".agents/context-workbench"
                    conflict.parent.mkdir()
                    conflict.symlink_to(source)
                else:
                    conflict = source / "CHANGELOG.md"
                self.git(project, "add", "-f", str(conflict))
                result = self.local_command(source, "bin/context-init", "--within", project,
                                            "--standalone", project)
                self.assertError(result, f"{conflict}: tracked by Git")
                for name in ("AGENTS.md", "CLAUDE.md", "context", "logs"):
                    self.assertFalse((project / name).exists())

    def test_explicit_git_init_checks_ignore_before_decoding_record(self):
        project = Path(self.path("project"))
        source = self.project_source(project)
        self.git(project, "init", "-q")
        self.write(project / "parent.md", "# Parent rules\n")
        record = project / ".agents/context-workbench-local.md"
        record.parent.mkdir()
        record.write_bytes(b"\xff")
        command = ("bin/context-init", "--within", project, "--parent-rules", "parent.md", project)
        self.assertError(self.local_command(source, *command), f"{record}: private placement record must be ignored")
        self.write(project / ".gitignore", "/.agents/context-workbench-local.md\n")
        self.assertError(self.local_command(source, *command), f"{record}: 'utf-8' codec")
        self.assertFalse((project / "context").exists())
        self.assertEqual(record.read_bytes(), b"\xff")

    def test_only_project_startup(self):
        for migrate in (False, True):
            project = Path(self.path("legacy" if migrate else "fresh"))
            source = self.project_source(project, ".agents/context-workbench")
            if migrate:
                (project / "context").mkdir()
                (project / "context/README.md").write_text("---\nstatus: active\n---\n")
                (project / "AGENTS.md").write_text(
                    f"Context root: {project} · standard: .agents/context-workbench/standard.md\n")
                before = (project / "AGENTS.md").read_bytes()
                for args in (("install", "--project", project, "--standalone", "--update-rules"),
                             ("bin/context-init", "--within", project, "--standalone", project)):
                    self.assertError(self.local_command(source, *args), "v0.5.0")
                    self.assertEqual((project / "AGENTS.md").read_bytes(), before)
                    self.assertFalse((project / "WORKBENCH.md").exists())
                continue
            self.assert_done(self.local_command(source, "install", "--project", project,
                                                "--standalone", "--update-rules"))
            self.assert_done(self.local_command(source, "bin/context-init", project))
            version = (project / "WORKBENCH.md").read_text()
            self.assertIn("## Workbench installed in this project", version)
            self.assertIn("Requires Workbench: v0.6", version)
            self.assertIn('--within "$project"', version)
            self.assertNotIn("~/.agents/", version)
            self.assertNotIn("### Personal installation", version)
            self.assertNotIn("Step 1 ·", version)
            self.assertEqual(version.count("bin/context-root"), 1)
            self.assertIn("--compatibility", version)
            self.assertIn("after compaction", version)
            text = " ".join(version.split())
            before_discovery = text.split("bin/context-root", 1)[0]
            self.assertRegex(before_discovery, r"--chain.*--compatibility.*stop and offer to update")
            self.assertIn("only instructions, placement, discovery, index and assignment", text)
            self.assertIn("search for task files, even by name, or list directory trees", text)
            self.assertIn("No routine network lookup", text)
            self.assertRegex(text,
                             r"confirmed stale project path pause Workbench"
                             r".*Read current parent rules or confirm none apply"
                             r".*permitted independent work continue without Workbench commands or a version result")

    def test_init_first_existing_project_rules(self):
        project = Path(self.path("existing"))
        source = self.project_source(project, ".agents/context-workbench")
        path = project / "AGENTS.md"
        path.write_text("# My rules\n")
        self.assertError(self.local_command(source, "bin/context-init", "--within", project,
                                            "--standalone", project), "project install first")
        self.assertFalse((project / "context").exists())
        self.assertEqual(path.read_text(), "# My rules\n")
        marker = f"Context root: {project} · standard: .agents/context-workbench/standard.md"
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone", "--update-rules"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
        self.assertIn("# My rules", path.read_text())
        self.assertTrue((project / "WORKBENCH.md").read_text().startswith(marker + "\n"))

    def test_plain_move_requires_new_placement_and_keeps_checkpoint(self):
        project = Path(self.path("old workspace"))
        new_project = Path(self.path("moved workspace"))
        rel = ".agents/context-workbench"
        source = self.project_source(project, rel)
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", project))
        self.record_verification(project)
        marker = (project / "WORKBENCH.md").read_text().splitlines()[0]
        project.rename(new_project)
        source = new_project / rel
        code, out, err = self.local_command(source, "bin/context-init", new_project)
        self.assertEqual(code, 2, out + err)
        self.assertIn("unconfirmed", err)
        self.assert_done(self.local_command(source, "install", "--project", new_project, "--standalone"))
        output = self.assert_done(self.local_command(source, "bin/context-init", new_project))
        self.assertIn(marker.replace(str(project), str(new_project)), output)
        self.assertIn("keeping its version field or legacy number", output)
        self.assertEqual((new_project / "WORKBENCH.md").read_text().splitlines()[0], marker)

    def test_registration_requires_a_private_git_path(self):
        project = Path(self.path("git project"))
        source = self.project_source(project)
        self.git(project, "init", "-q")
        path = project / "private/roots.txt"
        command = ("bin/context-init", "--within", project, "--standalone", "--roots-file", path, project)
        output = self.assert_done(self.local_command(source, *command))
        self.assertIn("registration omitted", output)
        self.assertFalse(path.exists())
        self.write(project / ".gitignore", "/private/roots.txt\n")
        output = self.assert_done(self.local_command(source, *command))
        self.assertIn("known roots: added", output)
        self.assertEqual(path.read_text(), f"{project}\n")
        self.git(project, "add", "-f", str(path))
        output = self.assert_done(self.local_command(source, *command))
        self.assertIn("registration omitted", output)
        self.assertEqual(path.read_text(), f"{project}\n")

    def test_concurrent_first_registration_and_repeated_append(self):
        roots = [Path(self.path(f"project-{i}")) for i in range(4)]
        path = Path(self.path("private", "roots.txt"))
        for root in roots:
            root.mkdir()
            self.assertEqual(self.run_bin("context-init", "--roots-file", "none", root)[0], 0)

        def register(root):
            return self.run_bin("context-init", "--roots-file", path, root)

        with ThreadPoolExecutor(max_workers=8) as workers:
            for result in workers.map(register, roots * 3):
                self.assert_done(result)
        self.assertCountEqual(path.read_text().splitlines(), list(map(str, roots)))

    def registration_project(self):
        project = self.path("project")
        os.mkdir(project)
        self.assert_done(self.run_bin("context-init", "--roots-file", "none", project))
        return project

    def test_registration_uses_a_writable_exclusive_lock_and_checks_the_path(self):
        project = self.registration_project()
        runner = """
import errno
import fcntl
import os
from pathlib import Path
import runpy
import sys

replace_on_lock, registry = sys.argv[1:3]
path = Path(registry)
flock = fcntl.flock

def nfs_flock(stream, operation):
    fd = stream.fileno()
    mode = fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_ACCMODE
    if operation == fcntl.LOCK_EX and mode == os.O_RDONLY:
        raise OSError(errno.EBADF, "exclusive lock requires a writable descriptor")
    if ((replace_on_lock == "shared" and operation == fcntl.LOCK_SH)
            or (replace_on_lock == "exclusive" and operation == fcntl.LOCK_EX)):
        path.rename(path.with_suffix(".saved"))
        path.write_text("/replacement root\\n")
    if replace_on_lock == "listed" and operation == fcntl.LOCK_EX:
        # Model a second registrar writing before the first takes its exclusive lock.
        with path.open("a", encoding="utf-8") as other:
            other.write(f"\\n{sys.argv[-1]}\\n")
    return flock(stream, operation)

fcntl.flock = nfs_flock
sys.argv = sys.argv[3:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        for replace_on_lock in ("never", "listed", "shared", "exclusive"):
            with self.subTest(replace_on_lock=replace_on_lock):
                path = Path(self.path(replace_on_lock, "roots.txt"))
                path.parent.mkdir()
                before = ("\ufeff" + (project if replace_on_lock == "shared" else "/existing root")).encode()
                path.write_bytes(before)
                result = subprocess.run(
                    [sys.executable, "-IB", "-c", runner, replace_on_lock, path,
                     self.bin + "/context-init", "--roots-file", path, project],
                    cwd=self.tmp, env=self.env, text=True, capture_output=True, timeout=30,
                )
                output = self.assert_done((result.returncode, result.stdout, result.stderr))
                if replace_on_lock == "never":
                    self.assertIn("known roots: added", output)
                    self.assertEqual(path.read_bytes(), before + f"\n{project}\n".encode())
                elif replace_on_lock == "listed":
                    self.assertIn("known roots: already on", output)
                    self.assertEqual(path.read_bytes(), before + f"\n{project}\n".encode())
                else:
                    self.assertIn("the list changed during registration", output)
                    self.assertEqual(path.read_bytes(), b"/replacement root\n")
                    self.assertEqual(path.with_suffix(".saved").read_bytes(), before)

    @unittest.skipIf(os.geteuid() == 0, "root bypasses ordinary file permissions")
    def test_registration_reads_before_writing_and_skips_already_listed_root(self):
        project = self.registration_project()
        path = Path(self.path("private", "roots.txt"))
        self.write(path, f"{project}\n")
        path.chmod(0o400)
        out = self.assert_done(self.run_bin("context-init", "--roots-file", path, project))
        self.assertIn("known roots: already on", out)
        path.chmod(0o200)
        out = self.assert_done(self.run_bin("context-init", "--roots-file", path, project))
        self.assertIn("add " + project, out)
        path.chmod(0o600)
        self.assertEqual(path.read_text(), f"{project}\n")

    def assert_audited_roots(self, output, *roots):
        checks = [line for line in output.splitlines() if line.startswith("Checking root ")]
        self.assertEqual(checks, [f"Checking root {str(root)!r}" for root in roots])
        self.assertIn("All-roots coverage: complete", output)

    def test_saved_personal_roots_choice_and_one_call_override(self):
        source = Path(self.agents)
        shutil.copy2(SOURCE / "install", source)
        shutil.copy2(SOURCE / "rules.md", source)
        shutil.copytree(SOURCE / "skills", source / "skills")
        self.assert_done(self.local_command(source, "install"))
        project = self.registration_project()
        legacy = Path(self.home, ".agents", "context-workbench-roots.txt")
        legacy.write_text(f"{project}\n")
        chosen = Path(self.path("chosen.txt"))
        override = Path(self.path("override.txt"))
        show = ("install", "--show-roots-file")
        self.assertEqual(self.assert_done(self.local_command(source, *show)).strip(), str(legacy))
        self.assert_done(self.local_command(source, "install", "--roots-file", chosen))
        self.assertEqual(self.assert_done(self.local_command(source, *show)).strip(), str(chosen))
        self.assert_done(self.run_bin("context-init", project))
        self.assert_done(self.run_bin("context-init", "--roots-file", override, project))
        for path in (legacy, chosen, override):
            self.assertEqual(path.read_text(), f"{project}\n")
        audit = self.run_bin("context-audit")
        self.assertIn(f"Known roots from {chosen}: 1", audit[1])
        self.assert_done(self.local_command(source, "install", "--roots-file", "none"))
        self.assertEqual(self.run_bin("context-audit")[0], 2)
        audit = self.run_bin("context-audit", "--roots-file", override)
        self.assertIn(f"Known roots from {override}: 1", audit[1])
        self.assertEqual(self.assert_done(self.local_command(source, *show)).strip(), "none")
        self.assert_done(self.local_command(source, "install", "--reset-roots-file"))
        self.assertEqual(self.assert_done(self.local_command(source, *show)).strip(), str(legacy))
        self.assertEqual(chosen.read_text(), f"{project}\n")
        custom = self.project_source(Path(self.path("custom")))
        code, out, err = self.local_command(custom, *show)
        self.assertEqual((code, out.strip()), (0, str(legacy)), out + err)
        self.assertIn(str(custom.parent / "context-workbench-roots.txt"), err)
        self.assert_done(self.local_command(source, "install", "--roots-file", chosen))
        self.assert_done(self.local_command(source, "install", "--uninstall"))
        self.assert_done(self.local_command(source, "install"))
        self.assertEqual(self.assert_done(self.local_command(source, *show)).strip(), str(chosen))

    def test_saved_project_roots_use_install_binding_and_hide_other_entries(self):
        source = self.project_source(Path(self.path("shared-source")))
        first, second = (Path(self.path(name)) for name in ("first", "second"))
        for project in (first, second):
            project.mkdir()
            self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
            self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
            self.record_verification(project)
            self.assertEqual(self.assert_done(self.local_command(
                source, "install", "--project", project, "--show-roots-file")).strip(), "none")
        legacy = Path(self.home, ".agents", "context-workbench-roots.txt")
        legacy.write_text("/private personal root\n")
        personal_list = Path(self.path("another private list.txt"))
        personal_list.write_text("/saved personal root\n")
        self.assert_done(self.local_command(source, "install", "--roots-file", personal_list))
        outside = "/private unrelated project"
        first_list = first / "roots.txt"
        second_list = second / "roots.txt"
        for project, chosen in ((first, first_list), (second, second_list)):
            self.assert_done(self.local_command(source, "install", "--project", project, "--roots-file", chosen))
            self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
            self.assertEqual(chosen.read_text(), f"{project}\n")
        first_list.write_text(f"{first}\n{outside}\n")
        result = self.local_command(first / ".agents/context-workbench", "bin/context-audit",
                                    "--within", second, "--within", first, cwd=second)
        self.assertEqual(result[0], 2, result[1] + result[2])
        self.assertIn(f"Checking root {str(first)!r}", result[1])
        self.assertIn("incomplete (1 entries unchecked)", result[1])
        for hidden in (str(second_list), outside, str(legacy), str(personal_list), "/saved personal root"):
            self.assertNotIn(hidden, result[1] + result[2])
        ambiguous = self.local_command(source, "bin/context-audit", "--within", first, "--within", second)
        self.assertEqual(ambiguous[0], 2, ambiguous[1] + ambiguous[2])
        self.assertIn("ambiguous project binding", ambiguous[1])
        self.assertNotIn("Known roots from", ambiguous[1])
        before = first_list.read_bytes(), second_list.read_bytes()
        disabled = self.assert_done(self.local_command(
            source, "bin/context-init", "--within", first, "--within", second, first))
        self.assertIn("registration disabled; saved choice unavailable (ambiguous project binding", disabled)
        self.assertEqual((first_list.read_bytes(), second_list.read_bytes()), before)
        unbound = self.local_command(source, "bin/context-audit", cwd=first)
        self.assertEqual(unbound[0], 2, unbound[1] + unbound[2])
        self.assertIn("run from the installed project path or name its scope", unbound[1])
        self.assertNotIn("Known roots from", unbound[1])
        for output in (ambiguous, unbound):
            for hidden in (str(first_list), str(second_list), str(personal_list), "/saved personal root"):
                self.assertNotIn(hidden, output[1] + output[2])
        installed_second = second / ".agents/context-workbench"
        result = self.assert_done(self.local_command(installed_second, "bin/context-audit", cwd=first))
        self.assert_audited_roots(result, second)
        self.assertIn(str(second_list), result)
        first_list.chmod(0o400)
        try:
            readonly = self.assert_done(self.local_command(source, "bin/context-init", "--within", first, first))
            self.assertIn("known roots: already on", readonly)
        finally:
            first_list.chmod(0o600)
        inventory = Path(self.path("shared inventory"))
        inventory.mkdir()
        shared = inventory / "roots.txt"
        shared.write_text(f"{first}\n{second}\n")
        for project, other in ((first, second), (second, first)):
            self.assert_done(self.local_command(source, "install", "--project", project, "--roots-file", shared))
            installed = project / ".agents/context-workbench"
            code, out, err = self.local_command(
                installed, "bin/context-audit", "--within", project, "--within", inventory, cwd=source,
            )
            self.assertEqual((code, err), (2, ""), out + err)
            self.assertIn(f"Checking root {str(project)!r}", out)
            self.assertIn("incomplete (1 entries unchecked)", out)
            self.assertNotIn(str(other), out)
        self.assert_done(self.local_command(source, "install", "--project", first, "--roots-file", second_list))
        denied = self.assert_done(self.local_command(source, "bin/context-init", "--within", first, first))
        self.assertIn("outside the permitted directories", denied)
        self.assertEqual(second_list.read_text(), f"{second}\n")
        self.assertEqual(legacy.read_text(), "/private personal root\n")
        self.assertEqual(personal_list.read_text(), "/saved personal root\n")
        self.assert_done(self.local_command(source, "install", "--project", first, "--uninstall"))
        self.assert_done(self.local_command(source, "install", "--project", first, "--standalone"))
        self.assertEqual(self.assert_done(self.local_command(
            source, "install", "--project", first, "--show-roots-file")).strip(), str(second_list))
        self.assertEqual(
            self.local_command(source, "bin/context-root", "--within", second, second, cwd=first),
            (0, f"{second}\n", ""),
        )

    def test_project_roots_settings_refuse_links_and_tracked_records(self):
        project = Path(self.path("project"))
        project.mkdir()
        self.git(project, "init", "-q")
        source = self.project_source(Path(self.path("shared-source")))
        command = ("install", "--project", project)
        self.assert_done(self.local_command(source, *command, "--standalone"))
        chosen = project / "roots.txt"
        self.assert_done(self.local_command(source, *command, "--roots-file", chosen))
        record = project / f".agents/workbench-roots-settings/{os.geteuid()}"
        self.assertEqual(record.stat().st_mode & 0o777, 0o600)
        self.git(project, "add", "-f", str(record))
        self.assertError(self.local_command(source, *command, "--roots-file", "none"), "untracked and ignored")
        self.git(project, "rm", "-f", "--cached", str(record))
        saved = record.with_suffix(".saved")
        record.rename(saved)
        record.symlink_to(saved)
        self.assertError(self.local_command(source, *command, "--reset-roots-file"), "invalid private settings file")
        self.assertTrue(record.is_symlink())
        self.assertFalse(chosen.exists())

    def check_audit_budget(self, source, root, *scope):
        """Audit reports and forwards the selected limit to lint in both modes."""
        self.set_config("project_doc_max_bytes = 1\n")
        args = ("bin/context-audit", *scope)
        out = self.assert_done(self.local_command(source, *args, root))
        self.assertIn("budget: 32,768 bytes", out)
        self.assertIn("No lint findings", out)
        result = self.local_command(source, *args, "--budget-bytes", "32", root)
        self.assertProblems(result, "budget: 32 bytes", "over the budget (32)")

    def test_central_personal_audit_isolates_default_and_explicit_inventories(self):
        source = Path(self.agents)
        shutil.copytree(SOURCE / "skills", source / "skills")
        for name in ("install", "rules.md"):
            shutil.copy2(SOURCE / name, source / name)
        self.git(source, "init", "-q")
        self.git(source, "add", "-A")
        self.git(source, "commit", "-q", "-m", "fixture")
        self.assert_done(self.local_command(source, "install", cwd=source))
        inventories = [
            (Path(self.home, ".agents/context-workbench-roots.txt"), ()),
            (Path(self.path("other inventory", "roots.txt")),
             ("--roots-file", Path(self.path("other inventory", "roots.txt")))),
        ]
        other_roots = []
        for index, (inventory, args) in enumerate(inventories):
            a, b = [Path(self.path(f"inventory-{index}-{name}")) for name in ("a", "b")]
            for root in (a, b):
                root.mkdir()
            for root in (a, b, a):
                self.assert_done(self.local_command(source, "bin/context-init", *args, root, cwd=source))
            self.assertEqual(inventory.read_text().splitlines(), [str(a), str(b)])
            for root in (a, b):
                self.record_verification(root)
            other_roots.append((a, b))
        for (inventory, args), roots in zip(inventories, other_roots):
            result = self.assert_done(self.local_command(source, "bin/context-audit", *args, cwd=source))
            self.assert_audited_roots(result, *roots)
            self.assertIn("Lint budget: 32,768 bytes", result.splitlines())
            self.assertEqual(result.count("No installation findings"), 1)
            self.assertIn("Known roots from ", result)

        self.check_audit_budget(source, other_roots[0][0])

    def test_edited_project_rules_are_a_finding_and_missing_placement_is_unavailable(self):
        source = self.project_source(Path(self.path("tools")))
        project = self.make_repo(Path(self.path("project")), {"README": "project\n"})
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
        self.record_verification(project)
        body = project / "WORKBENCH.md"
        changed = body.read_text().replace("## Choosing", "Private edit\n## Choosing", 1)
        self.assertIn("Private edit", changed)
        body.write_text(changed)
        for command in [("install", "--project", project, "--check"),
                        ("bin/context-audit", "--within", project, project)]:
            with self.subTest(command=command):
                code, out, err = self.local_command(source, *command)
                self.assertEqual((code, err), (1, ""), out + err)
                self.assertIn("edited project rules", out)
                self.assertNotIn("Private edit", out)
                self.assertNotIn("Unavailable", out)
                self.assertEqual(body.read_text(), changed)
        (project / ".agents/context-workbench-local.md").unlink()
        self.assertEqual(self.local_command(source, "install", "--project", project, "--check")[0], 2)
        self.assertEqual(self.local_command(source, "bin/context-audit", "--within", project, project)[0], 2)

    def test_overlapping_folders_keep_the_same_placement_and_chain(self):
        source = self.project_source(Path(self.path("tools")))
        project = Path(self.path("project"))
        project.mkdir()
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        child = project / "part"
        child.mkdir()
        for initialized in (False, True):
            if initialized:
                self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
                self.make_root(child, checkpoint=4)
            for flags in ((), ("--chain",)):
                with self.subTest(initialized=initialized, flags=flags):
                    query = ("bin/context-root", *flags, "--within", project)
                    expected = self.assert_done(self.local_command(source, *query, child))
                    if not flags:
                        self.assertEqual(expected, f"{child}\n" if initialized else "")
                    else:
                        self.assertIn("Placement: standalone", expected)
                        roots = [line for line in expected.splitlines() if line.startswith("Root: ")]
                        self.assertEqual(roots, [f"Root: {project}", f"Root: {child}"] if initialized else [])
                    result = self.assert_done(self.local_command(source, *query, "--within", child, child))
                    self.assertEqual(result.replace(f"Within: {child}\n", ""), expected)

    def test_scoped_submodule_uses_the_containing_checkout(self):
        source = self.project_source(Path(self.path("tools")))
        repo = self.make_repo(Path(self.path("main project")), {"README": "project\n"})
        child = self.make_repo(self.path("child"), {"data/file": "sample\n"})
        linked = Path(self.path("linked project"))
        self.git(repo, "-c", "protocol.file.allow=always", "submodule", "add", "-q", child, "a/sub")
        self.git(repo, "commit", "-qm", "Record submodule")
        self.git(repo, "worktree", "add", "-q", "--detach", linked)
        self.git(linked, "-c", "protocol.file.allow=always", "submodule", "update", "--init", "-q")
        self.assert_done(self.local_command(source, "install", "--project", repo, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", repo, repo))
        self.record_verification(repo)
        sub = linked / "a/sub"
        task = sub / "data"
        allowed = ("--within", linked, "--within", repo)
        # Never follow a context marker above the submodule's metadata.
        self.make_root(Path(self.git(sub, "rev-parse", "--absolute-git-dir").strip()).parent)
        for program, flags in (("bin/context-root", ()), ("bin/context-root", ("--chain",)),
                               ("bin/context-lint", ()), ("bin/context-audit", ()),
                               ("bin/context-audit", ("--check-upgrade",))):
            with self.subTest(program=program, flags=flags, permitted=False):
                code, out, err = self.local_command(source, program, *flags, "--within", linked, task)
                self.assertEqual(code, 2, (out, err))
                self.assertIn("outside the permitted", err)
                self.assertIn(str(repo), err)
                self.assertIn(str(linked), err)
                self.assertIn("normal Git behavior", err)
                self.assertNotIn("Checking root", out)
                if program != "bin/context-audit":
                    self.assertEqual(out, "")
            with self.subTest(program=program, flags=flags, permitted=True):
                out = self.assert_done(self.local_command(source, program, *flags, *allowed, task))
                if program == "bin/context-audit":
                    self.assertIn(f"Checking root {str(repo)!r}", out)
                elif program == "bin/context-lint":
                    self.assertEqual(out, "")
                elif flags:
                    self.assertEqual([s for s in out.splitlines() if s.startswith("Root: ")],
                                     [f"Root: {repo}"])
                    self.assertIn(f"Read: {repo}/WORKBENCH.md", out)
                    self.assertIn(f"Task root: {repo}\n", out)
                    self.assertIn(f"Project installation: {source}\n", out)
                    self.assertIn(f"Within: {linked}\n", out)
                    self.assertNotIn(self.home, out)
                else:
                    self.assertEqual(out, f"{repo}\n")
            for narrow in (sub, sub.parent):
                with self.subTest(program=program, flags=flags, overlap=narrow):
                    repeated = self.local_command(source, program, *flags, "--within", narrow, *allowed, task)
                    extra_scope = f"Within: {narrow}\n" if flags == ("--chain",) else ""
                    self.assertEqual(self.assert_done(repeated), out.replace(
                        f"Within: {linked}\n", extra_scope + f"Within: {linked}\n"))

        # An ordinary subfolder is allowed too. A separate project installed
        # there, even before initialization, keeps its own placement.
        inner = repo / "scratch"
        inner.mkdir()
        overlap = ("--within", inner, "--within", repo, inner)
        self.assertEqual(self.local_command(source, "bin/context-root", *overlap), (0, f"{repo}\n", ""))
        self.assertClean(self.local_command(source, "bin/context-lint", *overlap))
        self.assert_done(self.local_command(source, "install", "--project", inner, "--standalone"))
        self.assertEqual(self.local_command(source, "bin/context-root", *overlap), (0, "", ""))
        self.assertError(self.local_command(source, "bin/context-lint", *overlap), "not in a context root")

        # A linked checkout of the submodule needs the original checkout too.
        extra = Path(self.path("linked submodule"))
        self.git(sub, "worktree", "add", "-q", "--detach", extra)
        nested = ("--within", extra, *allowed)
        self.assertEqual(self.local_command(source, "bin/context-root", *nested, extra),
                         (0, f"{repo}\n", ""))
        self.assertClean(self.local_command(source, "bin/context-lint", *nested, extra))
        self.assertError(self.local_command(source, "bin/context-root", "--within", extra,
                                            "--within", repo, extra), "outside the permitted")
        # A physical ancestor alone cannot establish a Git relationship.
        other = self.make_repo(linked / "unrelated", {"file": "other\n"})
        self.assertError(self.local_command(source, "bin/context-root", *allowed, other),
                         "parent rules unconfirmed")
        self.make_root(sub)
        self.write(sub / "AGENTS.md", self.marker(".") + "\n")
        self.assertEqual(self.local_command(source, "bin/context-root", *allowed, task),
                         (0, f"{sub}\n", ""))
        self.assertEqual(self.local_command(source, "bin/context-root", *nested, extra),
                         (0, f"{sub}\n", ""))

    def test_central_scoped_audit_checks_projects_sharing_one_source(self):
        source = self.project_source(Path(self.path("shared")), "Workbench")
        inventory_dir = Path(self.path("lists"))
        inventory_dir.mkdir()
        inventory, other = [inventory_dir / name for name in ("roots.txt", "other.txt")]
        a, b, c = [Path(self.path(name)) for name in ("a", "b", "c")]
        for root in (a, b, c):
            root.mkdir()
            self.assert_done(self.local_command(source, "install", "--project", root, "--standalone", cwd=source))
        for root, selected in ((a, inventory), (b, inventory), (a, inventory), (c, other)):
            self.assert_done(self.local_command(source, "bin/context-init", "--within", root,
                                                "--within", inventory_dir, "--roots-file", selected, root, cwd=source))
        self.assertEqual(inventory.read_text().splitlines(), [str(a), str(b)])
        for root in (a, b, c):
            self.record_verification(root)
        audit = ("bin/context-audit", "--within", a, "--within", b, "--within", c, "--within", inventory_dir)
        result = self.assert_done(self.local_command(source, *audit, "--roots-file", inventory, cwd=source))
        self.assert_audited_roots(result, a, b)
        self.assertEqual(result.count("No installation findings"), 2)
        self.assertIn(f"Known roots from {inventory}: 2", result)
        result = self.assert_done(self.local_command(source, *audit, "--roots-file", other, cwd=source))
        self.assert_audited_roots(result, c)
        self.assertEqual(result.count("No installation findings"), 1)
        self.assertFalse(Path(self.home, ".agents/context-workbench-roots.txt").exists())

    def test_audit_keeps_project_wiring_separate_from_root_checks(self):
        project = Path(self.path("project"))
        source = self.project_source(project, ".agents/context-workbench")
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        audit = ("bin/context-audit", "--within", project, project)
        code, out, err = self.local_command(source, *audit)
        self.assertEqual((code, err), (2, ""), out + err)
        self.assertIn("No context root found", out)
        self.assertEqual(out.count("No installation findings"), 1)
        self.assertNotIn("Audit result:", out)

        self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
        self.record_verification(project)
        (source / "install").write_text("#!/bin/sh\necho 'unexpected wiring output'\n")
        code, out, err = self.local_command(source, *audit)
        self.assertEqual((code, err), (2, ""), out + err)
        self.assertIn("No lint findings", out)
        self.assertEqual(out.count("unexpected wiring output"), 1)
        self.assertNotIn("No installation findings", out)
        self.assertNotIn("Audit result:", out)

    def test_audit_selects_list_and_keeps_scopes_explicit(self):
        project = Path(self.path("project"))
        source = self.project_source(project, ".agents/context-workbench")
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", project))
        self.record_verification(project)
        outside = Path(self.path("outside"))
        outside.mkdir()
        (project / "alias").symlink_to(outside, target_is_directory=True)
        inventory_dir = Path(self.path("inventory"))
        inventory = inventory_dir / "roots.txt"
        self.write(inventory, f"{project}\n{outside}\n{project / 'alias'}\n"
                              f"relative folder\n{project / 'missing'}\n{project}\n")
        with inventory.open("ab") as stream:
            stream.write(b"/damaged-\xff-path\n")
        command = ("bin/context-audit", "--within", project, "--within", inventory_dir, "--budget-bytes", "65536")
        code, out, err = self.local_command(source, *command, "--roots-file", inventory)
        self.assertEqual((code, err), (2, ""), out + err)
        self.assertEqual(out.count(f"Checking root {str(project)!r}"), 1)
        self.assertIn("Workbench installation for", out)
        self.assertIn("No installation findings", out)
        self.assertIn(f"Known roots from {inventory}: 7", out)
        self.assertIn("All-roots coverage: incomplete (5 entries unchecked)", out)
        self.assertIn("invalid UTF-8", out)
        self.assertIn("outside the permitted directories", out)
        self.assertNotIn(repr(str(outside)), out)
        self.assertNotIn("relative folder", out)
        self.assertIn("path crosses a symlink", out)
        self.assertIn("Project folder missing", out)
        self.assertIn("use the absolute path", out)
        self.assertIn("Scoped lint budget: 65,536 bytes", out)
        disabled = self.local_command(source, *command)
        self.assertEqual(disabled[0], 2, disabled)
        self.assertIn("known-roots list disabled", disabled[1])
        # A named audit never selects its list even when it is a bogus path.
        named = self.assert_done(self.local_command(source, *command, "--roots-file", outside / "none", project))
        self.assertNotIn("coverage", named)
        self.check_audit_budget(source, project, "--within", project)

    def test_personal_audit_never_executes_a_different_checkout(self):
        project = Path(self.path("other project"))
        source = self.project_source(project, ".agents/context-workbench")
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", project))
        chain = self.assert_done(self.local_command(source, "bin/context-root", "--chain", "--within", project, project))
        self.assertTrue(chain.startswith(f"Placement: standalone\nRoot: {project}\n"), chain)
        self.assertNotIn(self.home, chain)
        preview = self.assert_done(self.local_command(source, "bin/context-audit",
                                                      "--check-upgrade", "--within", project, project))
        self.assertIn("Guidance: current project startup", preview)
        self.assertNotIn("Home:", preview)
        self.assertNotIn(self.home, preview)
        for rel in ("install", "bin/context-root", "bin/context-lint"):
            with (source / rel).open("w") as stream:
                stream.write("#!/bin/sh\necho unexpected checkout execution\nexit 9\n")
        code, out, err = self.run_bin("context-audit", project)
        self.assertEqual(code, 2, out + err)
        self.assertNotIn("unexpected checkout execution", out + err)
        self.assertIn("configured Workbench", out + err)
        inventory = self.path("roots.txt")
        self.write(inventory, f"{project}\n")
        code, out, err = self.run_bin("context-audit", "--roots-file", inventory)
        self.assertEqual(code, 2, out + err)
        self.assertNotIn("unexpected checkout execution", out + err)
        self.assertIn("Entries blocked before root resolution: 1", out)
        self.assertIn("Installation checks: 0 completed, 1 unavailable", out)
        for args in [(project,), ("--roots-file", inventory)]:
            code, out, err = self.run_bin("context-audit", "--check-upgrade", *args)
            self.assertEqual(code, 2, out + err)
            self.assertNotIn("unexpected checkout execution", out + err)
            self.assertIn("configured Workbench", out + err)


    def test_scoped_audit_does_not_report_an_excluded_checkout_path(self):
        project = Path(self.path("project"))
        source = self.project_source(Path(self.path("separate checkout")), "Workbench")
        project.mkdir()
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
        for rel in ("install", "bin/context-root", "bin/context-lint"):
            (source / rel).write_text("#!/bin/sh\necho unexpected checkout execution\nexit 9\n")
        inventory_dir = Path(self.path("inventory"))
        inventory_dir.mkdir()
        inventory = inventory_dir / "roots.txt"
        command = ("context-audit", "--within", project, "--within", inventory_dir, "--roots-file", inventory)
        child = project / "context"
        inventory.write_text(f"{child}\n")
        code, out, err = self.run_bin(*command)
        self.assertEqual(code, 2, out + err)
        self.assertIn("Entries blocked before root resolution: 1", out)
        self.assertIn("Installation checks: 0 completed, 0 unavailable", out)
        self.assertNotIn(str(source), out + err)

        inventory.write_text(f"{project}\n{child}\n")
        body = project / "WORKBENCH.md"
        original = body.read_text()
        placement = f"Workbench: {source}"
        self.assertIn(placement, original)
        excluded = source.parent / ".." / "excluded-source"
        for malformed in (False, True):
            with self.subTest(malformed=malformed):
                if malformed:
                    body.write_text(original.replace(placement, f"Workbench: {excluded}"))
                code, out, err = self.run_bin(*command)
                self.assertEqual(code, 2, out + err)
                reason = "invalid Workbench source" if malformed else "configured Workbench checkout"
                self.assertIn(reason, out)
                self.assertIn(reason, err)
                self.assertIn("Entries blocked before root resolution: 2", out)
                self.assertNotIn(str(source), out + err)
                self.assertNotIn("excluded-source", out + err)
                self.assertNotIn("unexpected checkout execution", out + err)

    def test_scoped_audit_does_not_report_a_malformed_installation_link_target(self):
        project = Path(self.path("project"))
        source = self.project_source(Path(self.path("separate checkout")), "Workbench")
        project.mkdir()
        self.assert_done(self.local_command(source, "install", "--project", project, "--standalone"))
        self.assert_done(self.local_command(source, "bin/context-init", "--within", project, project))
        anchor = project / ".agents/context-workbench"
        anchor.unlink()
        anchor.symlink_to(source.parent / ".." / "excluded-source")
        code, out, err = self.local_command(source, "bin/context-audit", "--within", project, project)
        self.assertEqual(code, 2, out + err)
        self.assertIn("invalid Workbench installation link", out)
        self.assertNotIn("excluded-source", out + err)


if __name__ == "__main__":
    unittest.main()
