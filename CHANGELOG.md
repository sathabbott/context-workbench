# Changelog

[Do I need to upgrade this project?](versioning.md#2-check-your-project) · [Writing a release entry](CONTRIBUTING.md#writing-a-release-entry)

Read releases newest first. Apply the checklists you need **oldest first**.
From v0.6, follow entries marked **Project upgrade: required**. Other
releases can advance [verification](versioning.md) without a project
upgrade. Keep previous steps, including the baseline, for older records.

## Unreleased

Software minor: v0.6

### Separate software updates from project upgrades

`install --version` adds a third line, **Software minor**. Update any
jobs that read two lines or treat the last line as the upgrade target.
Use **Project upgrade target** for required checklists only. Both modes
now declare `Requires Workbench: v0.6` in their rules. A teammate with
a later compatible release can verify the project without raising that
minimum. Keep the newer marker and instructions. Previews show when
collaborators will need newer tools and flag custom startup text for review.

### Shorter startup and in-place upgrades

The personal installation now supplies the shared startup steps.
`context-root --chain` finds enclosing roots in one call. The installer
can compare versions, preview updates and back up and refresh recognized
instructions at an enabled home. Maintenance can move old index entries
out of routine reads. Discovery and lint now find a linked checkout’s
project from an unrooted submodule when the permitted Git data confirms
the relationship, even with overlapping permitted folders.

Once you’ve set up context in a plain folder, Workbench can find the
project and read its current work even if a sandbox shows an empty,
read-only `.git`. Run installation checks in the terminal where you
set up the project.

**[Preview privately](scripts.md#preview-an-upgrade)** with `--diff`.
Check each proposed instruction file. Edited managed blocks stop the
refresh even with `--update-rules`. Direct updates start at v0.5.
[Check older or inline files](upgrade-v0.6.md#v050-recovery) first.

[Check a release](versioning.md#verify-the-release-on-main) from the
trusted starting copy or the [v0.5 guide](upgrade-v0.6.md). The tester
program has ended. Keep local reports. If an old clone can’t fetch,
[check its branch settings](versioning.md#check-old-fetch-settings).

<a id="ending-an-assignment"></a>

### Starting and ending an assignment

After checking authority, ownership and holds, an assigned worker can
start immediately. For a tiny independent task, one report can cover
pickup and completion. Transfers still require a confirmed switch.

Both installations remind agents to record who received the result
and check the current assignment before follow-ups. Promised rechecks
stay open until completed or released. Check late results against the
current owner and revision before using them. Saved plans put progress
in the task record so the index stays useful as work moves on.

### Find current work and surviving holds

[Record live work](standard.md#current-work) in the files that own it.
Finishing a task leaves each hold in force until separately released.
[`context-status`](scripts.md#current-work) shows private records and
flags gaps. Lint enforces structure after v0.6 verification.

### Audit reminders can come with exit 0

`context-lint --audit` and `context-audit` return 0 with reminders,
1 for violations and 2 for incomplete checks. A missing root gives 2
even when you name the folder. Plain lint, `--audit-permissions` and
`--memory` keep their exit codes. Audit flags a partly tracked
instruction pair and recognizes older startup text left under a newer
verification. A full content review checks decisions, examples and
assignments against their sources.

### Upgrade steps

Follow the [v0.5 to v0.6 guide](upgrade-v0.6.md) in the incoming release.

1. **Before switching** · [Update automated audits](scripts.md#automated-audits)
   for shared jobs and each project in either installation mode. Stop
   other users of this installation. Agree on any enabled home edit.
   Check and back up each project installation on the matching version.
   If one declines the required refresh, pause the shared switch.
   [Plan all active work](upgrade-v0.6.md#plan-the-conversion) for each
   adopting root, including continuing holds in completed items.
2. **Before refresh** · [Preview all affected roots](scripts.md#preview-an-upgrade).
   For project installs [review the private diff](upgrade-v0.6.md#review-the-project-rules)
   and protect custom text before replacing the managed block.
   Reinstall in place. Check the software and caller results.
3. **Each adopting project** · Update collaborators first. Replace the
   old personal startup section with the short one, keeping local rules.
   The installer handles recognized home text. Review the shorter
   project instructions and scoped checks. [Convert and check the records](upgrade-v0.6.md#finish-the-conversion).
   Confirm the minimum, fresh
   startup, audit reminders and pickup before recording verification.

## v0.5.0 (2026-12-17)

### Optional home context

A personal installation can now serve a private [workspace context
root at home](getting-started.md#optional-home-context). No automatic
activation or migration.

**Check paths even if you skip home setup.** Scoped commands now exclude
`~/notes/` because they cannot check home for activation. If a project
uses that path, agree on a new location outside it before upgrading.
For roots lists, use a private file with no other hard links and the real
path with no symlink components. [Check your list](scripts.md#the-list-of-known-roots).

Before opting in, update every tool that can check home, review lists
and reconfirm affected project placements. Older tools can walk home.
Check each child context root separately. Keep the previous tag and
preserve records before any downgrade. See [home checks](scripts.md#home-checks).

### Separate Workbench instructions

Keep your project rules in `AGENTS.md`. A short pointer tells each
agent to read the neighboring `WORKBENCH.md` before starting. That
file holds the marker and [verified release](versioning.md). Each
personal client points to the shared instructions in the checkout too.
The home pointer asks clients to select the project's installation from
its instructions first. Project installations skip the home pointer.
Required instructions must be readable at startup and after compaction.

Maintainers can [test a minor release privately](CONTRIBUTING.md#releases)
with numbered release candidates. Keep candidate tags and project records
private. Published versions stay fixed.

### Chat roles

- **Give one chat a step**
  - A chat with an assigned role reads `workbench-roles` and its duties.
    [Start a named step](standard.md#state-logs-and-tasks) to accept
    just that step. Existing owners, holds and decisions stay in place.
    You can leave old plans as they are.
- **Prepare work for later**
  - Asking what can run leaves files unchanged. Asking an agent to
    prepare work to run unattended **saves the plan** where safe.
    You still decide when to start.
- **Shared rules**
  - Agents look for existing code to reuse and check commit credits
    against project rules, including squashes. In a Workbench procedure
    they can correct a miswritten command for the same target and scope.
    Denied access and declined prompts still stop dependent work.

### Audit results

A known-roots audit reports root checks and installation checks
separately. Failed required checks stay visible in the coverage
summary. A repeated entry uses the outcome of the earlier root
check. [Audit exit codes](scripts.md#how-to-read-the-result) stay the same.

### Upgrade safeguards

The upgrade checks access before switching and verifies the exact plan
and backups before the first refresh. A project refresh that changes
instructions validates the existing version field before writing.
Projects that use a single client
can record the other outside scope after checking all routes. They verify
it before adoption. Workbench release testing still covers both clients.

### Upgrade to v0.5

1. **Check access before switching.**
   - Start [Move to WORKBENCH.md](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
     before [Update](README.md#update). Identify the clients and routes in
     scope, including collaborators, restricted workers and pickup.
2. **Prepare and apply the split.**
   - Follow the move procedure in the original mode and scope. Before
     refreshing, check path restrictions, readiness, the exact plan and
     sizes for each affected root, and verified backups. Pause conflicting
     sessions. Use normal review for tracked edits and keep placement private.
     Keep the marker with its existing value and preserve the owner's rules,
     choices, holds and grants. Review any new skill entries in `.gitignore`.
3. **Verify and record once.**
   - Follow [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project).
     Recheck earlier steps, including any trial runs. Skip intermediate
     marker edits in older checklists. Confirm startup and ordinary work in
     each required client. Log the completed upgrade and verify the
     installation and whole root. Only then replace the final
     field with ` · verified` followed by the full checkout version,
     including any candidate suffix.
     Leave the previous line in place if any step is incomplete.
     If recording waits, [repeat verification](skills/workbench-maintain/SKILL.md#verify-a-release)
     before editing.

## v0.4.2 (2026-12-14)

**No new project upgrade steps.** If your project has adopted v0.4.0,
keep that version in `AGENTS.md`.

- **Content review**
  - A file can pass lint and still name the wrong owner. Ask
    [`workbench-check`](README.md#check) to compare current guidance with
    its sources and report content findings separately from structural
    checks. Comprehensive cleanup includes this review before editing.
    Routine checks stay the same.
- **State files**
  - When moving a finished section into history, `workbench-maintain`
    now asks the agent to read back the saved copy, check its links and
    confirm the original is unchanged before replacing it with a summary.
    Changing or retiring a rule still requires your approval.
- **Lint and guides**
  - Lint points to the child project’s own standard when it can identify
    it. The guides clarify installation commands and audit scope.

## v0.4.1 (2026-12-14)

**No new project upgrade steps.** If your project has adopted v0.4.0,
keep that version in `AGENTS.md`.

- **Custom Codex limits**
  - Lint and audit now use 32 KiB in both installations. They no longer
    read the limit from `config.toml`. If you changed `project_doc_max_bytes`,
    [pass your limit in bytes](scripts.md#whats-the-size-budget) to both
    commands with `--budget-bytes N`.
- **Python and commands**
  - Personal and project installations now work on Python 3.9.25 or later.
    Command help is clearer, and lint points to the selected installation’s
    standard when a header is missing or a file exceeds the size limit.
- **Reader guides**
  - The revised guides cover setup, the tutorial and
    [moving from testers](https://github.com/sathabbott/context-workbench/blob/v0.4.1/tester-migration.md). You can
    [preview the searchable site locally](CONTRIBUTING.md#preview-the-guides)
    from the same Markdown files.

## v0.4.0 (2026-12-10)

Moving from `testers`? The feedback tool is retired. [Keep your reports
and switch to main](https://github.com/sathabbott/context-workbench/blob/v0.4.0/tester-migration.md) before upgrading your projects.

### Upgrade an existing project

1. **Update the Workbench.**
   Follow [Update](README.md#update) and open a fresh session. Check the
   [checkout and upgrade target](versioning.md#1-check-your-workbench).
   If the checkout does not report an exact release tag, confirm that this
   is the checkout you intend to use. Resolve any conflict between the tag
   and changelog before continuing.
2. **Check project placement and tell collaborators.**
   Check the root name and standard path in the first line of `AGENTS.md`.
   Keep the adopted version or legacy number until step 5. On shared projects, tell
   collaborators to update first and keep the new version if v0.3.0 tools suggest
   removing it.
3. **Check the baseline if it applies.**
   A project at `change 3` has already completed the baseline below.
   If your project recorded `change 0` through `change 2`, or has no
   adoption recorded, verify the baseline below and complete what remains.
4. **Verify each installation.**
   Skip projects you already installed and checked in step 1.
   For each remaining project sharing that checkout, run the installer
   and check in its original mode and scope. Follow the project's usual review for
   updates to tracked rules.
5. **Record adoption.**
   Use [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project)
   to check the whole root, log the completed steps, and record
   ` · version v0.4.0` as the final field on the first line of its
   `AGENTS.md`. This replaces the previous adoption suffix, including
   ` · change N`, once all applicable steps pass.

The refreshed rules cover nested private workspaces. Work follows the
nearest root for the task’s files and still follows enclosing restrictions.
Lint reports a damaged child boundary and leaves the child’s files to its own
lint. The updated rules also say how to stop a refused operation, keep its
dependent steps on hold and continue independent work.

You can [save a private roots-list location](getting-started.md#choose-a-private-list-of-known-roots)
for a personal or project installation. Existing personal lists keep
their default location. Project installations use a list only after you
choose one.

On a verifiable Linux NFSv4 mount, a new roots-list or personal-skill
selection can follow the same directory across nodes. To use a selection
saved with older tools across nodes, save it again with this installer.

`./install --version` uses annotated release tags whose names match the
changelog format. An unrelated tag leaves the earlier release visible in
the Git description.

### Baseline for older or unrecorded projects

Follow these steps along with the v0.4.0 checklist above. They replace the
baseline shipped with v0.3.x. Project root naming and the final adoption
check are in the checklist above.

1. **Find the standing permissions agents rely on now**, in `AGENTS.md`,
   context files, logs and tool memory.
   [Standing permissions](standard.md#standing-permissions-and-finished-work)
   - For each, check that the user gave it, and keep its full wording and
     conditions. Ask the user only for what is missing or unclear (the date
     given, the date or event that ends it). Never invent a date or
     wording. If you can't establish that the user gave it, ask them to
     confirm it again, or retire it.
   - For a missing ending, or "until withdrawn" (not an ending), ask for a
     date or an event, or whether it runs indefinitely. If the user
     confirms that, add the line, as plain text,
     `Permission duration: indefinite; user-confirmed: YYYY-MM-DD`. For
     grants that share one such line, name each grant immediately before
     it. If the original date is unknown, record that and keep the actual
     confirmation date.
   - Record each permission in force in the instructions for its scope,
     with its source, scope and ending: a project's in the project's
     `AGENTS.md`, a user-wide one in the user's global instructions. One
     that lives only in a context file moves there. Note an ended one in an
     existing log, with the date it ended. Leave historical records as they
     are.
   - For a grant a tool setting enforces, put a dated pointer to the
     setting in the same place. Keep private sources and sensitive
     settings out of tracked files.
   - For a permission written to work around a tool's limit, explain the
     limit to the user (and a supported setting, if the tool has one), and
     retire the permission when they agree.
2. **Check that every prohibition in force has its own line in
   `AGENTS.md`.** Restore any that moved out with a procedure. Retiring
   finished work is optional.
3. **Review the defaults for relayed decisions and time zones.** If the
   user chooses direct-only decisions or a particular time zone, put their
   choice in their global instructions.
   [Two examples](make-it-yours.md#choose-your-defaults)
4. **Keep earlier dated entries as written.** Use labelled dates for new
   ones. When a project uses several writers, use its existing task
   sections for transfers and its own upkeep log for repairs.
5. **Check `AGENTS.md` for lines that repeat the shared rules** on
   planning, readiness checks or pauses. With the user, remove a copy the
   shared rules now cover, or keep it as the project's own stricter rule.
   Changing a rule's wording needs the user's approval.
6. **Keep any pending transfer, its owner and its holds as recorded.**
   Adoption can finish while a transfer is pending.
   [Transfer a task](standard.md#transfer-a-task)
