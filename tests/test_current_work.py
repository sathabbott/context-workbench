"""Current work uses the existing project files. These checks never launch a client."""
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

suite = runpy.run_path(str(Path(__file__).with_name("run-tests")))
header = suite["header"]
index = suite["index"]


class CurrentWorkTests(suite["Base"]):
    minors = (6, 5, 4)

    def setUp(self):
        super().setUp()
        self.project = Path(self.make_root())
        self.use_pair(self.project)
        self.context = self.project / "context"
        self.record = self.context / "main/state.md"
        self.marker_file = self.project / "WORKBENCH.md"
        self.index = self.context / "README.md"

    def status(self, *args, expected=0):
        code, out, err = self.run_bin("context-status", *args, cwd=self.project)
        self.assertEqual((code, err), (expected, ""), out + err)
        self.assertTrue(out.endswith(f" · Exit {expected}\n"), out)
        self.assertIn("no permission", out)
        return out

    def test_records_show_scopes_sources_and_owner_slots(self):
        text = """## Now

- **Current work** · Review appendix. See [limits](#limits).
  - Owner: Lee
  - [ ] **Next** · Ask for corrected data.
    - Owner: unassigned
    - **Waiting for** · The editor
      will provide the data.
  - **Hold** · Do not send the appendix pending approval.
  - **Hold** · Retain raw files until the archive confirms receipt.
- [ ] **Current work** · Independent route
  - Owner: River
  - **Next** · Proceed with the approved draft.
    - Owner: River

### Limits

- **Hold** · No public distribution of the draft
  until [the release decision](#decision).
"""
        self.record.write_text(header() + text)
        before = {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()}
        out = self.status()
        self.assertIn("Entry 1 · context/main/state.md", out)
        for n, line in enumerate(text.splitlines(), 8):
            if line and not line.startswith("#"):
                self.assertIn(f"{n} | {line}\n", out)
        self.assertIn("Files 2 · Entries 3 · Gaps 0", out)
        self.assertEqual(before, {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()})
        self.assertClean(self.lint(str(self.record)))

    def test_emphasis_in_wrapped_restrictions_keeps_the_scope_and_step(self):
        self.record.write_text(header() + """- **Current work** · Review
  - Owner: Lee
  - **Hold** · Keep the report with
    **the panel** after delivery.
  - **Next** · Check the count
    - Owner: Jo
    - **Hold** · Do not share
      **without** written consent.
""")
        out = self.status()
        for line in ("11 |     **the panel** after delivery.", "15 |       **without** written consent.",
                     "Entries 1 · Gaps 0"):
            self.assertIn(line, out)

    def test_plan_owners_stay_in_place_without_becoming_orphan_fields(self):
        plan = """1. [x] Choose the range
   - Owner: Lee
2. [ ] Fit the signal
   - Owner: unassigned
3. Write the report
   Owner: Kim
- [ ] Share results
  - Owner: unassigned
"""
        task = """- **Current work** · Analysis
  - Owner: Lee
  - **Next** · See step 2
    - Owner: see step 2
"""
        for owner, entries in (("", 0), (task, 1)):
            self.record.write_text(header() + owner + plan)
            out = self.status()
            self.assertIn(f"Entries {entries} · Gaps 0", out)
            self.assertClean(self.lint("--audit", str(self.record)))
        for invalid in ("  - Owner: Lee", "  - **Next** · No parent",
                        "1. Prepare\n   - Owner: Jo\n   - Owner: Kai", "1. Prepare\n   - Owner:"):
            self.record.write_text(header() + invalid + "\n")
            self.assertIn("Error", self.status(expected=1))

    def test_plan_owners_survive_blank_lines_and_child_lists(self):
        self.record.write_text(header() + """1. Choose the range.

   - Owner: Lee

2. [ ] Fit the signal
   - Check the labels
     - Owner: Chris
   - [ ] Check the inputs
     - Owner: Pat
   - [ ] Review the errors
     Owner: Jo
   - Owner: Kim
""")
        self.assertIn("Entries 0 · Gaps 0", self.status())
        self.assertClean(self.lint("--audit", self.record))
        # An owner matching the parent's indentation cannot replace an existing one.
        self.record.write_text(self.record.read_text() + "   - Owner: Sam\n")
        self.assertIn("duplicate owner", self.status(expected=1))

    def test_unsupported_continuations_and_interrupted_records_are_visible(self):
        self.record.write_text(header() + """- **Hold** · Do not send to anyone except
Lee and the editor.
- **Hold** · Do not share these files
  - Appendix B
  - Raw tables
## Other work
- **Hold** · Real restriction.
""")
        out = self.status()
        self.assertIn("state.md:9 · check possible continuation", out)
        self.assertIn("state.md:11 · check possible continuation", out)
        self.assertIn("Entries 3 · Gaps 2", out)
        self.record.write_text(header() + "- **Current work** · Task\n\n  - Owner: Lee\n")
        self.assertIn("keep fields together", self.status(expected=1))

    def test_scope_in_a_separate_paragraph_or_example_needs_review(self):
        for body in ("\n  - Appendix B\n  - Raw tables", "  > Appendix B",
                     "| Files | Year |\n|---|---|\n| Appendix B | 2026 |",
                     "  ```text\n  Appendix B\n  ```", "  | Files | Year |\n  |---|---|\n  | Appendix B | 2026 |",
                     "\n\n  Appendix B", "  <!-- Appendix B -->"):
            with self.subTest(body=body):
                self.record.write_text(header() + "- **Hold** · Do not share these files\n" + body +
                                       "\n\n- **Hold** · Separate restriction\n")
                out = self.status()
                self.assertIn("check possible continuation", out)
                self.assertIn("Separate restriction", out)
                self.assertNotIn("Appendix B", out)
                self.assertAdvisory(self.lint("--audit", self.record), "check possible continuation")

    def test_unsupported_labels_and_broken_table_wraps_prompt_review(self):
        self.record.write_text(header() + """- __Hold__ · Ask before remaking Figure 3.
- __Next__ · File the report.

| Item | Condition |
|---|---|
| __Hold__ · Ask first | Figure 3 |
| **Hold** · Original tables | Before the author accepts corrections |
and the archive confirms receipt.
""")
        out = self.status()
        self.assertIn("Entries 1 · Gaps 4", out)
        for line in (8, 9, 13, 15):
            self.assertIn(f"state.md:{line} ·", out)
        self.assertIn("Original tables", out)
        self.assertNotIn("Figure 3", out)
        self.assertNotIn("archive confirms", out)
        self.assertAdvisory(self.lint("--audit", self.record), "check possible continuation")

    def test_closing_a_step_or_section_cannot_release_a_hold(self):
        self.record.write_text(header() + """- **Current work** · Report
  - Owner: Kai
  - [x] **Next** · Sent report
    - **Hold** · Do not publish before June.
    - **Hold** · Keep draft for a year.
  - [x] **Next** · Finished task
## Done: analysis
- **Current work** · Obsolete task
  - Owner: former worker
  - **Hold** · pending transfer from Pat to Lee, attempt 3 at r6. Stop changes.
  - [ ] **Next** · Check delivery
- [x] Released copies. Retain a month.
## Now
- **Hold** · Unrelated restriction
""")
        out = self.status()
        for part in ("Sent report", "Do not publish", "Keep draft", "attempt 3 at r6. Stop changes.",
                     "Check delivery", "Unrelated restriction", "state.md:11 · review surviving",
                     "state.md:12 · review surviving", "state.md:19 · check"):
            self.assertIn(part, out)
        for part in ("Finished task", "former worker", "Released copies"):
            self.assertNotIn(part, out)

    def test_surviving_steps_keep_their_owners_and_promises(self):
        self.record.write_text(header() + """- [x] **Current work** · Report
  - [ ] **Next** · Check delivery
    - Owner: Kim
  - **Waiting for** · Editor to reply before v2 goes out.
## Done: prior work
| Task | Worker | Limit |
|---|---|---|
| **Current work** · Report sent | Owner: Lee | Do not circulate before June |
| **Current work** · Historical | Owner: Lee | Complete |
""")
        out = self.status()
        self.assertIn("Owner: Kim", out)
        self.assertNotIn("missing owner", out)
        self.assertIn("Editor to reply", out)
        self.assertIn("state.md:15 · check closed", out)
        self.assertNotIn("state.md:16", out)
        self.assertNotIn("Do not circulate", out)

    def test_unboxed_steps_in_closed_work_are_not_assumed_done(self):
        self.record.write_text(header() + """- [x] **Current work** · Report
  - **Next** · Send the plot
    - Owner: Kim
## Done: fit
- **Current work** · Prior phase
  - **Next** · Check receipt
    - Owner: Jo
| Task | Step |
|---|---|
| **Current work** · Fit | **Next** · Check number |
""")
        out = self.status()
        for item in ("Send the plot", "Owner: Kim", "Check receipt", "Owner: Jo", "Check number"):
            self.assertIn(item, out)
        self.assertNotIn("missing owner", out)
        for n in (9, 13, 17):
            self.assertIn(f"state.md:{n} · review", out)

    def test_prose_warnings_cover_the_old_example_without_flagging_ordinary_bold_words(self):
        self.record.write_text(header() + """**Old** **Text** **Lower**
Omit from talk. Wait for approval to remake it.
Get approval first.
- **Hlod** · Table 2
Awaiting instructions.
The report waits.
Embargoed.
- **Current work** · Analysis
  **Hold:** Do not share.
  - Owner: Lee
""")
        out = self.status()
        self.assertIn("Owner: Lee", out)
        self.assertIn("Do not share.", out)
        for n in (9, 10, 11, 12, 13, 14, 16):
            self.assertIn(f"state.md:{n} · check", out)
        self.assertIn("Entries 1 · Gaps 7", out)

    def test_underscore_labels_prompt_review_without_becoming_fields(self):
        self.record.write_text(header() + """- _Hold_ · Ask first.
- ___Hold___ · Confirm receipt.
- **Current work** · Check wait_time and __init__.py.
  __Hold:__ Keep locally.
  __Hold__ · Ask first.
  - Owner: Kim
""")
        out = self.status()
        for number in (8, 9, 11, 12):
            self.assertIn(f"state.md:{number} · check", out)
        self.assertIn("Entries 1 · Gaps 4", out)
        self.assertIn("Keep locally.", out)
        self.assertNotIn("Confirm receipt.", out)

    def test_owner_between_tables_keeps_each_hold_with_its_header(self):
        self.record.write_text(header() + """1. Compare the tables
   | Table | Limit |
   |---|---|
   | **Hold** · Table 2 | Until Lee replies |
   - Owner: Kim
   | Step | Evidence |
   |---|---|
   | **Hold** · Table 3 | Editor's letter |
""")
        out = self.status()
        self.assertIn("Entries 2 · Gaps 0", out)
        first, second = out.split("Entry 2 ·")
        self.assertIn("Table | Limit", first)
        self.assertIn("Table 2", first)
        self.assertNotIn("Table | Limit", second)
        self.assertIn("Step | Evidence", second)
        self.assertIn("Table 3", second)

    def test_closed_table_warns_about_unchecked_steps(self):
        self.record.write_text(header() + """## Done: prior work
| Scope | Status |
|---|---|
| **Current work** · old task | [ ] Verify the count |
| old task | - [ ] Check files |
""")
        out = self.status()
        self.assertIn("state.md:11 · review unchecked", out)
        self.assertIn("state.md:12 · review unchecked", out)
        self.assertIn("Entries 0", out)

    def test_task_and_hold_rows_keep_original_header_and_escaped_pipes(self):
        text = r"""| Material | Condition | Evidence |
|:---|---|---:|
| **Hold** · A\|B | until 2030 | [letter](decision.md) |
| **Hold** · X | release unconfirmed | ask the editor |
| **Current work** · Check | Owner: Lee | **Waiting for** · editor |
"""
        self.record.write_text(header() + text)
        out = self.status()
        self.assertEqual(out.count("8 | | Material"), 3)
        for line in text.splitlines()[2:]:
            self.assertIn(line, out)
        self.assertIn("Entries 3 · Gaps 0", out)
        self.record.write_text(header() + text + "| **Hold** · Wrong count | missing |\n")
        self.assertIn("cell count", self.status(expected=1))

    def test_only_records_are_live_but_ambiguous_text_is_visible_as_gaps(self):
        self.record.write_text(header() + """~~~~md
```
- **Hold** · fenced example
~~~
~~~~
````
```
- **Hold** · also fenced
````
> - **Hold** · quoted stop
<!--
- **Next** · commented action
-->
- **Hlod** · a typo
- [x] Done. Do not share.
- **Current work** · Task `<!--`
  - **Next** · `publish`
  - **Hold** · Stop
""")
        out = self.status()
        for phrase in ("fenced", "quoted stop", "commented action", "typo", "Done. Do not"):
            self.assertNotIn(phrase, out)
        for phrase in ("`<!--`", "`publish`", "in a quotation", "in a comment", "state.md:21", "state.md:22"):
            self.assertIn(phrase, out)
        self.assertEqual(out.count("missing owner"), 2)
        self.assertClean(self.lint(str(self.record)))

    def test_bad_structure_fails_only_after_verification_including_candidates(self):
        self.record.write_text(header() + """  - **Next** · PRIVATE_VALUE
- **Current work** ·
  - Owner: A
  - Owner: B
   - **Next** · badly nested
- **Hold** ·
| **Hold** · orphan row | explanation |
""")
        body = self.marker_file.read_text()
        for marker in ("", " · version v0.6.0", " · verified v0.5.7"):
            self.marker_file.write_text(body.replace(" · verified v0.6.0", marker))
            self.assertClean(self.lint(str(self.record)))
            out = self.assertAdvisory(self.lint("--audit", str(self.record)), "current work")
            self.assertNotIn("PRIVATE_VALUE", out)
            self.assertIn("PRIVATE_VALUE", self.status(expected=1))
        for version in ("v0.6.0-rc.1", "v0.6.0"):
            self.marker_file.write_text(body.replace("v0.6.0", version))
            out = self.assertProblems(self.lint(str(self.record)), "bad nesting", "duplicate owner", "empty",
                                      "table header")
            self.assertNotIn("PRIVATE_VALUE", out)
        self.assertProblems(self.lint(cwd=self.project), "current work")
        suite["CentralAuditTests"].stub_install(self)
        out = self.assertProblems(self.run_bin("context-audit", self.project), "current work")
        self.assertNotIn("PRIVATE_VALUE", out)

    def test_incomplete_outranks_structural_errors(self):
        for opening in ("```md", "<!--", "Stop <!-- check"):
            self.record.write_text(header() + f"- **Hold** ·\n{opening}\n- **Hold** · Hidden\n")
            out = self.status(expected=2)
            self.assertIn("unclosed", out)
            self.assertIn("empty Hold", out)
            self.assertNotIn("Hidden", out)
            code, out, err = self.lint(str(self.record))
            self.assertEqual(code, 2)
            self.assertIn("unclosed", err)
            self.assertIn("empty Hold", out)

    def test_index_folders_only_active_bodies_and_no_links(self):
        self.index.write_text(index(("Tasks", [("main/", "active", "Tasks")])))
        for status in ("history", "reference"):
            (self.record.parent / (status + ".md")).write_bytes(header(status).encode() + b"\xff")
        self.record.write_text(header() + "- **Hold** · Selected topic\n")
        other = self.project / "notes/hidden.md"
        self.write(other, header() + "- **Hold** · Never print this\n")
        self.write(self.project / "logs/out.md", other.read_text())
        out = self.status()
        self.assertIn("Selected topic", out)
        self.assertNotIn("Never print", out)
        alias = self.context / "main/alias.md"
        alias.symlink_to(other)
        self.incomplete("link")
        alias.unlink()
        os.link(other, alias)
        self.incomplete("one link")
        alias.unlink()
        self.write(alias, "# No header\n")
        self.incomplete("header")
        self.write(alias, header())
        self.write(self.context / "main/other/AGENTS.md", "nested boundary")
        self.incomplete("nested project")

    def incomplete(self, phrase):
        code, out, err = self.run_bin("context-status", self.project)
        self.assertEqual(code, 2, out + err)
        self.assertNotIn("Never print", out + err)
        self.assertNotIn(" · Exit 0", out)
        self.assertIn(phrase, err)

    def test_misplaced_records_in_index_do_not_leak_into_path_errors(self):
        self.index.write_text(self.index.read_text() + """
## Other

| Material | Authority |
|---|---|
| **Hold** · PRIVATE_VALUE | Editor |
| **Hold**·PRIVATE_VALUE | Editor |
| __Hold__·PRIVATE_VALUE | Editor |
| - **Hold** · PRIVATE_VALUE | Editor |
""")
        suite["CentralAuditTests"].stub_install(self)
        for args in (("context-lint", self.index), ("context-lint", "--audit", self.project),
                     ("context-audit", self.project)):
            with self.subTest(command=args[0]):
                out = self.assertProblems(self.run_bin(*args), "first cell must be a path", "move live records")
                self.assertNotIn("PRIVATE_VALUE", out)
        self.incomplete("index row")
        # A filesystem error must keep the same privacy as a missing path.
        self.index.write_text(self.index.read_text() + "| __Hold__·PRIVATE_VALUE" + "a" * 5000 + " | Editor |\n")
        code, out, err = self.lint(str(self.index))
        self.assertEqual(code, 2)
        self.assertNotIn("PRIVATE_VALUE", out + err)
        self.assertIn("cannot check", err)

    def test_label_like_file_names_still_work_in_the_index(self):
        name = "__Table__·limits.md"
        self.write(self.context / name, header() + "Source material\n")
        self.index.write_text(self.index.read_text() +
                              f"\n## Files\n\n| File | Status |\n|---|---|\n| {name} | active |\n")
        self.assertClean(self.lint(str(self.index)))
        self.assertIn("Files 3", self.status())

    def test_nested_context_folder_stops_before_reading_its_index_body(self):
        self.write(self.context / "AGENTS.md", "nested project")
        self.index.write_bytes(header().encode() + b"\xff")
        self.incomplete("nested project")

    def test_no_missing_root_or_incomplete_inventory_looks_empty(self):
        self.assertError(self.run_bin("context-status", self.tmp), "no single task root")
        self.index.write_text(index())
        self.incomplete("missing from")
        self.index.write_text(index(("Tasks", [("main/", "active", "Tasks"), ("lost.md", "active", "Lost")])))
        self.incomplete("missing file")
        self.record.unlink()
        self.record.parent.rmdir()
        self.index.write_text(index())
        self.assertIn("Entries 0 · Gaps 0", self.status())

    def test_project_local_and_explicit_boundaries(self):
        from workbench_scope import PROJECT_STANDARD, basis_text
        source = self.project / ".agents/context-workbench"
        shutil.copytree(self.agents, source)
        self.marker_file.unlink()
        marker = f"Context root: {self.project} · standard: {PROJECT_STANDARD} · verified v0.6.0"
        self.write(self.project / "AGENTS.md", marker + "\n" + basis_text(self.project, "standalone", source))
        self.record.write_text(header() + "- **Hold** · Project only\n")
        no_git = Path(self.tmp, "no-git")
        no_git.mkdir()
        (no_git / "python3").symlink_to(sys.executable)
        self.env["PATH"] = str(no_git)
        for args in ([], ["--within", self.project]):
            r = subprocess.run([sys.executable, "-IB", source / "bin/context-status", *args, self.project],
                               cwd=self.tmp, capture_output=True, text=True, env=self.env, timeout=30)
            self.assertEqual((r.returncode, r.stderr), (0, ""), r)
            self.assertIn("Project only", r.stdout)
        self.assertError(self.run_bin("context-status", "--within", self.home, self.project), "outside")
        self.assertError(self.run_bin("context-status", self.project), "configured Workbench checkout")

    def test_home_requires_an_explicit_target_and_never_enumerates_home(self):
        scope = Path(self.bin, "workbench_scope.py")
        scope.write_text(scope.read_text().replace("pwd.getpwuid(os.getuid()).pw_dir", repr(self.home)))
        self.assertEqual(self.run_bin("context-init", "--home", self.home)[0], 0)
        self.write(Path(self.home, "context/README.md"), index(("Tasks", [("state.md", "active", "Task")])))
        self.write(Path(self.home, "context/state.md"), header() + "- **Hold** · Home topic\n")
        child = Path(self.home, "other")
        child.mkdir()
        self.write(child / "irrelevant.md", "- **Hold** · Not part of home\n")
        self.assertError(self.run_bin("context-status", child), "only home")
        self.assertError(self.run_bin("context-status", Path(self.home, "notes")), "outside notes")
        out = self.status(self.home)
        self.assertIn("Home topic", out)
        self.assertNotIn("Not part", out)

    def test_list_examples_do_not_create_work_or_hide_real_holds(self):
        self.record.write_text(header() + """1. An example

    ```markdown
    - **Hold** · Numbered example
    ```

- ~~~markdown
  - **Hold** · Another example
  ~~~

- **Hold** · Real restriction
""")
        out = self.status()
        self.assertIn("Real restriction", out)
        self.assertNotIn("example", out)
        self.assertIn("Entries 1 · Gaps 0", out)

    def test_handoff_scope_and_obsolete_done_labels(self):
        self.record.write_text(header() + """## Done: edits
- **Current work** · Finished assignment
  - Owner: former owner
## Current
- **Current work** · Check draft. Publisher is editor.
  - Owner: Jo
  - **Hold** · Handoff pending (transfer 2, r4). Owner: Jo.
    Stop edits to this draft. Proposed owner: Kim.
- **Hold** · Separate embargo. Release unconfirmed.
""")
        out = self.status()
        self.assertNotIn("Finished assignment", out)
        for part in ("Publisher is editor", "transfer 2, r4", "Owner: Jo.", "Stop edits to this draft",
                     "Proposed owner: Kim.", "Release unconfirmed", "Entries 2 · Gaps 0"):
            self.assertIn(part, out)
        self.record.write_text(header() + "Keep that branch dormant.\n")
        self.assertIn("state.md:8 · check", self.status())

    def test_invalid_rows_and_late_unavailable_coverage(self):
        self.record.write_text(header() + """| Task | Worker | Step |
|---|---|---|
| **Current work** · Check | Owner: Jo | Owner: Lee |
| **Current work** · Print | Owner: Jo | **Hold** · One **Hold** · Two |
| **Current work** · Archive | Owner: Kim | **Next** · Pack |
| **Hold** · | Retain | Open |
""")
        out = self.status(expected=1)
        for part in ("duplicate task owner", "one field per cell", "step owner separately", "empty field"):
            self.assertIn(part, out)
        self.record.write_bytes(header().encode() + b"\xff")
        self.incomplete("UTF-8")
        self.assertEqual(self.lint(str(self.record))[0], 2)
        self.marker_file.write_text(self.marker_file.read_text().replace("verified v0.6.0", "verified v0.5.0"))
        self.assertClean(self.lint(self.record))
        self.assertAdvisory(self.lint("--audit", self.record), "UTF-8")
        self.incomplete("UTF-8")

    def test_replaced_active_file_never_discloses_another_body(self):
        command = runpy.run_path(str(Path(self.bin, "context-status")))
        source = command["active_files"](self.project)
        self.assertEqual(next(source)[0], self.index)  # all headers checked
        self.record.rename(self.record.with_suffix(".saved"))
        self.record.write_text(header("history") + "Private history\n")
        with self.assertRaisesRegex(ValueError, "file changed"):
            next(source)

    def test_linked_checkout_finds_the_owning_root_before_scanning(self):
        self.make_repo(self.project, {"README": "project\n"})
        self.marker_file.write_text(self.marker_file.read_text().replace(str(self.project), "."))
        self.git(self.project, "add", "WORKBENCH.md")
        self.git(self.project, "commit", "-qm", "Use repository marker")
        child = Path(self.path("linked"))
        self.git(self.project, "worktree", "add", "-qd", str(child))
        self.record.write_text(header() + "- **Hold** · Owner checkout\n")
        shutil.rmtree(child / "context")
        (child / "AGENTS.md").unlink()
        (child / "WORKBENCH.md").unlink()
        self.assertError(self.run_bin("context-status", "--within", child, child), "permitted")
        out = self.status("--within", child, "--within", self.project, child)
        self.assertIn("Owner checkout", out)
        self.assertIn(str(self.project), out)
