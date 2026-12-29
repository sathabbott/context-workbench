# Upgrade from v0.5 to v0.6

Keep the installation you use. Uninstalling can lose your project’s
skill preferences and leaves its instructions in place.

**Start in a project that uses this copy.** Give your agent this guide
and ask it to do the update.

> Update Workbench to the latest release. Follow the v0.5 to v0.6 guide.
> Keep my settings and project rules. Tell me what needs my approval.

From v0.6 on, the first sentence is enough. A project owner still
decides when to adopt a new minor version.

## Before the switch

1. **Find the right copy.** Follow [Update](versioning.md#update).
   Check the installation owner, mode, scope, other users, holds and
   local work. Agree on a pause and one writer. Include every project
   that uses the checkout. Do not search home for them.
2. **Read the incoming procedure.** [Verify the release](tester-migration.md#verify-the-release-on-main).
   Read this guide, `skills/workbench-maintain/SKILL.md`, `CHANGELOG.md`
   and the linked checks from that commit, using
   `git show "$commit:upgrade-v0.6.md"` and the same form for each file.
   Do this before changing the checkout. For a later release, include
   subsequent checklists in order.
3. **Prepare the jobs that check projects.** Follow
   [Automated audits](scripts.md#automated-audits) in that commit.
   Check shared and project jobs. Exit 0 can now carry a reminder.
   Resolve missing access or affected callers before switching.
4. **Protect enabled home.** Only for a personal install with home set
   up, agree on the [automatic backup and edit](scripts.md#updating-home).
   A changed generated section needs manual review. Get permission for
   that file separately if the update request doesn’t cover it.

If version checks block project work, leave it paused. An authorized
installation update can still read the verified release’s procedure
from Git. A denial, an untrusted copy or uncertain placement still stops
the update. [Already switched?](#if-you-have-already-switched)

## Update the software once

1. [Switch to the verified commit](versioning.md#choose-a-release).
   Confirm the exact checkout and target. Keep the same installation
   mode, paths, scope, skill choices, private lists and size limit.
2. [Preview every affected root](scripts.md#preview-an-upgrade) before
   refreshing. Include enabled home. Inspect the actual text and sizes.
   Resolve blockers. A preview neither edits files nor grants permission.
3. [Reinstall and check](versioning.md#reinstall-and-check). For personal
   use run `./install` once. Save any backup path privately. For project
   installs repeat the approved refresh per project. Stop on failure.
   Recheck the checkout, settings and both audit jobs where applicable.

## Adopt v0.6 in each project

- **Personal installation** · Before sharing shorter instructions, have
  collaborators update their tools. Back up the project’s `WORKBENCH.md`.
  With approval, replace just the generated *Workbench version* section
  with the one in `templates/root-WORKBENCH.md`. Keep line one, appended
  rules, stricter limits and the owner’s choice about future patch edits.
  Check any references to old step numbers in appended rules. Review
  custom text with the owner. Use normal review for tracked files.
  The installer handles only the recognized home section.
- **Project installation** · Keep the scoped instructions. No shortening
  is required. Review any proposed changes before `--update-rules`.
- **Either mode** · Follow [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project).
  Check the whole root. In a **fresh chat** in each required client,
  confirm the correct startup rules were read before project data. Check
  that the agent can pick up the work and report audit reminders. Only
  then [verify and record](skills/workbench-maintain/SKILL.md#verify-a-release)
  the release for that root. Keep the earlier field on declined or
  unfinished roots.

Give the next chat the installation path, exact tag and commit, root,
checks completed, holds and next action. A running chat can still have
old instructions even after every file on disk has changed.

## If you have already switched

Pause other users. Recheck the owner’s approval and what changed on
disk. Read the verified incoming procedure. Review any audit runs since
the switch for missed reminders. A commit past the tag cannot verify it.

- **Before refresh, even without a backup** · Preview again. The installer
  recognizes the original v0.5 home text and backs it up before replacing
  it. Stop for unknown or edited instructions.
- **During or after refresh** · Compare the files with the saved plan
  and any backup. Check for later edits. [Resume from the recorded result](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).
  Never copy over later work, lower a field or assume that switching
  back would undo the edits.
