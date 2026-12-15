---
name: workbench-maintain
description: Move, rename or split a project's Context Workbench files, move finished work out of a state file, roll over a long log, slim an AGENTS.md that has grown, retire a finished piece of work's rules, end a standing permission, or upgrade the project and record its adopted Workbench version. Use when someone asks to clean up, tidy, reorganise, split, slim or upgrade a project's context files. Checking without changing anything is workbench-check, setting up or migrating is workbench-setup, and updating the Workbench itself is git pull and install.
---

# Maintain a project's context

Use the selected Workbench installation for the scripts, `standard.md`,
`scripts.md`, `CHANGELOG.md` and `templates/`. The personal default is
`~/.agents/context-workbench`. For [project mode](../workbench-setup/SKILL.md#personal-mode-and-project-mode),
confirm placement and any required parent rules before invoking local code.
Use `"$project/.agents/context-workbench"`, add `--within "$project"` to
every context script and stay out of the home folder. Installation changes
are for the user, with `--project "$project"`. The read-only version check
takes `--version` alone.

Run `bin/context-lint` by its full path in that installation, with
`[--audit] <absolute path>...`. The always-loaded rules apply
throughout: reread a file before editing it, record decisions at once,
lint every path you touch (old paths of moved files included).

## Every time

- **Nothing in `AGENTS.md` is lost or reworded without the user's
  approval.** Rules, prohibitions, privacy and standing permissions in force
  stay there, and every prohibition in force keeps its own line. Their
  wording stays as it is, whoever wrote it. A suggestion to reword one,
  yours or a reviewer's, is a question for the user, never an edit.
- **Moved text moves verbatim**, except relative link targets, which you
  adjust so they still resolve. It stays in the same root (its `context/`
  or `logs/`), never in a repository's tracked files from a workspace.
- **Retiring rules, or moving more than one file, starts with a short plan
  the user agrees to.**
- **Use the project's upkeep log.** Follow any assigned log writer and use
  the existing upkeep log. Start one from `templates/log.md` when you need
  to record upkeep and the project has none. If an assigned writer owns the
  log, give them the entry or ask the user for an assignment when needed.
- When you're done, tell the user (and any session working alongside you)
  what moved and where.

## Comprehensive cleanup

When cleaning up a project's context as a whole, use `workbench-check`.
Include [Review what the files say](../workbench-check/SKILL.md#review-what-the-files-say).
Finish that review before the first edit. Even if only a few edits
are approved, check all active files in scope against the sources they
cite, including code and settings. Keep the check's access limits.
Report gaps. Reuse checks already done for this cleanup. A focused
tidy or move doesn't require this wider review.

Findings grant no permission to act. Follow [Every time](#every-time)
and [End a standing permission](#end-a-standing-permission) where applicable.
Changing or retiring a rule needs the user's approval. Correcting a stale
copy to match the task's current section keeps the same owner. A change
of owner requires a [task transfer](../../standard.md#transfer-a-task).

Preserve the record of superseded decisions and their reasons.
For finished sections you move out of state, follow
[Tidy a state file](#tidy-a-state-file). Append any log corrections.
After authorized edits, check that the index and state still show the
current decision, owner, next step, holds and any pending transfer.
Check that the reason is easy to find.

## Move, rename, split

1. Move or split with targeted edits. A split file becomes several files by
   topic in the same area, each with its own header and index coverage.
2. Give each old path a row under *Old names* (old path → new paths). Search
   the root for the old path and update what mentions it: context files'
   text and `superseded-by`, the root's `AGENTS.md`, new log entries (never
   rewrite old ones), untracked notes in the repositories, tool memory.
   `context-lint --audit <root>` lists links that no longer resolve.
3. A file that is no longer current: `status: history`, `superseded-by` its
   successor, and an `old/` home if it moves.

## Tidy a state file

When finished sections (relabelled `## Done: …` by the `workbench-plan`
skill) crowd a state file, or the user asks to tidy it after a task is
done:

1. Find links to the section and identify decisions and holds still
   in force. Ask if a hold is unclear. Label the finished section before
   copying if needed (for example `## Done: fit the signal peak (2026-11-12)`).
2. **Copy first.** Look for the section in the destination under
   `context/<area>/old/` (`status: history`). If absent, copy it verbatim,
   adjusting only relative link targets. Write the copy **on its own**.
   Never batch it with verification or dependent edits in one response,
   patch or set of parallel calls.
3. **Verify before replacing.** Wait for every write to the copy to
   succeed, including any link fixes. Then read the saved copy back in
   a separate call. Compare it with the original and check its links.
   Reuse a matching copy. Stop on any mismatch. Ensure index coverage
   (a folder row counts) before linting the finished move.
4. **Reread the source.** Stop if it changed. Only then replace the
   section with the result, current decisions and links to the history
   and rationale. Keep any holds still in force word for word in state.
   Preserve incoming links. For past logs and other links you can't
   edit, keep the old anchors on the pointer.
5. **Wait for the state and index edits to succeed.** Read back the
   result and audit the root for broken links. Distinguish any links
   the move broke from those already broken.
6. **Log last.** Record the completed move in the upkeep log. Never
   send this entry in the same response or patch as the state or
   index edits. Lint every changed path.

If a step fails, stop dependent work and report what changed. A failed
or unverified copy leaves the original intact.

## Roll over a long log

When a log nears the size budget, move its oldest entries, verbatim, to
`context/old/<topic>-log-<YYYY-MM>.md` (YYYY-MM: the month of the newest
entry moved), with a header (`status: history`) and index coverage. The
log keeps its newer entries; append an entry saying where the older ones
went.

## Slim an AGENTS.md

For an `AGENTS.md` that has grown past what every session should load.

1. **Back up first, and take a baseline.** In a repository with everything
   committed, Git is the backup. Otherwise copy `AGENTS.md` and every file
   you will edit to a folder outside the root (ask the user where), under
   names no tool loads (`AGENTS.md.bak`); don't lint the copies. Run
   `context-lint --audit <root>` and note the links already broken.
2. **Classify each paragraph** as rule, prohibition, privacy, standing
   permission, pointer, procedure, background, state or history, and each
   rule or prohibition inside a procedure. Find the headings other files
   link to (search the root for `AGENTS.md#`).
3. **Plan, and get the user's agreement.** For each section: keep, shorten,
   move (to which file) or retire; for each rule, prohibition or permission
   affected, what happens to it. Show word for word any line whose wording
   would change (a shortened section, the one-line rule left behind a moved
   procedure). Retiring anything needs the user's explicit decision.
4. **Do it in small steps**, linting each:
   - Procedures and background move verbatim into the topic file they
     belong to, under an appended heading "Moved from AGENTS.md
     (YYYY-MM-DD)". `AGENTS.md` keeps a pointer, and the agreed one-line
     rule where one applies; every prohibition inside the procedure keeps
     its own line.
   - State that is still true moves to the state file; the rest is
     history and goes verbatim to a log.
   - Retired text: a finished piece of work's rules go through *Retire a
     finished piece of work*, an ended permission through *End a standing
     permission*, and anything else the user retires verbatim into a log,
     with the reason and the user's decision.
   - The first line, *Third-party checkouts* (its table and its sentence)
     and *Frozen instruction copies* stay exactly as they are.
   - Keep the headings other files link to, or repoint those links.
5. **Check.** Compare with the backup: no rule, prohibition, privacy clause
   or permission lost or reworded. `context-lint --audit <root>` shows no
   broken link beyond the baseline; open each pointer written in backticks,
   which the link check doesn't read. For a large slimming, ask for an
   independent review (a fresh session given the plan, the backup and the
   result).
6. **Record** in the upkeep log what moved where and the size of
   `AGENTS.md` before and after.

## Retire a finished piece of work

Only when the user decides to (standard, *Standing permissions and finished
work*). Back up first, as for slimming.

1. With the user, list the rules that applied only to that work. Privacy
   rules and prohibitions that still apply stay. Permissions that applied
   only to it have ended: take each through *End a standing permission*.
2. Move the retired rules verbatim into the work's record, under a heading
   "Retired rules (YYYY-MM-DD)". The record is its state or topic file; if
   it has none, create one in its area with a header and an index row.
3. In `AGENTS.md`, under `## Finished work`, add the short prohibition:
   "`<The work>` is finished: do nothing for it without a new request from
   the user, and read its record before acting on one. Its retired rules
   are in `<record>`."
4. Check against the backup that nothing else changed, and record the
   user's decision in the upkeep log. The work's state file says where it
   ended. The record grants nothing: old permissions don't come back.

## End a standing permission

When its date or event has come, or the user withdraws it (a permission
marked indefinite ends only that way). It stops at once, before any edit.
Move its text verbatim from the project or global instructions into the
appropriate upkeep log, with the date it ended and why. Use a private
record for global grants and any private text. If it ended by its own
terms, tell the user. If it isn't clear that it has ended, ask first. A
single permission can be retired without a separate plan.

- **If it shares an indefinite marker**, remove only the ended grant's
  record and name from the list above the marker. Keep the surviving
  grants' wording, scope and confirmation date. For example, if report
  uploads end, change `Covered grants: summary exports and report uploads.`
  to `Covered grants: summary exports.` and keep the same marker. Log
  the ending for report uploads. When the last grant ends, move the
  marker with it.
- **If a setting also backed the grant**, flag that setting for whoever
  is authorized to change it. Check whether it still lists the permission
  using [Check settings and memory](../workbench-check/settings-and-memory.md).
  The end of the user's grant takes effect when it ends, even if the
  setting still allows the action.

## Upgrade a project

Use this when the user asks to upgrade or at the end of a migration. In a
shared root, have the project owner tell collaborators to update their
Workbench and keep the adopted version if an older tool asks to remove it.

1. **Check the selected installation and the first line of `AGENTS.md`.**
   - In project mode run `"$project/.agents/context-workbench/install" --version`.
     In personal mode run `~/.agents/context-workbench/install --version`.
     Pass no other options.
   - Compare the adopted version with **Project upgrade target**. Matching
     major and minor numbers mean the project is current, even when the
     patch numbers differ. Report that result and stop. Leave the first
     line and upkeep log alone.
   - Stop on a newer major or minor, malformed or ambiguous field, unknown legacy
     number, missing target or a tag/changelog conflict. Keep the first line.
   - Only `vMAJOR.MINOR.PATCH` by itself after `Checkout:` identifies an
     exact local release tag. Verify publication with the owner against
     the trusted remote and announcement. For an unverified checkout,
     show both lines and confirm the intended local target with the user
     before adopting it.
2. Apply later minor checklists oldest first. A legacy ` · change 3`
   field starts at the v0.4.0 upgrade steps and skips the older baseline.
   Legacy numbers 0 through 2, older versions below the baseline, and
   roots with unrecorded adoption start with the baseline. Read applicable
   steps, reuse any evidence that a step already passed, and do the rest
   with the owner where needed. For the baseline also follow *Finding and
   recording standing permissions* below. Use
   [Check settings and memory](../workbench-check/settings-and-memory.md)
   for setting-backed grants,
   and bring any needed global edits to the user.
3. Run plain `context-lint` on the whole root using the project's existing
   scope. When it passes, record the steps completed toward the target
   and what did not apply in the existing upkeep log. Lint the log. On
   retry, reuse the log for steps already recorded and verified. Keep the
   earlier line if any step or check is unfinished. Do not record the same steps twice.
4. Reread the first line and recheck the target. If either changed, stop and
   reassess before editing. Replace the earlier adoption suffix, or add a
   suffix if absent, with ` · version vMAJOR.MINOR.PATCH` using the target.
   Change only the first line. Lint the root again. On failure, restore the
   starting first line only if it still equals the line this upgrade wrote.
   If another edit changed it, leave the line in place and report what you
   observed. The log records completed steps. Only the first line records adoption.

**Finding and recording standing permissions** (the baseline):

- Search, ignoring case, `AGENTS.md`, `CLAUDE.md`, `logs/`, tool memory and
  all of `context/`, history files included, for wording such as "authori",
  "permission", "grant", "allow", "without asking", "until". Old permissions
  hide in history files and old log entries that still read as live ("until
  I revoke"). A one-off approval isn't a standing permission.
- Whether one you find is still in force is the user's to say; a history
  file never shows it. One in force moves into the instructions for its
  scope: the project's own into the root's `AGENTS.md`, a user-wide one
  into the user's global instructions, with their go-ahead. An ended one in
  `AGENTS.md` goes through *End a standing permission*; for one found
  elsewhere, note it in an existing log with the date it ended. Keep a
  private grant or source out of tracked files, logs included. Take either
  kind out of `CLAUDE.md` and tool memory, which load in every session;
  leave history files and old log entries as they are.
- When you show the user what you found, say up front that permissions stay
  in the instructions for their scope (`AGENTS.md` for the project's own):
  what other files say never authorizes anything by itself.
  One meant for an area says so in its scope there; the area's file can
  point to it.
- If the date a permission was given wasn't recorded and the user doesn't
  know it, write that it wasn't recorded and the date the user confirmed
  it; never invent one (the same for the date an ended one ended). One that
  runs indefinitely still has a real date on its `Permission duration` line:
  the day the user confirmed that.
- If a permission has become part of how the work is always done, ask the
  user whether it should now be a rule. If they agree, show the rule word
  for word, keeping the permission's scope and conditions (tell the user: a
  rule has no ending of its own, and the audit doesn't list it), add it to
  `AGENTS.md`'s rules, and move the permission's text from `AGENTS.md` to a
  log as *End a standing permission* says.
