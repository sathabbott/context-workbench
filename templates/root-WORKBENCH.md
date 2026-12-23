Context root: {{ROOT}} · standard: {{STANDARD}}

## Workbench version

Read this whole file before any task data. If the output is truncated,
read the remaining lines in separate calls before going on. After
compaction, read it again and reread the current assignment. Stop and
report any gap you cannot fill or any denied read. The first line here
is authoritative. An inline marker in AGENTS.md alongside it is a conflict.

Do these steps in order, one call at a time. Wait for each result.
Never request task data before or in parallel with steps 1–5. Stop and report missing,
pending, denied, failed or unclear required checks. Only inspect
instructions, placement, discovery, index and assignment during startup.

**The `standard:` field on line 1 here selects the installation.**
Keep that choice throughout. Never take a mode or version from examples,
the tools' own project files or another checkout.

### Personal installation

Use only `~/.agents/context-workbench` in your home directory. Never
look for project tools. Only absence at this home path counts.

- Step 1 · Once check 1 below confirms the file, read
  `~/.agents/context-workbench/templates/WORKBENCH.md` in full in a
  separate call, unless you already have since startup or compaction.
  It holds the shared rules for skills, roles and context files.
- Step 2a · `~/.agents/context-workbench/bin/context-root "<absolute task folder>"`
- Step 2b · **Always make a second call** after finding a root, even
  if it appears to stand alone.
  `~/.agents/context-workbench/bin/context-root "<absolute parent of the root>"`
  For Git use the parent of the main checkout. Repeat for each enclosing
  root. Wait for a successful empty result before step 3.
- Step 5 · `~/.agents/context-workbench/install --version`

### Project installation

**Run `pwd -P` first, alone.** Set `project` to the physical folder
containing this file. From a subfolder, use the corresponding ancestor
of the printed path. Keep the original task folder for discovery.
Use only `$project/.agents/context-workbench`. Only absence there counts.
Before running any local software, match the project folder and checkout
to the private placement record and read the confirmed parent rules.
Keep the scope. Never substitute the prompt's working directory.

- Step 2 · `"$project/.agents/context-workbench/bin/context-root" "<absolute task folder>" --within "$project"`
- Step 5 · `"$project/.agents/context-workbench/install" --version`

### Required checks

1. Inspect the selected installation without running it.
   **If confirmed absent**, skip the tool checks in steps 1, 2 and 5.
   Read available parent rules, index and assignment in steps 3 and 4.
   Respect holds and known incompatibilities. Continue permitted ordinary
   work. Recommend and offer setup. A broken link or denial cannot prove absence.
   **If present**, confirm a regular `templates/WORKBENCH.md` there. Stop
   for unsupported, partial or uncertain tools. Offer an update that
   includes this template (v0.5 or later), even for a legacy field.
2. **Run every part of step 2 above** before reading the index. Use
   absolute paths for both the executable and the task folder. Use
   the innermost root. Stop if a declared root is missing.
3. Apply the applicable instructions outermost first. Read any missing
   AGENTS.md and each required WORKBENCH.md separately and in full.
4. Read the whole index (`context/README.md`). For the assignment,
   request only the first seven lines. Wait for the header before
   requesting the relevant section in a separate call. Check holds,
   ownership and transfers.
5. **Only now** run the selected version command alone. Use the absolute
   path to `install` at the top of the checkout.
   **Project upgrade target** gives the installed major and minor.
   Compare those numbers with the project field on line 1 of this file.
   A **Checkout** ending in `-<count>-g<hash>` is a trial. Ignore its
   older tag prefix. Even when the prefix differs from the target, a
   matching or newer target allows ordinary work with a legacy field.
   Use an exact **Checkout** for the full release checks below.
   Check once per root per session and again on change.

Only project installations use a private placement record. If those
tools are present but the saved project path is confirmed stale, pause Workbench.
Confirm and read current parent rules or confirm none apply. If unsure,
stop and ask. Only then may permitted independent work proceed without
Workbench commands or a version result. Keep holds, privacy and known
incompatibilities.

- Unknown major, invalid field or conflict → stop. Preserve the line
  for the owner.
- Older installed minor (including single-line v0.3 output) → stop
  project work. Explain and offer to update this checkout to the
  project’s minor, reinstall in the same mode and run its check.
  Keep the field even if old tools reject it. Resume once checks pass.
- Trial or dirty checkout with a reliable matching target → continue
  ordinary work. Never infer a patch.
- Same minor and exact checkout with `verified` → a full match needs
  no action. If either is a candidate, keep it private. Compare candidate
  numbers numerically before all finals. Earlier tools stop. Later tools
  allow ordinary work while awaiting owner approval and checklist review
  through *Verify a release*. Never advance automatically.
- For two finals only, compare patches numerically.
  Equal needs no action. Older installed patch → recommend updating.
  Ask once, even on read-only tasks, whether to update here, update
  in another thread or keep it. Continue work either way. Handle any
  approved update and checks within scope.
  Newer patch → automatically run `workbench-maintain` → *Verify a
  release*. Keep the field until the release is confirmed. Failure pauses
  only verification and work that needs it.
- Newer installed minor → continue ordinary work. Offer the owner the
  required `workbench-maintain` upgrade. Wait for approval before
  starting it or any work that needs it.
- Missing or recognized legacy field → with compatible or newer tools,
  continue independent work. Use *Upgrade a project* except at proven
  fresh setup for this target.

With permission to edit this WORKBENCH.md for the task, this rule authorizes
updating an existing `verified` field after successful patch checks.
The owner must approve the first `verified` entry during setup or
upgrade. For tracked files, use normal review on an authorized branch.
If permission is missing, give the owner the proposed line and defer.

**After any deferral**, even waiting for approval here, restart *Verify
a release*. Rerun `install --version`, the installer’s `--check` and plain
`context-lint` on the whole root. On failure keep the field. Just before
editing, reread the file and run `install --version` again. Never lower
the field or record a trial.
