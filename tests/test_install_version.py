"""install --version, in disposable checkouts with their own Git metadata."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


WORKBENCH = Path(__file__).resolve().parents[1]


def changelog(*headings):
    return "# Changelog\n\n" + "".join(f"{h}\n\nText.\n\n" for h in headings)


CHANGES = changelog(*(f"## Change {n}: change {n} (2026-11-0{n + 1})" for n in reversed(range(3, 7))))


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

    def assert_version(self, expected, **options):
        self.assertEqual(self.version(**options), (0, f"{expected} · change 6\n", ""))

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

    # Tags.

    def test_release_tag_then_a_commit_past_it(self):
        self.tag("v0.3.0")
        self.assert_version("v0.3.0")
        later = self.commit(self.checkout, "second")
        self.assert_version(f"v0.3.0-1-g{later}")

    def test_no_tag_gives_the_short_commit(self):
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.assert_version(commit)

    def test_a_lightweight_tag_is_ignored(self):
        self.git(self.checkout, "tag", "v0.3.0")
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.assert_version(commit)

    def test_invalid_names_above_a_valid_tag_are_skipped(self):
        self.tag("v0.3.0")
        later = self.commit(self.checkout, "second")
        for name in ("vnotes.2.rc1", "v0.4.0-rc1", "v0.4", "release/v0.4.0", "0.4.0"):
            self.tag(name)
        self.assert_version(f"v0.3.0-1-g{later}")

    def test_a_tag_on_another_branch_is_not_reachable(self):
        self.git(self.checkout, "switch", "-q", "-c", "side")
        self.commit(self.checkout, "side work")
        self.tag("v0.9.0")
        self.git(self.checkout, "switch", "-q", "main")
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.assert_version(commit)

    # Local edits.

    def test_a_changed_file_is_dirty(self):
        self.tag("v0.3.0")
        with open(self.checkout / "CHANGELOG.md", "a", encoding="utf-8") as file:
            file.write("\n## Note: a local note (2026-11-22)\n")
        self.assert_version("v0.3.0-dirty")

    def test_an_untracked_file_is_dirty_and_nothing_is_written(self):
        """The status is this checkout's own: a clean personal installation
        doesn't hide it. The run leaves the index as it was."""
        personal = self.repository(self.home / ".agents" / "context-workbench")
        self.tag("v9.9.9", personal)
        self.tag("v0.3.0")
        (self.checkout / "notes.txt").write_text("mine\n")
        before = self.metadata()
        self.assert_version("v0.3.0-dirty")
        self.assertEqual(self.metadata(), before)
        self.assert_version("v9.9.9", script=personal / "install")

    def test_a_stale_index_entry_is_not_refreshed(self):
        """A tracked file with a new timestamp and the same content gives Git
        cached information to refresh. It must not."""
        self.tag("v0.3.0")
        os.utime(self.checkout / "CHANGELOG.md", ns=(1_600_000_000 * 10**9, 1_600_000_000 * 10**9))
        before = self.metadata()
        self.assert_version("v0.3.0")
        self.assertEqual(self.metadata(), before)

    def test_a_split_index_still_gives_the_version(self):
        """Git refreshes the shared index file's time whenever it reads a
        split index. Nothing else in .git changes: no content, no other time."""
        self.tag("v0.3.0")
        self.git(self.checkout, "update-index", "--split-index")
        (self.checkout / ".git" / ("sharedindex." + "ab" * 20)).write_bytes(b"")
        before = self.metadata()
        self.assert_version("v0.3.0")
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
        self.tag("v0.3.0")
        self.git(self.checkout / "lib", "update-index", "--split-index")
        (self.checkout / "lib" / "notes.txt").write_text("inside the submodule\n")
        before = self.metadata()
        self.assert_version("v0.3.0")
        self.assertEqual(self.metadata(), before)
        # A changed submodule commit is the parent checkout's own change.
        self.commit(self.checkout / "lib", "library moves on")
        self.git(self.checkout, "add", "lib")
        self.assert_version("v0.3.0-dirty")

    def test_a_personally_ignored_file_still_counts(self):
        ignore = self.home / ".config" / "git" / "ignore"
        ignore.parent.mkdir(parents=True)
        ignore.write_text("notes.txt\n")
        self.tag("v0.3.0")
        (self.checkout / "notes.txt").write_text("mine\n")
        self.assert_version("v0.3.0-dirty")

    # Whose metadata.

    def test_an_unpacked_copy_is_unknown(self):
        copy = self.unpack(self.folder / "unpacked")
        self.assert_version("unknown", script=copy / "install")

    def test_an_unpacked_copy_inside_another_repository_is_unknown(self):
        self.tag("v0.3.0")
        copy = self.unpack(self.checkout / "vendor" / "workbench")
        self.assert_version("unknown", script=copy / "install")

    def test_a_project_installation_reached_through_its_source_link(self):
        self.tag("v0.3.0")
        project = self.folder / "My project"
        (project / ".agents").mkdir(parents=True)
        self.git(project, "init", "-q")
        os.symlink(self.checkout, project / ".agents" / "context-workbench")
        self.assert_version("v0.3.0", script=project / ".agents" / "context-workbench" / "install")

    def test_a_linked_worktree_is_its_own_checkout(self):
        """Its HEAD decides, not the main checkout's, and not an inherited
        GIT_DIR that names another repository."""
        self.tag("v0.3.0")
        worktree = self.folder / "linked worktree"
        self.git(self.checkout, "worktree", "add", "-q", "-b", "next", str(worktree))
        later = self.commit(worktree, "worktree only")
        other = self.repository(self.folder / "other")
        self.tag("v7.7.7", other)
        link = self.folder / "source link"
        os.symlink(worktree, link)
        env = self.env | {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other)}
        self.assert_version(f"v0.3.0-1-g{later}", script=link / "install", env=env)
        self.assert_version("v0.3.0")

    def test_a_copied_worktree_pointer_is_refused(self):
        """Another folder holding a copy of a linked worktree's .git file
        must not report that worktree's version."""
        self.tag("v0.3.0")
        worktree = self.folder / "linked worktree"
        self.git(self.checkout, "worktree", "add", "-q", "-b", "next", str(worktree))
        copy = self.unpack(self.folder / "copied")
        shutil.copy2(worktree / ".git", copy / ".git")
        self.assert_error(self.version(script=copy / "install"), "does not describe this folder")
        self.assert_version("v0.3.0", script=worktree / "install")

    def test_a_tag_object_with_another_name_is_skipped(self):
        """A ref named like a release whose tag object says otherwise never
        supplies the version, and doesn't hide a valid release."""
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.tag("v0.2.0")
        self.git(self.checkout, "update-ref", "refs/tags/v0.3.0", "refs/tags/v0.2.0")
        self.git(self.checkout, "update-ref", "-d", "refs/tags/v0.2.0")
        self.assert_version(commit)
        self.commit(self.checkout, "second")
        self.tag("v0.4.0")
        self.assert_version("v0.4.0")

    def test_a_worktree_without_its_back_pointer_is_refused(self):
        self.tag("v0.3.0")
        worktree, metadata = self.worktree()
        os.remove(metadata / "gitdir")
        copy = self.unpack(self.folder / "copied")
        shutil.copy2(worktree / ".git", copy / ".git")
        self.assert_error(self.version(script=copy / "install"), "does not describe this folder")

    def test_a_worktree_folder_whose_name_is_not_utf8(self):
        self.tag("v0.3.0")
        try:
            worktree, _ = self.worktree(os.fsdecode(b"linked \xff worktree"))
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("this filesystem refuses names that aren't UTF-8")
        self.assert_version("v0.3.0", script=worktree / "install")

    def test_a_back_pointer_that_is_not_utf8_is_read_as_a_path(self):
        """Where the filesystem refuses such names, the pointer is still
        read as bytes: it names another folder, so the checkout is refused
        for that reason and not for its encoding."""
        self.tag("v0.3.0")
        worktree, metadata = self.worktree()
        (metadata / "gitdir").write_bytes(os.fsencode(self.folder) + b"/other \xff folder/.git\n")
        self.assert_error(self.version(script=worktree / "install"), "does not describe this folder")

    def test_a_worktree_with_a_relative_back_pointer(self):
        self.tag("v0.3.0")
        worktree, metadata = self.worktree()
        (metadata / "gitdir").write_text(os.path.relpath(worktree / ".git", metadata) + "\n")
        self.assert_version("v0.3.0", script=worktree / "install")

    def test_a_tag_name_with_a_unicode_line_break_is_skipped(self):
        commit = self.git(self.checkout, "rev-parse", "--short", "HEAD").strip()
        self.tag("v0.3.0\u2028rc1")
        self.assert_version(commit)

    def test_broken_metadata_is_an_error(self):
        self.tag("v0.3.0")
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
                self.assert_error(self.version(script=copy / "install"), "git")

    def test_a_repository_without_a_commit_is_an_error(self):
        copy = self.unpack(self.folder / "empty repository")
        self.git(copy, "init", "-q")
        self.assert_error(self.version(script=copy / "install"), "git")

    # The CHANGELOG.

    def test_an_unusable_changelog_is_an_error(self):
        self.tag("v0.3.0")
        cases = {
            "no numbered change": changelog("## Note: only a note (2026-10-09)"),
            "a gap": changelog("## Change 5: b (2026-10-09)", "## Change 3: a (2026-10-09)"),
            "a repeat": changelog("## Change 4: c (2026-10-09)", "## Change 4: b (2026-10-09)",
                                  "## Change 3: a (2026-10-09)"),
            "oldest first": changelog("## Change 3: a (2026-10-09)", "## Change 4: b (2026-10-09)"),
            "the baseline is gone": changelog("## Change 5: b (2026-10-09)", "## Change 4: a (2026-10-09)"),
            "a leading zero": changelog("## Change 05: c (2026-10-09)", "## Change 4: b (2026-10-09)",
                                        "## Change 3: a (2026-10-09)"),
            "a malformed heading": changelog("## Change three: c (2026-10-09)", "## Change 3: a (2026-10-09)"),
            "an empty title": changelog("## Change 3:   (2026-10-09)"),
            "an impossible date": changelog("## Change 3: a (2026-02-30)"),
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
        heading = "## Change 7: example only (2026-10-12)"
        examples = {
            "a plain fence": "```text\n{h}\n```\n",
            "a long fence with a short inner fence": "````text\n```\n{h}\n````\n",
            "mixed delimiters": "~~~\n```\n{h}\n```\n~~~\n",
            "a fence-like line that doesn't close": "```\n``` text\n{h}\n```\n",
            "a fence left open to the end": "```\n{h}\n",
            "a note": "## Note: something else (2026-10-12)\n",
        }
        for name, example in examples.items():
            with self.subTest(name):
                (self.checkout / "CHANGELOG.md").write_text(CHANGES + "\n" + example.format(h=heading),
                                                            encoding="utf-8")
                code, out, err = self.version()
                self.assertEqual((code, err), (0, ""))
                self.assertTrue(out.endswith(" · change 6\n"), out)

    def test_a_heading_after_a_closed_fence_counts(self):
        text = "````text\n```\n## Change x: inside\n```\n````\n\n## Change 7: real (2026-10-12)\n\n" + CHANGES
        (self.checkout / "CHANGELOG.md").write_text(text, encoding="utf-8")
        code, out, err = self.version()
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.endswith(" · change 7\n"), out)

    def test_a_copy_without_the_changelog_reader_is_an_error(self):
        os.remove(self.checkout / "bin" / "workbench_changelog.py")
        self.assert_error(self.version(), "workbench_changelog.py")

    def test_the_shipped_changelog_is_usable(self):
        shutil.copy2(WORKBENCH / "CHANGELOG.md", self.checkout / "CHANGELOG.md")
        code, out, err = self.version()
        self.assertEqual((code, err), (0, ""))
        self.assertRegex(out, r" · change [0-9]+\n\Z")

    # No other option.

    def test_every_other_option_is_refused(self):
        self.tag("v0.3.0")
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
