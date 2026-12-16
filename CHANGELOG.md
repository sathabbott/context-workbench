# Changelog

[Do I need to upgrade this project?](versioning.md#2-check-your-project) · [Moving from testers](tester-migration.md) · [Writing a release entry](CONTRIBUTING.md#writing-a-release-entry)

Read releases newest first. Apply the checklists you need **oldest first**.
A minor release requires a project upgrade. A patch can advance the
[verified release](versioning.md) without an upgrade. The oldest entry
includes the *baseline* for projects with no record of completed steps.

## Unreleased · v0.5.0

**Wait for the release before upgrading real projects.** The project
upgrade target stays at v0.4.0 while this checklist is a draft.

The first line of `AGENTS.md` will show the latest Workbench release
the project passed checks with, including the patch. Collaborators can
use different patches in the same minor.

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

### Upgrade to v0.5

1. **Check sizes before any project edits.**
   - Select the agreed release. Have `workbench-maintain`
     [check every step](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade),
     including the first installer refresh, using the project’s
     [size limit](scripts.md#whats-the-size-budget). If everything
     fits, continue. Otherwise review one plan to move background
     or procedures. Active rules, prohibitions, privacy restrictions
     and permissions stay in place. If you decline or no safe plan
     fits, pause the upgrade. Keep the originals and [check where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).
     After approved moves, check the copies, links, diff and sizes
     again before continuing.
2. **Update the tools.**
   - Have collaborators [update](README.md#update) before sharing the
     new marker. Older tools can reject it or suggest removing it. Keep
     the line. Refresh and check the installation in its original mode and scope.
     Review any [tracked rules changes](scripts.md#project-wiring).
     For a project installation, use `--update-rules` only for an
     agreed update. In Git, review `AGENTS.md` and any new
     `workbench-roles` entries in `.gitignore` with the project owner.
   - Open a fresh chat in each tool you use. Give it a
     [read-only review](chat-planning.md#example-with-a-fit-plot-and-independent-review).
     Check that it reads `skills/workbench-roles/SKILL.md` and `review.md`
     from the selected checkout. Make sure the project kept its work,
     including any decisions and holds. If a role file is missing,
     [check the installation](getting-started.md#session-and-project-questions).
3. **Add the project instructions.**
   - In the selected checkout use `templates/root-AGENTS.md` for a
     workspace or `templates/repo-AGENTS.md` for a repository. With the
     owner, copy just the *Workbench version* section into the root’s
     `AGENTS.md`, outside any managed block. If you tried a draft,
     review and replace that section in place with the owner.
     Agree on recording the first release. Ask whether to allow future
     patch edits within the task’s scope. If the owner declines, use
     [the wording for proposed edits](skills/workbench-setup/SKILL.md#set-up-a-new-context-root).
     Keep stricter local rules. Recheck the sizes if the wording changes.
4. **Verify and record once.**
   - Follow [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project).
     Recheck earlier steps, including any trial runs. Skip intermediate
     marker edits in older checklists. Log the completed upgrade and
     verify the installation and whole root. Only then replace the final
     field with ` · verified vX.Y.Z` using the full release checked.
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
    [moving from testers](tester-migration.md). You can
    [preview the searchable site locally](CONTRIBUTING.md#preview-the-guides)
    from the same Markdown files.

## v0.4.0 (2026-12-10)

Moving from `testers`? The feedback tool is retired. [Keep your reports
and switch to main](tester-migration.md) before upgrading your projects.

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
