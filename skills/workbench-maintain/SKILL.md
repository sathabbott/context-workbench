---
name: workbench-maintain
description: Move, rename or split a project's Context Workbench files, move finished work out of a state file, roll over a long log, slim an AGENTS.md that has grown, retire a finished piece of work's rules, end a standing permission, or upgrade the project or verify a Workbench release. Use when someone asks to clean up, tidy, reorganise, split, slim or upgrade a project's context files. Checking without changing anything is workbench-check, setting up or migrating is workbench-setup, and updating the selected installation needs its owner’s approval.
---

# Maintain a project's context

Use the selected Workbench installation for the scripts, `standard.md`,
`scripts.md`, `CHANGELOG.md` and `templates/`. The personal default is
`~/.agents/context-workbench`. For [project mode](../workbench-setup/SKILL.md#personal-mode-and-project-mode),
confirm placement and any required parent rules before invoking local code.
Use `"$project/.agents/context-workbench"`, add `--within "$project"` to
every context script and stay out of the home folder. Use `--project "$project"` and
the original `--within` options on installer commands. The read-only
version check takes `--version` alone. Run each check separately using
absolute paths, without pipelines, chained commands or appended output,
so you can see each result and exit status. Stop on a denial.

Run `bin/context-lint` by its full path in that installation, with
`[--audit] <absolute path>...`. The always-loaded rules apply
throughout: reread a file before editing it, record decisions at once,
lint every path you touch (old paths of moved files included).

## Every time

- The [verification step](#verify-a-release) can advance just the version
  field under the approved project instructions. For all other edits,
  **nothing in `AGENTS.md` is lost or reworded without the user's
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
**During an upgrade** use [Make room during an upgrade](#make-room-during-an-upgrade)
below instead of starting with a backup. Get one decision before any writes.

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

### Make room during an upgrade

Use this only if the [actual upgrade would exceed the budget](#check-sizes-before-an-upgrade).

1. **Plan without writing.** Read the complete originals. Take the
   link baseline and classify the text as in steps 1–2 above. Check
   incoming links, anchors, destinations, index coverage and sizes.
   Move only background or procedural detail into the same root’s
   `context/`. Preserve the first line, wiring, placement, exception
   lists and all active rules, prohibitions, privacy restrictions and
   standing permissions verbatim in the instructions, including any
   embedded in a procedure. Keep each prohibition on its own line.
   Keep headings that others link to. Never move global instructions
   into a project or put private material in shared files.
2. **Check the proposal against the originals.** Render the moves
   in memory. Compare the full diff, including repeated lines, links,
   blank lines and final newlines. Verify any counts you quote. Prove
   every step fits [as below](#check-sizes-before-an-upgrade).
   - Show the owner the proposed diff for each file, with exact source
     ranges, destinations, pointers, adjusted links, headers and index
     rows. Give the limit, limiting path, current and projected bytes
     at each step with and without the moves, and the backup location
     or Git revision. Plan only one version edit, after verification.
   - Ask **once for the whole reorganization**. A change to the plan
     needs a new decision. Keep upgrade and version approvals separate.
     If no safe plan fits or the owner declines or hasn’t answered,
     pause the upgrade. Make no writes, including installer refreshes,
     backups or logs. [Report where to resume](#if-the-upgrade-pauses).
3. **After approval**, recheck ownership, scope, files, release and
   sizes. Secure and verify the agreed backup of all affected files,
   including the index and destinations. Copy only approved text as
   in step 4 above, verbatim except for relative link targets. Wait
   for each write to succeed. Separately read back and compare each
   copy with its source and check the links. Update headers, index
   coverage and links. Only then reread the original and replace the
   approved passages with their pointers if still unchanged.
4. **Check against the backup** as in steps 5–6. Match the saved
   diff to the proposal, including every protected line, link and
   file ending. Check for new trailing spaces or extra blank lines
   at the end of each file.
   Lint changed paths, compare the link audit with the baseline and
   repeat the full size check. On drift, failure or missing content,
   stop and [report the pause](#if-the-upgrade-pauses). On success
   resume only the authorized steps.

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

## Check sizes before an upgrade

Do this automatically **before any project edits, including running
the installer to refresh the rules**. Repeat if the files, plan,
checkout or scope change. A size check grants no approval.

1. **Preview the selected release.** Confirm placement, the trusted
   checkout and version first. Use its maintenance instructions. For
   each affected root, run the selected installer by absolute path
   with [these options](../../scripts.md#preview-an-upgrade).
   - Personal · `install --check-upgrade "$root"`. Keep the original
     tool homes. If the global refresh alone exceeds the limit, pause
     for its owner. Project moves cannot free space in that file.
   - Project · `install --project "$project" --check-upgrade` with the
     original `--within` flags, even for tracked rules. Omit
     `--update-rules` on the preview.
   - Use the owner’s [budget](../../standard.md#the-size-budget).
     If different from 32768, pass `--budget-bytes N` on the preview,
     the install step that writes, lint and audit. Leave it off
     `install --check` and `install --version`. On the preview, exit 1
     identifies a size finding. Exit 2, denial or missing evidence
     means stop before any change.
2. **Check the actual plan in memory.** Compare bytes at each step
   with the reported maximum for the root file. Include earlier
   checklist edits, refresh, guidance and final field. Check each
   other affected file and instruction chain too. Include any links
   to changing files. Stop on an unresolved link or size. Reuse the preview
   only where the exact text matches. If adding or revising version
   guidance, resolve any open choices with the owner before proposing
   moves. Ask about the first entry and whether to record future patches
   automatically within scope or [propose each edit](../workbench-setup/SKILL.md#set-up-a-new-context-root).
   Keep stricter rules. With approval, replace draft guidance in place.
   Measure the actual replacement.
   Count complete UTF-8 text, including line endings, blank lines,
   headers, pointers and link edits. Count a replacement just once.
   Even if the default append overflows, measure the actual wording
   or approved replacement. A smaller final file cannot excuse an
   earlier overflow.
   - For proposed moves, size the reorganization itself and render
     the refresh from the proposed text with the selected installer’s
     `project_instructions(path, old, record)`. Pass the `AGENTS.md`
     path, proposed text and validated placement text (`None` in a
     repository). Personal refresh leaves the root unchanged.
     Preserve line endings when reading. Only use a byte difference
     if all rendering inputs remain equivalent. Compare `newline_of`
     from that installer on both texts, managed and placement blocks,
     separators at each boundary, final newline, first line, release,
     scope and descendant selections. Removing the last LF paragraph
     in a mixed file can switch the entire block to CRLF. If you
     cannot establish exact sizes, stop before proposing or writing.
3. **If everything fits**, continue the authorized upgrade without
   asking about reorganization. Otherwise [make room](#make-room-during-an-upgrade)
   or pause. Never waive the installer’s own guard. Recheck inputs
   before each dependent edit. Stop and report any drift or failure.

## Update the installation

Explain which installation, release and shared uses an update would
affect. For an older compatible patch recommend updating. Once per
session ask “May I update this Workbench patch here, in a separate
thread, or should we keep it?” Continue work while waiting or after
a decline. For incompatible older tools, stop project work. Offer to
perform the required update and show the [steps](../../README.md#update). Preserve the marker even if old tools
call it malformed. A v0.3 checkout can print just `v0.3.x · change N`.

On acceptance by that installation's owner, handle the update and
checks yourself. If they choose another thread, use it where supported,
with the same limits. If unavailable, offer to do it here. Before fetching,
confirm the trusted source and agreed release. Follow the update steps
in the same mode and scope. Check for local edits, pins, trials and
other affected users first. Stop on conflicts. Before switching, give the
owner the current branch or detached state, commit, mode and scope in
the chat. For a patch, stay within the agreed minor. Inspect the fetched
target before a fast-forward.
Never pull past the agreed release, replace a trial, reset local work
or update another installation. Get review for tracked rules changes.
Once the release is selected, [check sizes](#check-sizes-before-an-upgrade)
in every affected project before the first refresh. Read that release’s
procedure even if this session started with older tools.
For an approved tracked rules change, add `--update-rules` only to
the project install step. Run the installer, its check and
`install --version`. Verify the result in a fresh session before
relying on refreshed instructions.

### If the upgrade pauses

Report the starting and current checkout, what changed, what stayed
intact, any backup and the next decision. A switched checkout may
already disagree with the installed rules even if root lint passes.
Leave the version field alone. To resume, recheck authority, placement,
release and files, then [preview sizes again](#check-sizes-before-an-upgrade).

Never switch back automatically. If the owner wants the previous
checkout, check local work, shared uses, settings, pins and compatibility
with every affected project first. Show the exact safe return plan and
get separate approval. For a clean checkout, for example, set
`saved_commit` to the confirmed starting commit and use
`git switch --detach "$saved_commit"` to leave branches in place.
Reconfirm placement. Run `install --version` and the installation check
in the original mode and scope. Stop and report any uncertainty or
mismatch. Never reset work or lower the project’s field.

## Verify a release

Use this on first use of a newer patch in the same minor, at the end
of fresh setup, or after completing an upgrade. For a private release
candidate, start this check explicitly on each root, including when
moving to the final release. Verification covers wiring and structure only.

**After any deferral, restart at step 1**, even in the same chat.
This includes read-only work, waiting for edit approval and waiting
for release confirmation. Rerun `install --version`, the installation
check and whole-root lint. Earlier results for these checks expire.
Check that the release evidence and approval still apply. Step 6 is
a separate final check.

1. **Identify both versions.** Use only the selected, trusted
   installation. If its source or placement is in doubt, stop before
   running code. Read the full first line. Run `install --version` alone.
   Only on the initial pass may you reuse a current result.
   Require success, an exact `Checkout: vX.Y.Z` or `Checkout: vX.Y.0-rc.N`
   and matching `Project upgrade target: vX.Y.0`. The installer checks
   the exact annotated tag against the changelog.
   - For a trial, dirty or unknown checkout report both lines and
     keep the field. Use a reliable target only for minor compatibility.
     Never repeat completed steps solely because a trial can’t verify
     a release.
   - Stop on a conflict, unknown major, missing target, damaged,
     repeated or unknown field. Keep the line. When the project is
     ahead, offer a tool update, including for the v0.3 format above.
2. **Check eligibility.** For `verified` in the same minor, stop on
   an exact match. Otherwise check for a candidate first.
   - **Either version is a candidate.** Compare candidate numbers
     numerically. Every candidate precedes the final release and all
     later patches in that minor. If the checkout is earlier, stop and
     keep the line. If later, get the project owner’s approval and
     recheck the whole [upgrade checklist](../../CHANGELOG.md) before
     continuing. Reuse confirmed steps. Complete changed or unproven
     steps first. Never advance automatically.
   - **Two final releases.** Compare patches numerically. If the
     local patch is older, [offer an update](#update-the-installation)
     and keep the line. A newer patch needs no checklist or patch log.

   For any other starting line use [Upgrade a project](#upgrade-a-project)
   unless finishing a proven [fresh setup](../workbench-setup/SKILL.md#set-up-a-new-context-root)
   or an already completed upgrade. Only accept the successful
   `Fresh setup:` output for this root if its upgrade target matches
   the current **Project upgrade target**. Otherwise check the released
   steps, reusing only confirmed work. Never lower a recorded version.
3. **Check the installation and project.** Run the selected installer's
   check, then plain `bin/context-lint` on the whole task root. Keep the
   existing scope. Pass the budget only to lint during verification.
   In personal mode use `install --check`.
   In project mode use `install --project "$project" --check` with any
   original `--within` options and `bin/context-lint --within "$project"`
   followed by the absolute root path. Require **silent success from
   both**. Check each command’s exit status or the tool’s explicit
   success result. Silence alone proves nothing. On failure or missing
   evidence keep the line, name the problem and offer repair. Continue
   only independent permitted work.
4. **Check authority.** On read-only work report the result and defer.
   The owner must approve the first `verified` entry during setup or
   upgrade. Between final releases, advance a patch automatically only
   when project instructions authorize it. Always respect the task,
   writer, holds and file limits. Writability alone grants nothing.
   For tracked files use normal review on an authorized branch. If
   out of scope or missing required approval, show the line and defer.
   A project that requires a proposal needs approval of that exact edit.
   General permission for routine edits cannot approve it. On resuming,
   restart at step 1. Keep approval for the same edit while its terms
   still apply. Never commit or publish just because verification passed.
5. **Confirm the release before recording.** Use the installation
   owner’s confirmation of this release in this checkout (required for
   a private candidate, including its tag and commit), or evidence
   from its selection or update that the tag and commit matched the
   trusted remote and release announcement. Reuse that evidence across
   sessions when available. The path, a local tag or another project’s
   field alone cannot establish publication. Without evidence ask the
   owner once to confirm this release. Leave the field and continue
   ordinary work while waiting. After that wait, restart at step 1.
   No routine network lookup.
6. **Immediately before writing, run `install --version` again.**
   Reread the file and confirm ownership. This second run is required
   even in the same session. If anything changed since step 1, stop and
   reassess. Use the full **Checkout** release. Replace the final field
   (`verified`, `version` or `change`) with ` · verified vX.Y.Z` or
   ` · verified vX.Y.0-rc.N`. Keep the full candidate suffix. Append
   it only if there was no field. Preserve all other text.
7. **Read back the line and lint the changed file.** After a minor
   upgrade lint the whole root again. If a check fails, restore only
   your own edit, and only if unchanged. Lint any restoration. Report
   conflicts. Never overwrite concurrent edits or report an unconfirmed
   result as saved.

## Upgrade a project

A newer installed minor requires a project upgrade. Offer this procedure
to the project owner, also for a missing or legacy field outside fresh
setup. Do independent ordinary work now. Start the upgrade only on
request or to finish authorized setup or migration.

1. Check the selected installation and first line as in [Verify a
   release](#verify-a-release). If a verified marker matches the minor,
   check eligibility there. If the project is ahead, stop project
   work and [offer the tool update](#update-the-installation). Have
   collaborators update their tools before sharing the new field.
   Preserve the marker. [Check sizes](#check-sizes-before-an-upgrade)
   before any upgrade edits even when the installation is current.
2. Use the **released** [checklists](../../CHANGELOG.md), oldest first.
   Skip the draft under Unreleased, intermediate installs and marker
   edits. Keep the agreed release and reuse confirmed upgrade steps.
   Verification after a deferral still starts at step 1 of *Verify a release*.
   A `verified` or old `version` field identifies completed minor steps.
   Only `verified` establishes verification. For a current legacy version,
   check the required guidance and completed steps before verification.
   `change 3` starts at v0.4.0. For `change 0` through `change 2`, a version
   below v0.4 or no field, start at the baseline. Recheck earlier evidence
   against the released text. Repeat changed or unproven steps. Follow
   *Finding and recording standing permissions* below for the baseline
   and [Check settings and memory](../workbench-check/settings-and-memory.md)
   for setting-backed grants. Bring required global edits to the user.
3. Lint the whole root. Record completed steps and exceptions once in
   the existing upkeep log and lint it. Reuse verified entries on retry.
   Leave the original line on any unfinished step. Recheck the starting
   field and release before [Verify a release](#verify-a-release). If
   either changed, reassess before continuing. Keep the evidence if
   recording must wait.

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
