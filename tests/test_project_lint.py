"""Project boundaries for context-root and context-lint."""

import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
RUN_TESTS = runpy.run_path(str(HERE / "run-tests"))
Base = RUN_TESTS["Base"]
STANDARD = RUN_TESTS["STANDARD"]
sys.path.insert(0, str(HERE.parent / "bin"))
from workbench_git import check_alternates
from workbench_scope import basis_text, PROJECT_BEGIN, PROJECT_STANDARD, RECORD, Scope, ScopeError


class ProjectLintTests(Base):
    def test_inconclusive_or_changed_alternates_stop(self):
        marker = Path(self.path("alternates"))
        marker.touch()
        scope = Scope([str(marker.parent)])
        fdopen = os.fdopen

        def inconclusive_read(*args, **kwargs):
            stream = fdopen(*args, **kwargs)
            stream.read = lambda size: None
            return stream

        with patch("workbench_git.os.fdopen", side_effect=inconclusive_read):
            with self.assertRaisesRegex(ScopeError, "alternate object stores"):
                check_alternates(str(marker), scope)
        with patch("workbench_git.metadata_stat", side_effect=[marker.stat(), None]):
            with self.assertRaisesRegex(ScopeError, "changed during the check"):
                check_alternates(str(marker), scope)

    def local(self, project, custom=False):
        """Write the portable marker and private placement for a plain root."""
        source = os.path.join(project, "tools", "Workbench with spaces") if custom else (
            os.path.join(project, ".agents", "context-workbench"))
        shutil.copytree(self.agents, source)
        if custom:
            anchor = os.path.join(project, ".agents", "context-workbench")
            os.makedirs(os.path.dirname(anchor))
            os.symlink(os.path.relpath(source, os.path.dirname(anchor)), anchor)
        self.write(os.path.join(project, "AGENTS.md"),
                   f"Context root: {project} · standard: {PROJECT_STANDARD} · verified v0.{self.latest}.0\n\n"
                   + basis_text(project, "standalone", source) + "\n")
        return source

    def run_local(self, source, name, *args, cwd):
        command = [os.path.join(source, "bin", name), *args]
        result = subprocess.run(command, cwd=cwd, env=self.env, text=True, capture_output=True, timeout=30)
        return result.returncode, result.stdout, result.stderr

    def test_child_index_cites_its_own_standard(self):
        child_standard = self.path("project", "child", PROJECT_STANDARD)
        for folder, displayed_parent, standard, expected in (
            ("project", self.path("project"), PROJECT_STANDARD, child_standard),
            ("home/project", "~/project", PROJECT_STANDARD, f"~/project/child/{PROJECT_STANDARD}"),
            ("personal", self.path("personal"), STANDARD, STANDARD),
            ("unknown", self.path("unknown"), "other/standard.md", "standard.md"),
        ):
            with self.subTest(folder=folder, standard=standard):
                parent = self.make_root(self.path(folder))
                source = self.local(parent) if standard == STANDARD else self.agents
                child = Path(parent, "child")
                # The parent checks the marker and index, even without a working child installation.
                self.write(child / "AGENTS.md",
                           f"Context root: {child} · standard: {standard} · verified v0.{self.latest}.0\n")
                index = child / "context/README.md"
                self.write(index, "Missing header\n")
                self.assertProblems(self.run_local(source, "context-lint", cwd=parent),
                                    f"{displayed_parent}/child/context/README.md: child context root: no header",
                                    f"see {expected}, The header")

    def test_scoped_diagnostics_without_regular_root_instructions(self):
        project = self.make_root()
        source = self.local(project)
        agents = Path(project, "AGENTS.md")
        log = Path(project, "logs/work.md")
        self.write(log, "x" * 33000)
        agents.unlink()
        out = self.assertProblems(self.run_local(source, "context-lint", cwd=project),
                                  "see standard.md, The header")
        self.assertIn(f"{agents}: missing. Restore the original AGENTS.md and any paired WORKBENCH.md "
                      "together. Keep the marker in its original file and preserve the standard and version fields.",
                      out.splitlines())
        self.assertNotIn(PROJECT_STANDARD, out)  # also rules out the personal path
        agents.mkdir()
        self.assertProblems(self.run_local(source, "context-lint", cwd=project),
                            f"{agents}: not a regular file", "see standard.md, The size budget")
        agents.rmdir()
        agents.symlink_to(log)
        self.assertError(self.run_local(source, "context-lint", cwd=project), "symlink")
        self.assertProblems(self.run_local(source, "context-lint", str(log), cwd=project),
                            "see standard.md, The header")

    def test_log_and_instruction_diagnostics_cite_the_selected_standard(self):
        for mode in ("personal", "project", "custom"):
            with self.subTest(mode=mode):
                root = self.make_root(self.path(mode))
                source = self.agents if mode == "personal" else self.local(root, custom=mode == "custom")
                standard = STANDARD if mode == "personal" else PROJECT_STANDARD
                agents = Path(root, "AGENTS.md")
                self.write(agents, self.read(agents) + "x" * 1000)
                # Only the root check should report AGENTS.md, not the instruction chain as well.
                self.write(Path(root, "AGENTS.override.md"), "Short override\n")
                log = Path(root, "logs/work.md")
                self.write(log, "x" * 1000)
                app = self.make_repo(self.path(mode, "app"), {"AGENTS.md": "a" * 600, "src/AGENTS.md": "b" * 600})
                result = self.run_local(source, "context-lint", "--budget-bytes", "900", cwd=root)
                out = self.assertProblems(result)
                for prefix, section in ((f"{log}: no header", "The header"),
                                        (f"{log}: 1000 bytes", "The size budget"),
                                        (f"{agents}: ", "The size budget"),
                                        (f"{app}/src: instructions Codex loads together", "The size budget")):
                    lines = [line for line in out.splitlines() if line.startswith(prefix)]
                    self.assertEqual(len(lines), 1, out)
                    self.assertIn(f"see {standard}, {section}", lines[0])

    def test_scoped_default_boundary(self):
        project = self.make_root()
        source = self.local(project)
        self.set_config("project_doc_max_bytes = 65536\n")
        state = Path(project, "context/main/state.md")
        with state.open("a") as stream:
            stream.write("x" * (32768 - state.stat().st_size))
        self.assertClean(self.run_local(source, "context-lint", "--within", project, cwd=project))
        with state.open("a") as stream:
            stream.write("x")
        self.assertProblems(self.run_local(source, "context-lint", cwd=project), "over the budget (32768)",
                            f"see {PROJECT_STANDARD}, The size budget")
        self.assertClean(self.run_local(source, "context-lint", "--budget-bytes", "32769", cwd=project))

    def test_project_source_budget_and_missing_placement(self):
        project = self.make_root()
        source = self.local(project)
        self.set_config("this is invalid TOML[\n")
        self.assertClean(self.run_local(source, "context-lint", cwd=project))
        self.assertClean(self.run_local(source, "context-lint", "--within", project, cwd=project))
        self.assertEqual(self.run_local(source, "context-root", cwd=project), (0, project + "\n", ""))
        self.assertError(self.lint("--within", project, cwd=project), "use its configured Workbench")
        self.assertError(self.run_bin("context-root", "--within", project, project), "use its configured Workbench")
        oversized = os.path.join(project, "work", "AGENTS.md")
        self.write(oversized, "x" * 1060)
        self.assertProblems(self.run_local(source, "context-lint", "--budget-bytes", "1024", cwd=project),
                            oversized, f"see {PROJECT_STANDARD}, The size budget")
        self.assertError(self.run_local(source, "context-lint", "--budget-bytes", "0", cwd=project),
                         "positive integer")
        self.write(os.path.join(project, "AGENTS.md"), f"Context root: {project} · standard: {PROJECT_STANDARD}\n")
        self.assertError(self.run_local(source, "context-root", cwd=project), "unconfirmed")
        self.assertError(self.run_local(source, "context-lint", cwd=project), "unconfirmed")

    def test_read_only_empty_git_in_confirmed_plain_folder(self):
        project = self.make_root()
        source = self.local(project)
        shutil.copy2(HERE.parent / "install", source)
        marker = Path(project, ".git")
        marker.mkdir()
        state = Path(project, "context/main/state.md")
        # Supply the filesystem flag for a read-only mount without requiring mount privileges.
        runner = """
import os, runpy, sys
from types import SimpleNamespace
from unittest.mock import patch
sys.argv = sys.argv[1:]
with patch.object(os, "fstatvfs", return_value=SimpleNamespace(f_flag=os.ST_RDONLY)):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""

        def run(script, *args):
            result = subprocess.run([sys.executable, "-IB", "-c", runner, str(Path(source, script)), *args],
                                    cwd=project, env=self.env, capture_output=True, text=True, timeout=30)
            return result.returncode, result.stdout, result.stderr

        self.assertError(self.run_local(source, "context-lint", cwd=project), "unconfirmed")
        self.assertEqual(run("bin/context-root"), (0, project + "\n", ""))
        self.assertClean(run("bin/context-lint"))
        self.assertClean(run("bin/context-lint", str(Path(project, "AGENTS.md"))))
        self.assertClean(run("bin/context-lint", str(state)))
        state.write_text("# No header\n")
        self.assertProblems(run("bin/context-lint", str(state)), "no header", f"see {PROJECT_STANDARD}, The header")
        self.assertError(run("install", "--project", project, "--check"), "Git tracking and ignore checks")
        self.assertError(run("install", "--project", project, "--standalone"), "Git tracking and ignore checks")
        # A broken repository, a conflicting record, and missing parent rules stay unverified.
        (marker / "HEAD").touch()
        self.assertError(run("bin/context-lint"), "unconfirmed")
        (marker / "HEAD").unlink()
        record = Path(project, RECORD)
        record.touch()
        self.assertError(run("bin/context-lint"), "repository's placement")
        record.unlink()
        agents = Path(project, "AGENTS.md")
        agents.write_text(agents.read_text().replace("Parent rules: standalone", "Parent rules: missing.md"))
        self.assertEqual(run("bin/context-lint")[0], 2)

    def test_personal_whole_root_lint_with_a_masked_outer_git_directory(self):
        project = Path(self.make_root())
        child = project / "child"
        self.make_repo(child, {"README.md": "# Child checkout\n"})
        marker = project / ".git"
        marker.mkdir()
        agents = project / "AGENTS.md"
        instructions = agents.read_text()

        # Simulate the read-only filesystem flag for this mount only.
        runner = """
