"""Regression cases for independently owned roots inside plain workspaces."""

import hashlib
import os
from pathlib import Path

from test_project_roots import Base, ProjectRootTests, RUN_TESTS


header = RUN_TESTS["header"]
guarded_command = ProjectRootTests.command_without_path_access


class NestedRootTests(Base):
    minors = (6, 5, 4)

    local_command = ProjectRootTests.local_command
    project_source = ProjectRootTests.project_source

    def initialize(self, root):
        result = self.run_bin("context-init", "--roots-file", "none", root)
        code, output, error = result
        self.assertEqual((code, error), (0, ""), output + error)
        return output

    def test_setup_in_either_order_and_repeat(self):
        for first in ("parent", "child"):
            with self.subTest(first=first):
                outer = Path(self.path(first))
                child = outer / "child"
                child.mkdir(parents=True)
                order = (outer, child) if first == "parent" else (child, outer)
                for root in order:
                    self.initialize(root)
                for root in order:
                    files = (root / "AGENTS.md", root / "context" / "README.md")
                    before = [file.read_bytes() for file in files]
                    self.assertIn("created: nothing", self.initialize(root))
                    self.assertEqual([file.read_bytes() for file in files], before)
                    self.assertClean(self.lint(cwd=root))
                self.assertFalse(Path(self.home, ".agents", "context-workbench-roots.txt").exists())

    def test_unlisted_child_sibling_and_outer_root_resolve_independently(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        sibling = self.make_root(os.path.join(outer, "sibling"))
        for target, expected in ((outer, outer), (child, child), (sibling, sibling)):
            with self.subTest(target=target):
                self.assertEqual(
                    self.run_bin("context-root", target, cwd=child),
                    (0, expected + "\n", ""),
                )
        self.assertFalse(Path(self.home, ".agents", "context-workbench-roots.txt").exists())

    def test_linked_worktree_outside_outer_follows_main_checkout(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        repo = self.make_repo(os.path.join(child, "repo"), {"README.md": "repository\n"})
        worktree = self.path("linked")
        self.git(repo, "worktree", "add", "-q", worktree, "-b", "fixture")
        self.assertEqual(self.run_bin("context-root", worktree), (0, child + "\n", ""))
        self.initialize(repo)
        self.git(repo, "add", "AGENTS.md", "WORKBENCH.md", "CLAUDE.md", "context/README.md")
        self.git(repo, "commit", "-qm", "Add a repository context root")
        self.assertEqual(self.run_bin("context-root", worktree), (0, repo + "\n", ""))
        rooted_worktree = self.path("linked-with-root")
        self.git(repo, "worktree", "add", "-q", rooted_worktree, "-b", "fixture-with-root")
        self.assertEqual(
            self.run_bin("context-root", rooted_worktree), (0, rooted_worktree + "\n", "")
        )
        for path, last in ((worktree, repo), (rooted_worktree, rooted_worktree)):
            code, output, error = self.run_bin("context-root", "--chain", path)
            self.assertEqual((code, error), (0, ""), output + error)
            self.assertEqual([s[6:] for s in output.splitlines() if s.startswith("Root: ")],
                             [outer, child, last])
        # An invalid parent cannot leak a usable-looking partial list.
        self.write(Path(outer, "context/README.md"), "damaged")
        self.assertError(self.run_bin("context-root", "--chain", rooted_worktree), "malformed")

    def test_chain_in_submodule_uses_checkout_parent(self):
        source = self.make_repo(self.path("source"), {"text": "x\n"})
        outer = self.path("workspace")
        top = self.make_repo(os.path.join(outer, "parent"), {"text": "y\n"})
        self.git(top, "-c", "protocol.file.allow=always", "submodule", "add", "-q", source, "sub")
        sub = os.path.join(top, "sub")
        self.initialize(sub)
        linked = self.path("linked")
        self.git(sub, "worktree", "add", "-q", "--detach", linked)
        code, out, err = self.run_bin("context-root", "--chain", linked)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertIn(f"Root: {sub}\n", out)
        self.initialize(linked)
        for expected in ([sub], [outer, sub], [outer, linked]):
            if expected == [outer, sub]:
                self.initialize(outer)
            code, out, err = self.run_bin("context-root", "--chain", expected[-1])
            self.assertEqual((code, err), (0, ""), out + err)
            self.assertEqual([s[6:] for s in out.splitlines() if s.startswith("Root: ")], expected)
            self.assertNotIn(".git/modules", out)
        os.rename(sub, self.path("moved"))
        self.assertError(self.run_bin("context-root", "--chain", linked))

    def test_missing_confirmed_parent_rules_block_scoped_work(self):
        project = Path(self.path("scoped"))
        source = self.project_source(project)
        parent = project / "parent.md"
        self.write(parent, "# The parent restrictions\n")
        install = self.local_command(
            source, "install", "--project", project, "--parent-rules", parent.name
        )
        self.assertEqual(install[0], 0, install[1] + install[2])
        self.assertEqual(
            self.local_command(source, "bin/context-init", "--within", project, project)[0], 0
        )
        self.assertClean(
            self.local_command(source, "bin/context-lint", "--within", project, cwd=project)
        )
        code, out, err = self.local_command(source, "bin/context-root", "--chain", "--within", project, project)
        self.assertEqual((code, err), (0, ""), out + err)
        self.assertTrue(out.startswith(f"Parent rules: {parent}\nRoot: {project}\n"), out)
        version = self.local_command(source, "install", "--project", project, "--compatibility")
        self.assertEqual(version[0], 0, version)
        self.assertIn("Legacy or unrecorded", version[1])

        parent.unlink()
        self.assertError(self.local_command(source, "bin/context-root", "--chain", "--within", project, project))
        self.assertError(self.local_command(source, "install", "--project", project, "--compatibility"))
        for program in ("context-root", "context-init", "context-lint"):
            with self.subTest(program=program):
                result = self.local_command(
                    source, f"bin/{program}", "--within", project, project, cwd=project
                )
                self.assertEqual(result[0], 2, result[1] + result[2])
                self.assertEqual(result[1], "")
                if program != "context-lint":
                    self.assertIn(parent.name, result[2])

    def test_outer_lint_leaves_valid_child_to_child_lint(self):
        outer = self.make_root()
        self.use_pair(outer)
        child = self.make_root(os.path.join(outer, "child"))
        stray = os.path.join(child, "context", "stray.md")
        oversized = os.path.join(child, "src", "AGENTS.md")
        self.write(stray, header())
        self.write(oversized, "x" * 40000)
        self.assertClean(self.lint(cwd=outer))
        self.assertProblems(self.lint(cwd=child), stray, oversized)
        self.assertProblems(self.lint(stray), stray)

    def assert_boundary_problem(self, outer, child, marker):
        """Fail closed in discovery and report the damaged child from lint."""
        with self.subTest(operation="context-root"):
            code, output, error = self.run_bin("context-root", child)
            self.assertEqual((code, output), (2, ""), output + error)
            self.assertIn(child, error)
        with self.subTest(operation="whole outer lint"):
            result = self.lint(cwd=outer)
            self.assertNotEqual(result[0], 0, result[1] + result[2])
            self.assertIn(marker, result[1] + result[2])
        with self.subTest(operation="per-file lint"):
            self.assertProblems(self.lint(marker), marker)

    def test_broken_child_index_cannot_select_outer(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        index = os.path.join(child, "context", "README.md")
        self.write(index, "# Missing index header\n")
        self.assert_boundary_problem(outer, child, index)
        os.remove(index)
        result = self.run_bin("context-root", child)
        self.assertError(result, "missing context index")
        self.assertNotIn("marker names a different folder", result[2])

    def test_copied_child_marker_cannot_establish_root(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        agents = os.path.join(child, "AGENTS.md")
        self.write(agents, self.read(os.path.join(outer, "AGENTS.md")))
        self.assert_boundary_problem(outer, child, agents)
        os.remove(os.path.join(child, "context", "README.md"))
        self.assertError(self.run_bin("context-root", child), "marker names a different folder")

    def test_dot_child_marker_requires_git_metadata(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        agents = os.path.join(child, "AGENTS.md")
        self.write(agents, self.marker(".") + "\n")
        message = "repository context root marker requires Git metadata"
        self.assertError(self.run_bin("context-root", child), message)
        self.assertProblems(self.lint(cwd=outer), agents, message)

    def test_paired_child_marker_diagnostic_names_sibling(self):
        outer = self.make_root()
        child = Path(outer, "child")
        child.mkdir()
        self.initialize(child)
        sibling = child / "WORKBENCH.md"
        sibling.write_text(sibling.read_text().replace(f"Context root: {child}", "Context root: .", 1))
        message = "repository context root marker requires Git metadata"
        self.assertError(self.run_bin("context-root", child), message)
        self.assertProblems(self.lint(cwd=outer), str(sibling), message)

    def test_ordinary_context_docs_do_not_stop_lint_or_audit(self):
        outer = self.make_root()
        self.use_pair(outer)
        plain = Path(outer, "article")
        self.write(plain / "context" / "README.md", "# Article vocabulary\n")
        big = plain / "AGENTS.md"
        self.write(big, "x" * 40000)
        repo = self.make_repo(os.path.join(outer, "app"), {
            "context/README.md": "# Application vocabulary\n",
            "src/context/README.md": "# Web context\n",
        })
        result = self.assertProblems(self.lint(cwd=outer), str(big), "over the budget")
        self.assertNotIn("child context root", result)
        self.assertClean(self.lint(os.path.join(repo, "src", "context")))
        agents = Path(outer, "AGENTS.md")
        agents.write_text(agents.read_text() + "\n[Missing app note](app/src/context/missing.md)\n")
        self.assertAdvisory(self.lint("--audit", agents), "app/src/context/missing.md", "does not exist")

    def test_missing_child_index_blocks_fallback_and_note_probes(self):
        for missing in ("index", "context directory"):
            with self.subTest(missing=missing):
                outer = Path(self.make_root(self.path(missing)))
                child = Path(self.make_root(outer / "child"))
                index = child / "context" / "README.md"
                if missing == "index":
                    index.unlink()
                else:
                    (child / "context").rename(child / "moved")
                self.assertError(self.run_bin("context-root", child), f"{index}: missing context index")
                self.assertProblems(self.lint(cwd=outer), str(index), "child context root")
                self.assert_child_notes_outside_parent(outer, child)
                notes = child / "notes"
                misplaced = notes / "new-root"
                misplaced.mkdir()
                self.assertError(self.run_bin("context-init", "--roots-file", "none", misplaced),
                                 f"is inside {notes}")
                self.assertFalse((misplaced / "context").exists())

    def test_parent_frozen_copy_and_audit_link_cannot_read_child_notes(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        self.assert_child_notes_outside_parent(outer, child)

    def assert_child_notes_outside_parent(self, outer, child):
        note = os.path.join(child, "notes", "AGENTS.md")
        self.write(note, "Synthetic child notes\n")
        digest = hashlib.sha256(Path(note).read_bytes()).hexdigest()
        agents = Path(outer, "AGENTS.md")
        agents.write_text(
            agents.read_text()
            + "\n[Private child note](child/notes/AGENTS.md#section)\n"
            "\n## Frozen instruction copies\n\n"
            "| File | SHA256 | Note |\n|---|---|---|\n"
            f"| `child/notes/AGENTS.md` | `{digest}` | Boundary test |\n"
        )
        for target in (outer, agents):
            with self.subTest(target=target):
                result = guarded_command(self, Path(self.agents), "bin/context-lint", note, "--audit", target)
                output = self.assertProblems(result, "belongs to the child context root")
                self.assertNotIn("accessed forbidden", output)
