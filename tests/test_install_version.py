"""install --version, in disposable checkouts with their own Git metadata."""
import hashlib
import os
import re
import runpy
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


WORKBENCH = Path(__file__).resolve().parents[1]


def changelog(*headings):
    return "# Changelog\n\n" + "".join(f"{h}\n\nText.\n\n" for h in headings)


CHANGES = changelog("## v0.6.0 (2026-11-07)\n\nProject upgrade: required",
                    "## v0.5.0 (2026-11-06)", "## v0.4.0 (2026-11-05)")


class InstallVersionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()
        self.home = self.folder / "home"
        self.home.mkdir()
        # The version never depends on personal Git settings.
        (self.home / ".gitconfig").write_text("invalid config, must never be read\n")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env.update(HOME=str(self.home))
        self.checkout = self.repository(self.folder / "Workbench checkout")

    # Helpers.

    def unpack(self, path):
        """The files --version reads, without Git metadata."""
        path.mkdir(parents=True)
        shutil.copy2(WORKBENCH / "install", path / "install")
        (path / "bin").mkdir()
        shutil.copy2(WORKBENCH / "bin" / "workbench_changelog.py", path / "bin" / "workbench_changelog.py")
        (path / "CHANGELOG.md").write_text(CHANGES, encoding="utf-8")
        return path

    def git(self, cwd, *args):
        env = self.env | {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        command = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                   "-c", "init.defaultBranch=main", "-C", str(cwd), *args]
        return subprocess.run(command, check=True, env=env, capture_output=True, text=True,
                              errors="surrogateescape", timeout=30).stdout

    def repository(self, path):
        self.unpack(path)
        self.git(path, "init", "-q")
        self.commit(path, "first")
        return path

    def commit(self, path, message):
        self.git(path, "add", "-A")
        self.git(path, "commit", "-q", "--allow-empty", "-m", message)
        return self.git(path, "rev-parse", "--short", "HEAD").strip()

    def tag(self, name, path=None):
        self.git(path or self.checkout, "tag", "-a", name, "-m", name)

    def version(self, *args, script=None, env=None, before=()):
        command = [str(script or self.checkout / "install"), *before, "--version", *args]
        result = subprocess.run(command, cwd=self.folder, env=env or self.env, capture_output=True,
                                text=True, errors="surrogateescape", timeout=30)
        return result.returncode, result.stdout, result.stderr

    def assert_version(self, expected, *, target="v0.6.0", software="v0.6", **options):
        report = f"Checkout: {expected}\nProject upgrade target: {target}\nSoftware minor: {software}\n"
        self.assertEqual(self.version(**options), (0, report, ""))

    def metadata(self, path=None):
        """Every file in the checkout's .git: its content, size and times."""
        found = {}
        for folder, _, names in os.walk((path or self.checkout) / ".git"):
            for name in names:
                file = Path(folder) / name
                info = file.lstat()
                found[str(file)] = (hashlib.sha256(file.read_bytes()).hexdigest(), info.st_size, info.st_mtime_ns)
        return found

    def worktree(self, name="linked worktree"):
        """A linked worktree of the checkout, and its metadata folder."""
        path = self.folder / name
        self.git(self.checkout, "worktree", "add", "-q", "-b", "next", str(path))
        pointer = os.fsdecode((path / ".git").read_bytes()).strip()
        self.assertTrue(pointer.startswith("gitdir: "), pointer)
        return path, Path(pointer[len("gitdir: "):])

    def assert_error(self, result, fragment):
        code, out, err = result
        self.assertEqual((code, out), (2, ""), err)
        self.assertIn(fragment, err)

    def assert_git_unknown(self, result, fragment, reason="Git check failed"):
        code, out, err = result
        self.assertEqual((code, err), (0, ""))
        self.assertIn(f"Checkout: unknown ({reason}:", out)
        self.assertIn(fragment, out)
        self.assertEqual(out.splitlines()[1:], ["Project upgrade target: v0.6.0", "Software minor: v0.6"])

    def test_adoption_checkpoint_rejects_an_unrecognized_suffix(self):
        parser = runpy.run_path(str(WORKBENCH / "bin" / "workbench_changelog.py"))
        checkpoint = parser["checkpoint"]
        invalid = parser["InvalidCheckpoint"]
        root = "Context root: . · standard: .agents/context-workbench/standard.md"
        self.assertIsNone(checkpoint(root))
        self.assertIsNone(checkpoint("Context root: /project version v1.0 · standard: old"))
        self.assertIsNone(checkpoint("Context root: /project version v1.0"))
        self.assertIsNone(checkpoint("# Project notes"))
        self.assertIsNone(checkpoint("# Change control · policy"))
        self.assertEqual(checkpoint("Context root: . · change 3"), "change 3")
        for prefix in ("Context root: .", "\ufeffContext root: .", "Contex root: /r"):
            for separator in ("·", " ·", "· ", " "):
                with self.subTest(prefix=prefix, separator=separator), self.assertRaises(invalid):
                    checkpoint(f"{prefix}{separator}version v0.5.0")
        self.assertEqual(checkpoint(root + " · version v0.4.0"), "version v0.4.0")
        for suffix in ("verified v0.5.12", "version v0.5.12"):
            self.assertEqual(checkpoint(root + " · " + suffix), suffix)
            self.assertEqual(parser["version_text"](parser["version_checkpoint"](suffix)), "v0.5.12")
            self.assertIsNone(parser["checkpoint_problem"](suffix, parser["parse"]("v0.5.0")))
            self.assertIsNotNone(parser["checkpoint_problem"](suffix, parser["parse"]("v0.4.0")))
        self.assertIsNone(checkpoint("Context root: /project verified v1.2.3", "/project verified v1.2.3"))
        for suffix in ("0.4.0", "v 0.4.0", "adopted v0.4.0", "0.4.0 · version v0.4.0"):
            with self.subTest(suffix=suffix), self.assertRaises(invalid):
                checkpoint(f"{root} · {suffix}")

    def test_candidate_order_and_spelling(self):
        parser = runpy.run_path(str(WORKBENCH / "bin" / "workbench_changelog.py"))
        names = ["v0.4.2", "v0.5.0-rc.1", "v0.5.0-rc.2", "v0.5.0-rc.10", "v0.5.0", "v0.5.1"]
        root = "Context root: . · "
        versions = []
        for name in names:
            field = parser["checkpoint"](root + "verified " + name)
            version = parser["version_checkpoint"](field)
            self.assertEqual(parser["version_text"](version), name)
            versions.append(version)
        for earlier, later in zip(versions, versions[1:]):
            self.assertLess(earlier, later)

        with self.assertRaises(parser["InvalidCheckpoint"]):
            parser["checkpoint"](root + "version v0.5.0-rc.1")
        baseline = "## v0.4.0 (2026-10-09)"
        for name in ("v0.5.0-rc.0", "v0.5.0-rc.01", "v0.5.1-rc.1", "v0.5.0-rc.1-dirty"):
            with self.subTest(name=name):
                with self.assertRaises(parser["InvalidCheckpoint"]):
                    parser["checkpoint"](root + "verified " + name)
                with self.assertRaises(parser["Unusable"]):
                    parser["versions"]([f"## {name} (2026-12-15)", baseline])
        with self.assertRaisesRegex(parser["Unusable"], "newest"):
            parser["versions"](["## v0.6.0 (2026-12-16)", "Project upgrade: required",
                                "## v0.5.0-rc.1 (2026-12-15)", baseline])

    def test_candidate_tags_and_promotion(self):
        for name in ("v0.6.0-rc.1", "v0.6.0-rc.2", "v0.6.0"):
            (self.checkout / "CHANGELOG.md").write_text(CHANGES.replace("v0.6.0", name))
            self.commit(self.checkout, name)
            self.tag(name)
            self.assert_version(name)
        self.commit(self.checkout, "wrong tag")
        self.tag("v0.6.0-rc.3")
        self.assert_error(self.version(), "tag v0.6.0-rc.3 conflicts with the newest CHANGELOG entry v0.6.0")

    def test_git_unavailable_or_failed(self):
        commands = self.folder / "commands"
        commands.mkdir()
        (commands / "python3").symlink_to(sys.executable)
        env = self.env | {"PATH": str(commands)}
        self.assert_git_unknown(self.version(env=env), "git", "Git unavailable")
        git = commands / "git"
        git.write_text("#!/bin/sh\nprintf 'repository check failed\\n' >&2\nexit 1\n")
        git.chmod(0o644)
        self.assert_git_unknown(self.version(env=env), "git", "Git unavailable")
        git.chmod(0o755)
        self.assert_git_unknown(self.version(env=env), "repository check failed")

    def test_shallow_clone_at_matching_tag_or_without_tags(self):
        self.tag("v0.6.0")
        tagged = self.folder / "tagged"
        untagged = self.folder / "untagged"
        self.git(self.folder, "clone", "-q", "--depth=1", "--branch", "v0.6.0", self.checkout.as_uri(), str(tagged))
        self.git(self.folder, "clone", "-q", "--depth=1", "--no-tags", self.checkout.as_uri(), str(untagged))
        self.assert_version("v0.6.0", script=tagged / "install")
        commit = self.git(untagged, "rev-parse", "--short", "HEAD")
        self.assert_version(commit.strip(), script=untagged / "install")

    def test_conflicting_exact_release_tag_is_an_error(self):
        self.tag("v0.4.0")
        expected = "tag v0.4.0 conflicts with the newest CHANGELOG entry v0.6.0"
        self.assert_error(self.version(), expected)
        (self.checkout / "local note.txt").write_text("dirty checkout")
        self.assert_error(self.version(), expected)

    # Tags.

    def test_release_tag_then_a_commit_past_it(self):
        self.tag("v0.6.0")
        self.assert_version("v0.6.0")
        later = self.commit(self.checkout, "second")
        self.assert_version(f"v0.6.0-1-g{later}")

    def test_no_tag_gives_the_short_commit(self):
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.assert_version(commit)

    def test_a_lightweight_tag_is_ignored(self):
        self.git(self.checkout, "tag", "v0.6.0")
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.assert_version(commit)

    def test_invalid_names_above_a_valid_tag_are_skipped(self):
        self.tag("v0.6.0")
        later = self.commit(self.checkout, "second")
        for name in ("v0.6.0-rc.0", "v0.6.0-rc.01", "v0.6.1-rc.1",
                     "vnotes.2.rc1", "v0.4.0-rc1", "v0.4", "release/v0.4.0", "0.4.0",
                     "v00.6.0", "v0.06.0", "v0.6.00", "v0.1234567890.0"):
            self.tag(name)
        self.git(self.checkout, "tag", "v0.9.0")  # lightweight, even when closer
        self.assert_version(f"v0.6.0-1-g{later}")

    def test_a_tag_on_another_branch_is_not_reachable(self):
        self.git(self.checkout, "switch", "-q", "-c", "side")
        self.commit(self.checkout, "side work")
        self.tag("v0.9.0")
        self.git(self.checkout, "switch", "-q", "main")
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.assert_version(commit)

    # Local edits.

    def test_a_changed_file_is_dirty(self):
        self.tag("v0.6.0")
        with open(self.checkout / "CHANGELOG.md", "a", encoding="utf-8") as file:
            file.write("\n## Note: a local note (2026-11-22)\n")
        self.assert_version("v0.6.0-dirty")

    def test_an_untracked_file_is_dirty_and_nothing_is_written(self):
        """The status is this checkout's own: a clean personal installation
        doesn't hide it. The run leaves the index as it was."""
        personal = self.repository(self.home / ".agents" / "context-workbench")
        self.tag("v0.6.0", personal)
        self.tag("v0.6.0")
        (self.checkout / "notes.txt").write_text("mine\n")
        before = self.metadata()
        self.assert_version("v0.6.0-dirty")
        self.assertEqual(self.metadata(), before)
        self.assert_version("v0.6.0", script=personal / "install")

    def test_a_stale_index_entry_is_not_refreshed(self):
        """A tracked file with a new timestamp and the same content gives Git
        cached information to refresh. It must not."""
        self.tag("v0.6.0")
        os.utime(self.checkout / "CHANGELOG.md", ns=(1_600_000_000 * 10**9, 1_600_000_000 * 10**9))
        before = self.metadata()
        self.assert_version("v0.6.0")
        self.assertEqual(self.metadata(), before)

    def test_a_split_index_still_gives_the_version(self):
        """Git refreshes the shared index file's time whenever it reads a
        split index. Nothing else in .git changes: no content, no other time."""
        self.tag("v0.6.0")
        self.git(self.checkout, "update-index", "--split-index")
        (self.checkout / ".git" / ("sharedindex." + "ab" * 20)).write_bytes(b"")
        before = self.metadata()
        self.assert_version("v0.6.0")
        after = self.metadata()
        self.assertEqual({path: entry[:2] for path, entry in after.items()},
                         {path: entry[:2] for path, entry in before.items()})
        touched = [path for path in after if after[path] != before[path]]
        self.assertTrue(all(os.path.basename(path).startswith("sharedindex.") for path in touched), touched)

    def test_a_submodule_is_not_read(self):
        """Git would read a populated submodule's index, and update a split
        one, to report its state. The version doesn't look inside."""
        library = self.repository(self.folder / "library")
        self.git(self.checkout, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(library), "lib")
        self.commit(self.checkout, "add a submodule")
        self.tag("v0.6.0")
        self.git(self.checkout / "lib", "update-index", "--split-index")
        (self.checkout / "lib" / "notes.txt").write_text("inside the submodule\n")
        before = self.metadata()
        self.assert_version("v0.6.0")
        self.assertEqual(self.metadata(), before)
        # A changed submodule commit is the parent checkout's own change.
        self.commit(self.checkout / "lib", "library moves on")
        self.git(self.checkout, "add", "lib")
        self.assert_version("v0.6.0-dirty")

    def test_a_personally_ignored_file_still_counts(self):
        ignore = self.home / ".config" / "git" / "ignore"
        ignore.parent.mkdir(parents=True)
        ignore.write_text("notes.txt\n")
        self.tag("v0.6.0")
        (self.checkout / "notes.txt").write_text("mine\n")
        self.assert_version("v0.6.0-dirty")

    # Whose metadata.

    def test_an_unpacked_copy_is_unknown(self):
        copy = self.unpack(self.folder / "unpacked")
        self.assert_version("unknown (Git unavailable: no .git metadata in this checkout)", script=copy / "install")

    def test_an_unpacked_copy_inside_another_repository_is_unknown(self):
        self.tag("v0.6.0")
        copy = self.unpack(self.checkout / "vendor" / "workbench")
        self.assert_version("unknown (Git unavailable: no .git metadata in this checkout)", script=copy / "install")

    def test_a_project_installation_reached_through_its_source_link(self):
        self.tag("v0.6.0")
        project = self.folder / "My project"
        (project / ".agents").mkdir(parents=True)
        self.git(project, "init", "-q")
        os.symlink(self.checkout, project / ".agents" / "context-workbench")
        self.assert_version("v0.6.0", script=project / ".agents" / "context-workbench" / "install")

    def test_a_linked_worktree_is_its_own_checkout(self):
        """Its HEAD decides, not the main checkout's, and not an inherited
        GIT_DIR that names another repository."""
        self.tag("v0.6.0")
        worktree = self.folder / "linked worktree"
        self.git(self.checkout, "worktree", "add", "-q", "-b", "next", str(worktree))
        later = self.commit(worktree, "worktree only")
        other = self.repository(self.folder / "other")
        self.tag("v7.7.7", other)
        link = self.folder / "source link"
        os.symlink(worktree, link)
        env = self.env | {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other)}
        self.assert_version(f"v0.6.0-1-g{later}", script=link / "install", env=env)
        self.assert_version("v0.6.0")

    def test_a_copied_worktree_pointer_is_refused(self):
        """Another folder holding a copy of a linked worktree's .git file
        must not report that worktree's version."""
        self.tag("v0.6.0")
        worktree = self.folder / "linked worktree"
        self.git(self.checkout, "worktree", "add", "-q", "-b", "next", str(worktree))
        copy = self.unpack(self.folder / "copied")
        shutil.copy2(worktree / ".git", copy / ".git")
        self.assert_git_unknown(self.version(script=copy / "install"), "does not describe this folder")
        self.assert_version("v0.6.0", script=worktree / "install")

    def test_a_tag_object_with_another_name_is_skipped(self):
        """A ref named like a release whose tag object says otherwise never
        supplies the version, and doesn't hide a valid release."""
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.tag("v0.2.0")
        self.git(self.checkout, "update-ref", "refs/tags/v0.3.0", "refs/tags/v0.2.0")
        self.git(self.checkout, "update-ref", "-d", "refs/tags/v0.2.0")
        self.assert_version(commit)
        self.commit(self.checkout, "second")
        self.tag("v0.6.0")
        self.assert_version("v0.6.0")

    def test_a_worktree_without_its_back_pointer_is_refused(self):
        self.tag("v0.6.0")
        worktree, metadata = self.worktree()
        os.remove(metadata / "gitdir")
        copy = self.unpack(self.folder / "copied")
        shutil.copy2(worktree / ".git", copy / ".git")
        self.assert_git_unknown(self.version(script=copy / "install"), "does not describe this folder")

    def test_a_worktree_folder_whose_name_is_not_utf8(self):
        self.tag("v0.6.0")
        try:
            worktree, _ = self.worktree(os.fsdecode(b"linked \xff worktree"))
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("this filesystem refuses names that aren't UTF-8")
        self.assert_version("v0.6.0", script=worktree / "install")

    def test_a_back_pointer_that_is_not_utf8_is_read_as_a_path(self):
        """Where the filesystem refuses such names, the pointer is still
        read as bytes: it names another folder, so the checkout is refused
        for that reason and not for its encoding."""
        self.tag("v0.6.0")
        worktree, metadata = self.worktree()
        (metadata / "gitdir").write_bytes(os.fsencode(self.folder) + b"/other \xff folder/.git\n")
        self.assert_git_unknown(self.version(script=worktree / "install"), "does not describe this folder")

    def test_a_worktree_with_a_relative_back_pointer(self):
        self.tag("v0.6.0")
        worktree, metadata = self.worktree()
        (metadata / "gitdir").write_text(os.path.relpath(worktree / ".git", metadata) + "\n")
        self.assert_version("v0.6.0", script=worktree / "install")

    def test_a_tag_name_with_a_unicode_line_break_is_skipped(self):
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.tag("v0.6.0\u2028rc1")
        self.assert_version(commit)

    def test_broken_metadata_is_an_error(self):
        self.tag("v0.6.0")
        cases = {
            "a .git file that names nothing": lambda path: (path / ".git").write_text("gitdir: /nonexistent/place\n"),
            "a .git file that is not a pointer": lambda path: (path / ".git").write_text("not a pointer\n"),
            "an empty .git folder": lambda path: (path / ".git").mkdir(),
            "a dangling .git link": lambda path: os.symlink(path / "missing", path / ".git"),
        }
        for number, (name, damage) in enumerate(cases.items()):
            with self.subTest(name):
                # Inside a tagged repository: its version must not leak in.
                copy = self.unpack(self.checkout / "vendor" / f"copy {number}")
                damage(copy)
                self.assert_git_unknown(self.version(script=copy / "install"), "git")

    def test_a_repository_without_a_commit_is_an_error(self):
        copy = self.unpack(self.folder / "empty repository")
        self.git(copy, "init", "-q")
        self.assert_git_unknown(self.version(script=copy / "install"), "git")

    # The CHANGELOG.

    def test_an_unusable_changelog_is_an_error(self):
        self.tag("v0.6.0")
        release = "## v0.4.0 (2026-10-09)"
        cases = {
            "no release": changelog("## Note: only a note"),
            "missing minor": changelog("## v0.6.0 (2026-10-09)", release),
            "patch without minor": changelog("## v0.5.1 (2026-10-09)", release),
            "a repeat": changelog(release, release),
            "oldest first": changelog(release, "## v0.5.0 (2026-10-09)"),
            "baseline missing": changelog("## v0.5.0 (2026-10-09)"),
            "after the baseline": changelog(release, "## v0.3.0 (2026-10-09)"),
            "a leading zero": changelog("## v0.05.0 (2026-10-09)", release),
            "capital V": changelog("## V0.5.0 (2026-10-09)", release),
            "punctuation inside a version": changelog("## v.0.5.0 (2026-10-09)", release),
            "version with a label": changelog("## Version 0.5.0 (2026-10-09)", release),
            "no version prefix": changelog("## 0.5.0 (2026-10-09)", release),
            "an impossible date": changelog("## v0.4.0 (2026-02-30)"),
            "an old numbered heading": changelog("## Change 5: obsolete (2026-10-09)", release),
            "too many digits": changelog(f"## v0.{'9' * 5000}.0 (2026-10-09)", release),
            "an indented malformed heading": changelog("   ## v0.5.0(2026-10-09)", release),
        }
        for name, text in cases.items():
            with self.subTest(name):
                (self.checkout / "CHANGELOG.md").write_text(text, encoding="utf-8")
                self.assert_error(self.version(), "CHANGELOG.md")
        with self.subTest("missing"):
            os.remove(self.checkout / "CHANGELOG.md")
            self.assert_error(self.version(), "CHANGELOG.md")
        with self.subTest("a folder"):
            (self.checkout / "CHANGELOG.md").mkdir()
            self.assert_error(self.version(), "CHANGELOG.md")
        with self.subTest("a pipe, which must not be opened"):
            os.rmdir(self.checkout / "CHANGELOG.md")
            os.mkfifo(self.checkout / "CHANGELOG.md")
            self.assert_error(self.version(), "CHANGELOG.md")
        with self.subTest("not text"):
            os.remove(self.checkout / "CHANGELOG.md")
            (self.checkout / "CHANGELOG.md").write_bytes(b"\xff\xfe## Change 3: a (2026-10-09)\n")
            self.assert_error(self.version(), "CHANGELOG.md")

    def test_fenced_examples_and_notes_never_count(self):
        heading = "## v0.7.0 (2026-10-12)"
        examples = {
            "a plain fence": "```text\n{h}\n```\n",
            "a long fence with a short inner fence": "````text\n```\n{h}\n````\n",
            "mixed delimiters": "~~~\n```\n{h}\n```\n~~~\n",
            "a fence-like line that doesn't close": "```\n``` text\n{h}\n```\n",
            "a fence left open to the end": "```\n{h}\n",
            "a note": "## Note: something else (2026-10-12)\n",
            "an ordinary numeric title": "## 2026 plans\n",
        }
        for name, example in examples.items():
            with self.subTest(name):
                (self.checkout / "CHANGELOG.md").write_text(CHANGES + "\n" + example.format(h=heading),
                                                            encoding="utf-8")
                code, out, err = self.version()
                self.assertEqual((code, err), (0, ""))
                self.assertEqual(out.splitlines()[1:], ["Project upgrade target: v0.6.0", "Software minor: v0.6"])

    def test_a_heading_after_a_closed_fence_counts(self):
        text = "````text\n```\n## Change x: inside\n```\n````\n\n## v0.7.0 (2026-10-12)\n\nProject upgrade: required\n\n" + CHANGES
        (self.checkout / "CHANGELOG.md").write_text(text, encoding="utf-8")
        code, out, err = self.version()
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(out.splitlines()[1:], ["Project upgrade target: v0.7.0", "Software minor: v0.7"])

    def test_unreleased_checklist_does_not_advance_the_target(self):
        changes = "## Unreleased · v0.7.0\n\nCheck the project.\n\n" + CHANGES
        (self.checkout / "CHANGELOG.md").write_text(changes, encoding="utf-8")
        self.commit(self.checkout, "stage the next checklist")
        self.tag("v0.6.0")
        self.assert_version("v0.6.0")

    def test_optional_minor_and_patch_keep_last_required_upgrade_offline(self):
        copy = self.unpack(self.folder / "without Git")
        history = ("## v0.7.2 (2026-11-10)\n\nProject upgrade: none\n\n"
                   "## v0.7.0 (2026-11-09)\n\nProject upgrade: none\n\n" + CHANGES)
        path = copy / "CHANGELOG.md"
        for prefix, software, target in (
                ("", "v0.7", "v0.6.0"),
                ("## Unreleased\n\nSoftware minor: v0.8\n\n", "v0.8", "v0.6.0"),
                ("## v0.8.0-rc.12 (2026-11-11)\n\nProject upgrade: required\n\n", "v0.8", "v0.8.0")):
            with self.subTest(prefix=prefix):
                example = "\n~~~\nSoftware minor: v0.9\nProject upgrade: required\n~~~\n"
                path.write_text(prefix + history + example)
                self.assert_version("unknown (Git unavailable: no .git metadata in this checkout)",
                                    target=target, software=software, script=copy / "install")
        path.write_text(history)
        shutil.copy2(path, self.checkout / "CHANGELOG.md")
        self.commit(self.checkout, "optional minor and compatible patch")
        self.tag("v0.7.2")
        self.assert_version("v0.7.2", software="v0.7")

    def test_invalid_declarations_never_produce_a_partial_version(self):
        release = "## v0.7.0 (2026-11-08)\n\n"
        draft = "## Unreleased\n\n"
        for prefix in (release, release + "Project upgrade: yes",
                       release + "Project upgrade: none\nProject upgrade: required",
                       release + "Text.\nProject upgrade: required",
                       "## v0.6.1 (2026-11-08)\nProject upgrade: required",
                       "Software minor: v0.7", draft + "Software minor: v0.06",
                       draft + "Software minor: v0.8", draft + "Software minor: v1.0",
                       draft + "Software minor: v0.6", draft + "Software minor: v0.7\nSoftware minor: v0.7",
                       draft + "Project upgrade: required", draft + draft + "Software minor: v0.7",
                       release + "Software minor: v0.7\nProject upgrade: none"):
            with self.subTest(prefix=prefix):
                (self.checkout / "CHANGELOG.md").write_text(prefix + "\n\n" + CHANGES)
                self.assert_error(self.version(), "CHANGELOG.md")

    def test_an_exact_release_cannot_claim_future_software(self):
        (self.checkout / "CHANGELOG.md").write_text("## Unreleased\n\nSoftware minor: v0.7\n\n" + CHANGES)
        self.commit(self.checkout, "staged capability")
        self.tag("v0.6.0")
        self.assert_error(self.version(), "Software minor")

    def test_a_copy_without_the_changelog_reader_is_an_error(self):
        os.remove(self.checkout / "bin" / "workbench_changelog.py")
        self.assert_error(self.version(), "workbench_changelog.py")

    def test_the_shipped_changelog_is_usable(self):
        shutil.copy2(WORKBENCH / "CHANGELOG.md", self.checkout / "CHANGELOG.md")
        code, out, err = self.version()
        self.assertEqual((code, err), (0, ""))
        # Check the actual release decision independently of the reader.
        self.assertEqual(out.splitlines()[1:], ["Project upgrade target: v0.5.0", "Software minor: v0.6"])

    # No other option.

    def test_every_other_option_is_refused(self):
        self.tag("v0.6.0")
        project = str(self.folder)
        others = (["--check"], ["--uninstall"], ["--help"], ["-h"], ["--project", project],
                  ["--within", project], ["--standalone"], ["--parent-rules", "AGENTS.md"], ["--update-rules"],
                  ["--show-personal-skills"], ["--personal-skill-dir", project], ["--no-personal-skills"],
                  ["--version"], ["extra"])
        for other in others:
            with self.subTest(after=other):
                self.assert_error(self.version(*other), "--version takes no other option")
            with self.subTest(before=other):
                self.assert_error(self.version(before=other), "--version takes no other option")
        valued = subprocess.run([str(self.checkout / "install"), "--version=1"], cwd=self.folder, env=self.env,
                                capture_output=True, text=True, timeout=30)
        self.assert_error((valued.returncode, valued.stdout, valued.stderr), "--version")
        self.assertEqual(os.listdir(self.home), [".gitconfig"])


if __name__ == "__main__":
    unittest.main()