import os
import runpy
import sys
from types import SimpleNamespace
from unittest.mock import patch

mask = os.stat(sys.argv[1])
record = sys.argv[2]
fstatvfs = os.fstatvfs
lstat = os.lstat
sys.argv = sys.argv[3:]

def guard_record(path, *args, **kwargs):
    if record and os.fspath(path) == record:
        raise RuntimeError("probed the placement record through a private symlink")
    return lstat(path, *args, **kwargs)

def mount_flags(fd):
    if os.path.samestat(mask, os.fstat(fd)):
        return SimpleNamespace(f_flag=os.ST_RDONLY)
    return fstatvfs(fd)

with (patch.object(os, "fstatvfs", side_effect=mount_flags),
      patch.object(os, "lstat", side_effect=guard_record)):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""

        def masked_command(guarded_record="", name="context-lint"):
            result = subprocess.run(
                [sys.executable, "-IB", "-c", runner, marker, guarded_record,
                 Path(self.bin, name), project],
                cwd=child, env=self.env, capture_output=True, text=True, timeout=30,
            )
            return result.returncode, result.stdout, result.stderr

        self.assertClean(masked_command())
        code, out, err = masked_command(name="context-status")
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn("Gaps 0 · Exit 0", out)
        self.assertError(self.run_bin("context-status", project), "root marker")
        self.assertError(self.lint(project, cwd=child), "git worktree list")
        record = project / RECORD
        self.write(record, "Repository install placement record\n")
        self.assertError(masked_command(), "Git metadata is unavailable for this repository's placement check")
        self.assertError(masked_command(name="context-status"), "placement")
        record.unlink()
        record.parent.rmdir()
        private_child = Path(self.make_root(project / "private-child"))
        private_notes = private_child / "notes"
        self.write(private_notes / record.name, "Private placement lookalike\n")
        record.parent.symlink_to(private_notes, target_is_directory=True)
        code, out, error = masked_command(str(record))
        self.assertEqual((code, out), (2, ""), error)
        self.assertNotIn("probed the placement record", error)
        self.assertIn("git worktree list", error)
        self.assertError(masked_command(str(record), "context-status"), "symlink")
        record.parent.unlink()
        agents.write_text(instructions.replace(f"Context root: {project}", "Context root: .", 1))
        self.assertError(masked_command(), "git worktree list")
        marker.rmdir()
        self.git(project, "init", "-q")
        self.assertClean(self.lint(project, cwd=child))

    def test_custom_source_excluded_but_other_folders_checked(self):
        project = self.make_root()
        source = self.local(project, custom=True)
        oversized = os.path.join(source, "AGENTS.md")
        self.write(oversized, "x" * 40000)
        self.write(os.path.join(source, "context", "README.md"), "---\nstatus: active\n---\n")
        self.assertClean(self.run_local(source, "context-lint", "--within", project, cwd=project))
        self.assertClean(self.run_local(source, "context-lint", "--within", project, oversized, cwd=project))
        self.assertEqual(self.run_local(source, "context-root", "--within", project, source, cwd=project),
                         (0, project + "\n", ""))
        draft = os.path.join(project, ".agents", "scratch", "AGENTS.md")
        self.write(draft, "x" * 40000)
        self.assertProblems(self.run_local(source, "context-lint", "--within", project, cwd=project), draft)

    def test_custom_source_infers_project_from_subdirectory(self):
        project = self.make_root()
        source = self.local(project, custom=True)
        child = os.path.join(project, "tools", "analysis", "review")
        os.makedirs(child)
        self.set_config("this is invalid TOML[\n")
        self.assertClean(self.run_local(source, "context-lint", cwd=child))
        self.assertEqual(self.run_local(source, "context-root", cwd=child), (0, project + "\n", ""))
        self.assertError(self.lint(cwd=child), "use its configured Workbench")
        code, out, err = self.run_local(source, "context-audit", "--roots-file",
                                        self.path("private-list.txt"), cwd=child)
        self.assertEqual((code, err), (2, ""))
        self.assertIn("outside the permitted", out)

    def test_portable_rules_without_placement_block_home_fallback(self):
        project = self.make_repo(self.path("project"), {"README.md": "fixture\n"})
        self.make_root(project)
        self.write(os.path.join(project, "AGENTS.md"),
                   self.marker(".") + f"\n\n{PROJECT_BEGIN}\n<!-- END context-workbench -->\n")
        child = os.path.join(project, "analysis", "outputs")
        os.makedirs(child)
        self.set_config("this is invalid TOML[\n")
        self.assertError(self.lint(cwd=child), "unconfirmed")
        self.assertError(self.run_bin("context-root", cwd=child), "unconfirmed")
        code, out, err = self.run_bin("context-audit", "--roots-file", self.path("private-list.txt"), cwd=child)
        self.assertEqual((code, err), (2, ""))
        self.assertIn("outside the permitted", out)

    def test_explicit_boundary_rejects_symlinked_ancestor(self):
        parent = self.path("outer")
        os.makedirs(parent)
        actual = self.make_root(self.path("separate", "project"))
        alias = os.path.join(parent, "alias")
        os.symlink(os.path.dirname(actual), alias)
        spelled = os.path.join(alias, "project")
        self.assertError(self.run_bin("context-root", "--within", spelled, spelled), "symlink")
        self.assertError(self.lint("--within", spelled, spelled), "symlink")

    def test_tracked_git_placement_rejected_before_opening_it(self):
        repo = self.make_repo(self.path("repo"), {"README.md": "fixture\n"})
        self.make_root(repo)
        self.write(os.path.join(repo, "AGENTS.md"), f"Context root: . · standard: {PROJECT_STANDARD}\n")
        record = Path(repo, RECORD)
        record.parent.mkdir()
        record.write_bytes(b"\xff\n")
        self.git(repo, "add", "-f", RECORD)
        self.assertError(self.lint("--within", repo, cwd=repo), "placement record is tracked")

    def test_repository_can_use_its_own_checkout_as_source(self):
        repo = self.make_repo(self.path("repo"), {"README.md": "fixture\n"})
        self.make_root(repo)
        self.write(os.path.join(repo, "AGENTS.md"),
                   f"Context root: . · standard: {PROJECT_STANDARD} · verified v0.{self.latest}.0\n")
        self.write(os.path.join(repo, ".gitignore"), f"/{RECORD}\n/.agents/context-workbench\n")
        self.write(os.path.join(repo, RECORD), basis_text(repo, "standalone", repo) + "\n")
        os.symlink("..", os.path.join(repo, ".agents", "context-workbench"))
        shutil.copytree(self.bin, os.path.join(repo, "bin"))
        shutil.copyfile(self.changelog, os.path.join(repo, "CHANGELOG.md"))
        self.assertClean(self.run_local(repo, "context-lint", cwd=repo))

    def test_scope_excludes_ancestors_and_audit_link_targets(self):
        parent = self.make_root()
        child = os.path.join(parent, "child")
        os.makedirs(child)
        self.assertError(self.run_bin("context-root", "--within", child, child), "unconfirmed")
        result = self.run_bin("context-root", "--within", parent, child)
        self.assertEqual(result, (0, parent + "\n", ""))
        self.assertError(self.lint("--within", child, parent), "outside the permitted")

        outside = os.path.join(parent, "outside")
        os.makedirs(outside)
        project = self.make_root(child)
        agents = os.path.join(project, "AGENTS.md")
        self.write(agents, self.marker(project) + "\n\n[Sibling](../outside/missing.md)\n")
        self.assertClean(self.lint("--within", project, "--audit", cwd=project))
        self.assertAdvisory(self.lint("--within", project, "--within", outside, "--audit", cwd=project),
                            "outside/missing.md")

    def test_scoped_lint_avoids_probing_excluded_paths(self):
        project = self.make_root()
        outside = self.path("outside")
        self.write(os.path.join(outside, "data"), "fixture\n")
        agents = os.path.join(project, "AGENTS.md")
        self.write(agents, self.marker(project) + "\n\n[Sibling](../outside/data)\n")
        os.symlink(outside, os.path.join(project, "outside-link"))
        guard = self.path("guard.py")
        self.write(guard, """\
import builtins
from functools import partial
import os
import runpy
import sys
from unittest.mock import patch

script, project, outside, config = sys.argv[1:]
sys.argv = [script, "--within", project, "--audit"]

def check_call(fn):
    def checked(path, *args, **kwargs):
        if isinstance(path, (str, bytes, os.PathLike)):
            absolute = os.path.abspath(os.fsdecode(path))
            if os.path.commonpath((absolute, outside)) == outside or absolute == config:
                raise AssertionError(f"probed {absolute}")
            if fn is stat and absolute == os.path.join(project, "outside-link"):
                raise AssertionError("followed an excluded symlink")
        return fn(path, *args, **kwargs)
    # Python 3.9 and 3.10 store os functions on a pathlib class. Keep this unbound.
    return partial(checked)

stat = os.stat
with patch.object(builtins, "open", check_call(open)), patch.object(os, "lstat", check_call(os.lstat)), \\
     patch.object(os, "stat", check_call(stat)), patch.object(os, "scandir", check_call(os.scandir)):
    runpy.run_path(script, run_name="__main__")
""")
        command = [sys.executable, "-B", guard, os.path.join(self.bin, "context-lint"),
                   project, outside, os.path.join(self.home, ".codex", "config.toml")]
        result = subprocess.run(command, cwd=project, env=self.env, text=True, capture_output=True, timeout=30)
        self.assertClean((result.returncode, result.stdout, result.stderr))

    def test_scoped_links_cannot_redirect_required_reads(self):
        project = self.make_root()
        outside = self.path("outside", "AGENTS.md")
        self.write(outside, "x" * 40000)
        instructions = os.path.join(project, "subdir", "AGENTS.md")
        os.makedirs(os.path.dirname(instructions))
        os.symlink(outside, instructions)
        self.assertError(self.lint("--within", project, cwd=project), "symlink")
        symlinked = os.path.join(project, "subdir", "alias")
        os.symlink(os.path.dirname(outside), symlinked)
        self.assertError(self.run_bin("context-root", "--within", project, symlinked), "symlink")

    def test_scoped_git_does_not_load_config_includes(self):
        repo = self.make_repo(self.path("repo"), {"README.md": "fixture\n"})
        self.make_root(repo)
        self.write(os.path.join(repo, "AGENTS.md"), self.marker(".") + "\n")
        poison = self.path("outside", "config")
        self.write(poison, "[invalid\n")
        config = os.path.join(repo, ".git", "config")
        self.write(config, self.read(config) + f"\n[include]\n    path = {poison}\n")
        self.assertClean(self.lint("--within", repo, cwd=repo))

    def test_scoped_worktree_requires_permitted_git_metadata(self):
        repo = self.make_repo(self.path("repo"), {"README.md": "fixture\n"})
        self.make_root(repo)
        self.write(os.path.join(repo, "AGENTS.md"), self.marker(".") + "\n")
        linked = self.path("linked")
        self.git(repo, "worktree", "add", "-q", linked, "-b", "feature")
        self.assertError(self.run_bin("context-root", "--within", linked, linked), "outside the permitted")
        self.assertError(self.lint("--within", linked, linked), "outside the permitted")
        self.assertError(self.lint("--within", repo, cwd=repo), "outside the permitted")
        self.assertEqual(self.run_bin("context-root", "--within", linked, "--within", repo, linked),
                         (0, repo + "\n", ""))
        self.assertClean(self.lint("--within", linked, "--within", repo, cwd=repo))


if __name__ == "__main__":
    unittest.main()
