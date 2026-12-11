"""Regression cases for independently owned roots inside plain workspaces."""

import hashlib
import os
from pathlib import Path

from test_project_roots import Base, ProjectRootTests, RUN_TESTS


header = RUN_TESTS["header"]
guarded_command = ProjectRootTests.command_without_path_access


class NestedRootTests(Base):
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
        self.git(repo, "add", "AGENTS.md", "CLAUDE.md", "context/README.md")
        self.git(repo, "commit", "-qm", "Add a repository context root")
        self.assertEqual(self.run_bin("context-root", worktree), (0, repo + "\n", ""))
        rooted_worktree = self.path("linked-with-root")
        self.git(repo, "worktree", "add", "-q", rooted_worktree, "-b", "fixture-with-root")
        self.assertEqual(
            self.run_bin("context-root", rooted_worktree), (0, rooted_worktree + "\n", "")
        )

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

        parent.unlink()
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

    def test_copied_child_marker_cannot_establish_root(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        agents = os.path.join(child, "AGENTS.md")
        self.write(agents, self.read(os.path.join(outer, "AGENTS.md")))
        self.assert_boundary_problem(outer, child, agents)

    def test_parent_frozen_copy_cannot_read_child_notes(self):
        outer = self.make_root()
        child = self.make_root(os.path.join(outer, "child"))
        note = os.path.join(child, "notes", "AGENTS.md")
        self.write(note, "Synthetic child notes\n")
        digest = hashlib.sha256(Path(note).read_bytes()).hexdigest()
        agents = Path(outer, "AGENTS.md")
        agents.write_text(
            agents.read_text()
            + "\n## Frozen instruction copies\n\n"
            "| File | SHA256 | Note |\n|---|---|---|\n"
            f"| `child/notes/AGENTS.md` | `{digest}` | Boundary test |\n"
        )
        for target in (outer, agents):
            with self.subTest(target=target):
                result = guarded_command(self, Path(self.agents), "bin/context-lint", note, target)
                self.assertNotIn("accessed forbidden", result[1] + result[2])
                self.assertIn(result[0], (0, 1), result[1] + result[2])
