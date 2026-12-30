"""Disposable account homes. Never use the account running the suite."""
import os
from pathlib import Path
import runpy

suite = runpy.run_path(str(Path(__file__).with_name("run-tests")))


class HomeTests(suite["Base"]):
    minors = (6, 5, 4)

    def setUp(self):
        super().setUp()
        self.h = Path(self.home)
        # Change the disposable installation only. Production has no identity override.
        scope = Path(self.bin, "workbench_scope.py")
        scope.write_text(scope.read_text().replace("pwd.getpwuid(os.getuid()).pw_dir", repr(self.home)))
        self.index = self.h / "context/README.md"
        self.marker_file = self.h / "WORKBENCH.md"

    def setup_home(self):
        code, out, err = self.run_bin("context-init", "--home", self.home)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("Fresh setup:", out)
        self.assertFalse((self.h / ".agents/context-workbench-roots.txt").exists())

    def test_opt_in(self):
        self.assertError(self.run_bin("context-init", self.home), "--home")
        self.assertFalse(self.index.exists())
        self.setup_home()
        self.assertClean(self.lint(cwd=self.home))
        self.assertError(self.run_bin("context-init", "--home", self.home))
        self.assertEqual(self.run_bin("context-root", self.home), (0, self.home + "\n", ""))

    def test_boundaries(self):
        private = self.h / "unrelated"
        private.mkdir()
        (private / "AGENTS.md").write_text("x" * 40000)
        self.setup_home()
        self.assertClean(self.lint(self.home))
        self.assertError(self.lint(str(private)))
        (self.h / "logs/bad.md").write_text("bad")
        self.assertEqual(self.lint(self.home)[0], 1)

    def test_publication_order_and_loss(self):
        self.setup_home()
        staged = self.index.with_name("README.md.new")
        agents = self.h / "AGENTS.md"
        claude = self.h / "CLAUDE.md"
        body, pointer, imported = (p.read_bytes() for p in (self.marker_file, agents, claude))
        task = self.h / "task"
        task.mkdir()

        def damaged():
            self.assertError(self.run_bin("context-root", task))
            self.assertError(self.lint(self.home))

        self.index.rename(staged)
        self.assertClean(self.run_bin("context-root", task))
        log = self.h / "logs/prior.md"
        log.write_text("existing work")
        damaged()
        log.unlink()
        (self.h / "logs").rmdir()
        damaged()
        (self.h / "logs").mkdir()
        claude.unlink()
        damaged()
        claude.write_bytes(imported)
        (self.h / "notes").rmdir()
        self.assertClean(self.run_bin("context-root", task))
        (self.h / "logs").rmdir()
        for path in (None, claude, agents):
            if path:
                path.unlink()
            self.assertClean(self.run_bin("context-root", task))
            self.assertError(self.lint(self.home))
            self.assertError(self.run_bin("context-init", "--home", self.home))
        self.marker_file.unlink()
        damaged()
        self.marker_file.write_bytes(body)
        claude.write_bytes(imported)
        damaged()
        agents.write_bytes(pointer)
        self.index.write_bytes(staged.read_bytes())
        damaged()
        staged.unlink()
        self.assertClean(self.lint(self.home))
        self.index.unlink()
        damaged()

    def test_markers(self):
        self.setup_home()
        body = self.marker_file.read_text()
        line = body.splitlines()[0]
        for bad in ("", " · verified", " · verified v0.5", " · verified v0.5.0 · verified v0.5.0",
                    " · version v0.4.0", " · verified v1.0.0"):
            self.marker_file.write_text(body.replace(line, line + bad if bad else ""))
            self.assertError(self.run_bin("context-root", self.home))
            self.assertError(self.lint(self.home))
        self.marker_file.write_text(body.replace(line, line + " · verified v0.4.0"))
        self.assertClean(self.lint(self.home))
        self.index.unlink()
        self.assertError(self.run_bin("context-root", self.home))
        self.assertError(self.lint(self.home))

    def test_missing_or_copied_instructions(self):
        self.setup_home()
        other = Path(self.path("copy"))
        for name in ("AGENTS.md", "WORKBENCH.md", "CLAUDE.md", "context/README.md"):
            self.write(other / name, (self.h / name).read_text().replace(self.home, str(other)))
        self.assertError(self.run_bin("context-root", other))
        self.assertError(self.lint(str(other)))
        for name in ("AGENTS.md", "WORKBENCH.md", "CLAUDE.md"):
            path = self.h / name
            text = path.read_bytes()
            path.unlink()
            self.assertError(self.run_bin("context-root", self.home))
            self.assertError(self.lint(self.home))
            path.write_bytes(text)
        self.marker_file.write_text(self.marker_file.read_text().replace("Scope: personal home", ""))
        self.assertError(self.lint(self.home))

    def test_collisions_and_identity(self):
        for name in ("context", "notes", "logs", "AGENTS.md", "CLAUDE.md", "WORKBENCH.md",
                     "AGENTS.override.md", ".git"):
            path = self.h / name
            path.write_text("keep")
            self.assertError(self.run_bin("context-init", "--home", self.home))
            self.assertEqual(path.read_text(), "keep")
            path.unlink()
        self.assertError(self.run_bin("context-init", "--home", "--within", self.home, self.home))
        self.setup_home()
        self.env["HOME"] = self.tmp
        self.assertError(self.run_bin("context-root", self.home))
        self.assertError(self.lint(self.home))

    def test_audit_exclusions_and_private_links(self):
        self.setup_home()
        with self.index.open("a") as f:
            f.write("\n## References\n\n[private](../unrelated/sensitive) [other](../notes/hidden)\n")
        self.assertClean(self.lint(self.home))
        out = self.assertAdvisory(self.lint("--audit", self.home), "2 home references unchecked")
        self.assertNotIn("sensitive", out)
        (self.h / "context/out").symlink_to(self.tmp)
        self.assertProblems(self.lint(self.home), "symlink")

    def test_home_audit_only_checks_wiring_for_a_personal_project(self):
        self.setup_home()
        body = self.marker_file.read_text()
        self.marker_file.write_text(body.replace("\n", f" · verified v0.{self.latest}.0\n", 1))
        install = Path(self.agents, "install")
        install.write_text("#!/bin/sh\nexit 0\n")
        install.chmod(0o700)
        project = self.make_root()
        self.use_pair(project)
        for folders in ((self.home,), (self.home, project), (project, self.home)):
            code, out, err = self.run_bin("context-audit", *folders)
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertEqual(out.count("No installation findings"), int(project in folders))
            self.assertEqual("Global wiring not checked" in out, project not in folders)
            self.assertTrue(out.endswith("Audit result: no findings\n"), out)

    def test_stale_child_before_deduplication(self):
        self.setup_home()
        child = self.h / "former"
        child.mkdir()
        for order in ((child, self.h), (self.h, child)):
            listing = self.path("roots")
            self.write(listing, "".join(f"{p}\n" for p in order))
            code, out, err = self.run_bin("context-audit", "--roots-file", listing)
            self.assertEqual(code, 2, out + err)
            self.assertIn("incomplete (1 entries unchecked)", out)
            self.assertNotIn("Workbench installation", out)
            self.assertEqual(self.run_bin("context-audit", *order)[0], 2)

    def test_deep_child_and_linked_checkout(self):
        self.setup_home()
        parent = self.make_root(str(self.h / "many/levels/parent"))
        child = self.make_root(str(Path(parent) / "child"))
        self.use_pair(parent)
        self.use_pair(child)
        self.assertEqual(self.run_bin("context-root", child)[1], child + "\n")
        self.assertClean(self.lint(child))
        repo = self.make_repo(self.path("home/many/levels/parent/repo"), {"a": "one"})
        linked = self.h / "linked"
        self.git(repo, "worktree", "add", "-q", "--detach", str(linked))
        self.assertEqual(self.run_bin("context-root", linked)[1], parent + "\n")
        self.assertClean(self.lint(str(linked / "a")))
        self.write(linked / "AGENTS.md", "x" * 40000)
        self.assertProblems(self.lint(parent), "budget")
        self.assertClean(self.lint(self.home))

    def test_registration_after_verification_only(self):
        self.setup_home()
        args = ("context-init", "--home", "--register-home", self.home)
        self.assertError(self.run_bin(*args))
        body = self.marker_file.read_text()
        self.marker_file.write_text(body.replace("\n", " · verified v0.4.0\n", 1))
        self.assertIn("disabled", self.run_bin(*args, "--roots-file", "none")[1])
        listing = self.path("list")
        self.assertEqual(self.run_bin(*args, "--roots-file", listing)[0], 0)
        self.assertEqual(self.read(listing), self.home + "\n")

    def test_no_home_enumeration_or_private_probes(self):
        # Instrument the disposable scripts, including any lint or discovery subprocess.
        scope = Path(self.bin, "workbench_scope.py")
        scope.write_text(scope.read_text() + """
def guard(fn):
    def checked(path, *args, **kwargs):
        if not isinstance(path, int):
            name = os.fsdecode(path)
            rel = os.path.relpath(name, account_home())
            if ((rel == '.' and fn.__name__ in ('scandir', 'listdir'))
                    or rel.startswith(('notes/', 'unrelated/', 'nested/')) or rel in ('unrelated', 'nested')):
                raise AssertionError((fn.__name__, name))
        return fn(path, *args, **kwargs)
    return checked
for fn in ('stat', 'lstat', 'scandir', 'listdir', 'open'):
    setattr(os, fn, guard(getattr(os, fn)))
""")
        (self.h / "unrelated").mkdir()
        self.make_root(str(self.h / "nested"))
        self.setup_home()
        with self.index.open("a") as f:
            f.write("\n## References\n\n[x](../unrelated/other.md) [y](../nested/file) [n](../notes/file)\n")
        self.assertClean(self.lint(self.home))
        self.assertAdvisory(self.lint("--audit", self.home), "3 home references unchecked")
        with (self.h / "AGENTS.md").open("a") as f:
            f.write("\n## Frozen instruction copies\n\n| File | SHA256 | Note |\n|---|---|---|\n"
                    f"| `nested/AGENTS.md` | `{'0' * 64}` | Private |\n")
        install = Path(self.agents, "install")
        install.write_text("#!/bin/sh\necho SENTINEL\nexit 1\n")
        install.chmod(0o700)
        listing = self.path("roots")
        self.write(listing, self.home + "\n")
        for args in ((self.home,), ("--roots-file", listing)):
            code, out, err = self.run_bin("context-audit", *args)
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertIn("4 home references unchecked", out)
            self.assertIn("Global wiring not checked. If authorized, run ~/.agents/context-workbench/install --check\n",
                          out)
            self.assertTrue(out.endswith("Audit result: advisories only\n"), out)
            self.assertNotIn("SENTINEL", out)
            self.assertNotIn("nested", out)

    def test_rename_collision_preserves_destination(self):
        init = Path(self.bin, "context-init")
        init.write_text(init.read_text().replace("    activate(staged, active)",
                                                  '    active.write_text("keep")\n    activate(staged, active)'))
        self.assertError(self.run_bin("context-init", "--home", self.home))
        self.assertEqual(self.index.read_text(), "keep")
        self.assertTrue(self.index.with_name("README.md.new").is_file())
        self.assertError(self.lint(self.home))

    def test_project_scope_never_uses_home(self):
        self.setup_home()
        project = self.make_root(str(self.h / "child"))
        self.use_pair(project)
        self.marker_file.unlink()
        self.assertEqual(self.run_bin("context-root", "--within", project, project)[1], project + "\n")
        self.assertClean(self.lint("--within", project, project))
        self.assertError(self.run_bin("context-root", self.home))

    def test_unrelated_index_and_displaced_pointer(self):
        self.marker_file.write_text("# Tool notes")
        (self.h / "CLAUDE.md").symlink_to(self.h / "elsewhere")
        self.assertClean(self.run_bin("context-root", self.home))
        self.assertError(self.run_bin("context-init", "--home", self.home))
        self.marker_file.unlink()
        (self.h / "CLAUDE.md").unlink()
        self.write(self.index, "# My reference\n")
        child = self.h / "work"
        child.mkdir()
        self.assertClean(self.run_bin("context-root", child))
        self.assertError(self.run_bin("context-init", "--home", self.home))
        self.index.unlink()
        self.index.parent.rmdir()
        self.setup_home()
        agents = self.h / "AGENTS.md"
        agents.write_text("Other instructions\n" + agents.read_text())
        self.assertError(self.run_bin("context-root", child))
        self.index.unlink()
        self.marker_file.unlink()
        (self.h / "CLAUDE.md").unlink()
        self.assertError(self.run_bin("context-root", child), "missing home WORKBENCH.md")

    def test_conflicting_or_incomplete_instructions(self):
        self.setup_home()
        body = self.marker_file.read_text()
        claude = self.h / "CLAUDE.md"
        imported = claude.read_text()
        for suffix in ("", " · verified v0.4.0"):
            valid = body.replace("\n", suffix + "\n", 1)
            agents = self.h / "AGENTS.md"
            pointer = agents.read_text()
            self.marker_file.write_text(valid)
            claude.write_text(imported)
            agents.write_text(pointer + "\n@./notes/private.md\n")
            self.assertError(self.run_bin("context-root", self.home))
            self.assertError(self.lint(self.home))
            agents.write_text(pointer + "\nKeep records private.\n")
            self.assertClean(self.lint(self.home))
            agents.write_text(pointer)
            for marker, extra in ((valid + "\nScope: elsewhere\n", ""),
                                  (valid.partition("With permission to edit")[0], ""),
                                  (valid.partition("## Workbench version")[0] + "## Workbench version\n", ""),
                                  (valid, "\n@AGENTS.md\n"), (valid, "Follow @./AGENTS.md\n")):
                self.marker_file.write_text(marker)
                claude.write_text(imported + extra)
                self.assertError(self.run_bin("context-root", self.home))
                self.assertError(self.lint(self.home))

    def test_failed_home_audit_never_checks_global_wiring(self):
        self.setup_home()
        self.index.rename(self.index.with_name("README.md.new"))
        install = Path(self.agents, "install")
        install.write_text("#!/bin/sh\necho SENTINEL\n")
        install.chmod(0o700)
        for target in (".", "~", self.home):
            code, out, err = self.run_bin("context-audit", target, cwd=self.home)
            self.assertEqual(code, 2, out + err)
            self.assertIn("incomplete home setup", out)
            self.assertNotIn("SENTINEL", out)

    def test_notes_are_never_a_registry_or_scoped_target(self):
        import subprocess
        import sys

        self.setup_home()
        body = self.marker_file.read_text()
        self.marker_file.write_text(body.replace("\n", " · verified v0.4.0\n", 1))
        notes = self.h / "notes"
        item = notes / "private-list"
        item.write_text("/PRIVATE\n")
        alias = self.h / "alias"
        alias.symlink_to(notes)
        write = ("context-init", "--home", "--register-home", self.home)
        for path in (item, alias / item.name):
            subprocess.run([sys.executable, "-IB", "-c",
                            "import sys; sys.path.insert(0, sys.argv[1]); "
                            "from workbench_roots import roots_settings; roots_settings(selected=sys.argv[2])",
                            self.bin, path], env=self.env, cwd=self.tmp, check=True)
            for args in ((), ("--roots-file", path)):
                code, out, err = self.run_bin("context-audit", *args)
                self.assertEqual(code, 2, out + err)
                self.assertNotIn("Known roots from", out)
                self.assertNotIn("PRIVATE", out + err)
                self.assertNotIn(item.name, out + err)
                self.assertIn("registration omitted", self.run_bin(*write, *args)[1])
                self.assertEqual(item.read_text(), "/PRIVATE\n")
            self.assertEqual(self.run_bin("context-audit", "--within", self.home,
                                          "--roots-file", path)[0], 2)
        for command in ("context-root", "context-lint", "context-audit", "context-init"):
            for boundary in (self.home, notes):
                self.assertEqual(self.run_bin(command, "--within", boundary, notes)[0], 2)

    def test_home_files_have_no_aliases_or_special_devices(self):
        self.setup_home()
        private = self.h / "notes/private"
        private.write_text("must not be opened")
        dest = self.h / "logs/history.md"
        os.link(private, dest)
        with self.index.open("a") as f:
            f.write("\n## References\n\n[entry](../logs/history.md#prior)\n")
        self.assertError(self.lint("--audit", self.home), "only one link")
        self.assertError(self.lint(self.home), "only one link")
        dest.unlink()
        os.mkfifo(dest)
        self.assertError(self.lint("--audit", self.home), "regular home file")

    def test_audit_continues_after_private_entry(self):
        self.setup_home()
        private = self.h / "notes/never-show-this"
        listing = self.path("list")
        alias = self.h / "alias"
        alias.symlink_to(private.parent)
        for target in (private, private / "../x", alias / private.name):
            for order in ((target,), (self.h, target), (target, self.h)):
                self.write(listing, "".join(f"{path}\n" for path in order))
                for args in (order, ("--roots-file", listing)):
                    code, out, err = self.run_bin("context-audit", *args)
                    self.assertEqual(code, 2, out + err)
                    self.assertEqual("Checking root" in out, self.h in order)
                    if args != order:
                        self.assertIn("incomplete (1 entries unchecked)", out)
                    self.assertNotIn("never-show-this", out + err)
                    self.assertNotIn("\nWorkbench installation\n", out)

    def test_changed_file_discovery_refuses_linked_instructions_and_index(self):
        self.setup_home()
        scope = Path(self.bin, "workbench_scope.py")
        scope.write_text(scope.read_text() + """
import builtins
import io
def guard_open(fn):
    def checked(path, *args, **kwargs):
        if not isinstance(path, int):
            try:
                info = os.lstat(path)
            except FileNotFoundError:
                pass
            else:
                if stat.S_ISREG(info.st_mode) and info.st_nlink > 1:
                    raise AssertionError("opened a linked record")
        return fn(path, *args, **kwargs)
    return checked
io.open = guard_open(io.open)
builtins.open = guard_open(builtins.open)
""")
        private = self.h / "notes/private"
        private.write_text("must not be opened")
        for tree in ("logs", "context"):
            folder = self.h / tree
            for name in ("AGENTS.md", "WORKBENCH.md", "context/README.md"):
                dest = folder / name
                dest.parent.mkdir(exist_ok=True)
                os.link(private, dest)
                self.assertError(self.lint(folder / "session.md"), "only one link")
                self.assertError(self.run_bin("context-root", folder), "only one link")
                dest.unlink()

    def test_child_links_and_worktrees_keep_out_of_notes(self):
        self.setup_home()
        child = Path(self.make_root(str(self.h / "child")))
        with (child / "context/README.md").open("a") as f:
            f.write("\n## References\n\n[private](../../notes/private)\n")
        repo = self.make_repo(str(child / "repo"), {"a": "one"})
        scope = Path(self.bin, "workbench_scope.py")
        scope.write_text(scope.read_text() + """
def guard(fn):
    def checked(path, *args, **kwargs):
        if not isinstance(path, int) and os.path.relpath(path, account_home()).startswith("notes/"):
            raise AssertionError(fn.__name__)
        return fn(path, *args, **kwargs)
    return checked
for fn in ("stat", "lstat", "scandir", "listdir", "open"):
    setattr(os, fn, guard(getattr(os, fn)))
""")
        code, out, err = self.lint("--audit", child)
        self.assertIn(code, (0, 1), out + err)
        self.assertNotIn("private)", out)
        self.git(repo, "worktree", "add", "-q", "--detach", str(self.h / "notes/linked"))
        self.assertError(self.lint(child), "home notes")
        main = self.make_repo(str(self.h / "notes/main"), {"a": "one"})
        linked = self.h / "linked"
        self.git(main, "worktree", "add", "-q", "--detach", str(linked))
        self.assertError(self.run_bin("context-root", linked), "home notes")
        self.assertError(self.lint(linked), "home notes")

    def test_escaping_index_and_case_alias(self):
        self.setup_home()
        (self.h / "context/escape").symlink_to(self.h / "notes")
        with self.index.open("a") as f:
            f.write("\n## Links\n\n| File | What |\n|---|---|\n| " + chr(96) +
                    "escape/note.md" + chr(96) + " | Outside |\n")
        self.assertProblems(self.lint(self.home), "symlink")
        self.assertError(self.lint(str(self.h / "Notes")))
