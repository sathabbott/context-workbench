---
name: workbench-maintain
description: Move, rename or split a project's Context Workbench files, move finished work out of a state file, roll over a long log, slim an AGENTS.md that has grown, retire a finished piece of work's rules, end a standing permission, or upgrade the project or verify a Workbench release. Use when someone asks to clean up, tidy, reorganise, split, slim or upgrade a project's context files. Checking without changing anything is workbench-check, setting up or migrating is workbench-setup, and updating the selected installation needs its owner’s approval.
---

# Maintain a project's context

Use the selected Workbench installation for the scripts, `standard.md`,
`scripts.md`, `CHANGELOG.md` and `templates/`. The personal default is
`~/.agents/context-workbench`. For [project installation](../workbench-setup/SKILL.md#personal-and-project-installations),
confirm placement and any required parent rules before invoking local code.
Use `"$project/.agents/context-workbench"` and pass `--within "$project"`
and any approved extra `--within` options to every context script. Stay
out of the home folder. Use `--project "$project"` and the original
`--within` options on installer commands. The read-only version check
takes `--version` alone. Run each check separately using absolute paths,
without pipelines, chained commands or appended output, so you can see
each result and exit status. Stop on a denial.

Run `bin/context-lint` by its full path in that installation, with
`[--audit] <absolute path>...`. Use the owner’s
[size budget](../../standard.md#the-size-budget). If it differs from
32,768 bytes, pass `--budget-bytes N` to lint and audit, including
routine checks. The always-loaded rules apply throughout. Reread a file
before editing it, record decisions at once and lint every path you
touch, including old paths of moved files.

## Every time

Use this section and the procedure for the requested task. For example,
a log rollover uses [Roll over a long log](#roll-over-a-long-log).
Read the upgrade and release procedures for a task that needs them.
Before a root search, whole-root audit or preview, confirm permission
for names, reads, hashes and link destinations the check may touch.
Report omitted scope without exposing names. A partial check leaves
any required whole-root verification pending.

For every link baseline and follow-up, read `context-lint --audit`
output on **both 0 and 1**. Compare the links even if both runs return 0.
Report violations separately. Stop dependent work on [an incomplete
check](../../scripts.md#automated-audits). Keep plain lint as a separate check.

For a home workspace context root follow [home checks](../../scripts.md#home-checks)
throughout this procedure, including searches, recovery and automatic
verification. Never inventory home, follow excluded links, inspect notes,
or search for repositories. Limit edits and checks to the three home
instructions and managed context and log trees. Check applicable children
and global wiring separately. Stop if scope cannot be established.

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

### Back up affected files

Use a known Git revision for files it fully covers. For other originals,
agree on a permitted private location outside folders scanned for projects.
Use names that discovery ignores, such as `AGENTS.md.bak`, `WORKBENCH.md.bak`
and `context/README.md.bak`. Record each original path, backup location or
revision, and which files were absent. Verify the copies before editing.
Pause if there is no approved location or the copies cannot be verified.

## Comprehensive cleanup

When cleaning up a project's context as a whole, use `workbench-check`.
Include [Review what the files say](../workbench-check/SKILL.md#review-what-the-files-say).
Finish that review before the first edit. Even if only a few edits
are approved, check all active files in scope against the sources they
cite, including code and settings. Keep the check's access limits.
Report gaps. Reuse a dated check from this cleanup when its root, scope,
budget, installation and inputs still match. Run affected checks again
after edits and run any fresh checks the verification procedure requires.
Use the focused procedure for a routine tidy or move.

Findings grant no permission to act. Follow [Every time](#every-time)
and [End a standing permission](#end-a-standing-permission) where applicable.
Changing or retiring a rule needs the user's approval. Correcting a stale
copy to match the task's current section keeps the same owner. A change
of owner requires a [task transfer](../../standard.md#transfer-a-task).

Preserve the record of superseded decisions and their reasons.
For finished sections you move out of state, follow
[Tidy a state file](#tidy-a-state-file). [Check index length](#keep-the-index-short)
after moving material. Append any log corrections.
After authorized edits, check that the index and state still show the
current decision, owner, next step, holds and any pending transfer.
Check that the reason is easy to find.

## Move, rename, split

1. Move or split with targeted edits. A split file becomes several files by
   topic in the same area, each with its own header and index coverage.
2. Give each old path a row under *Old names* (old path → new paths). Search
   the root for the old path and update what mentions it: context files'
   text and `superseded-by`, the root's `AGENTS.md`, new log entries (never
   rewrite old ones), and approved untracked notes in the repositories.
   Use [Check settings and memory](../workbench-check/settings-and-memory.md#check-a-tool-memory-location)
   before any memory lookup. Confirm the original project from authorized
   metadata or the owner. A path check only establishes directory
   existence. If the mapping is mixed or unclear, report the gap and
   leave that memory alone. Get separate permission to read selected
   content and to change, move or remove it. Hold work that needs an
   unresolved required check.
   Use `context-lint --audit <root>` to find
   [broken links it can check](../../scripts.md#audit-link-checks).
   It skips links from logs, history and *Old names*. Check affected
   links outside that coverage directly where authorized. Report gaps.
3. A file that is no longer current: `status: history`, `superseded-by` its
   successor, and an `old/` home if it moves.

## Tidy a state file

When finished sections (relabelled `## Done: …` by the `workbench-plan`
skill) crowd a state file, or the user asks to tidy it after a task is
done:

1. Find links to the section and identify decisions and holds still
   in force. Ask if a hold is unclear. Before any edit, run
   `context-lint --audit <root>` and note the links already broken. Reuse
   a matching audit from [Comprehensive cleanup](#comprehensive-cleanup)
   if available. Stop if the audit is incomplete. Then label the finished
   section before copying if needed, for example
   `## Done: fit the signal peak (2026-11-12)`.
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
   result and rerun the same audit. Compare its broken links with the
   baseline to find any links the move broke.
6. **Log last.** Record the completed move in the upkeep log. Never
   send this entry in the same response or patch as the state or
   index edits. Lint every changed path.

If a step fails, stop dependent work and report what changed. A failed
or unverified copy leaves the original intact.

## Roll over a long log

When a log nears the size budget, move its oldest entries verbatim to
`context/old/<topic>-log-<YYYY-MM>.md`. Use the month of the newest
entry moved, a `status: history` header and index coverage. Keep newer
entries in the log. Adjust only relative link targets in the moved
text. Append an entry linking to the archive. As in
[Tidy a state file](#tidy-a-state-file), preserve incoming links. Keep
old log anchors on the pointer for references you can’t edit. Check links
from the moved entries directly. The audit skips logs and history as
link sources.

## Keep the index short

During authorized upkeep, check `context/README.md` after each move or
rollover. Keep current work, decisions, owners, holds, open items and
the rows that give every file coverage. Check whether the bulk is old
navigation or new material. A long list of earlier paths can outlive a
cleanup of the files themselves.

When historical links crowd out current work, use the [copy and check
steps](#tidy-a-state-file) for the detailed history and older *Old names*
rows. Keep the headings and short pointers in place. Use a dated
`status: history` file under `context/old/`, with a normal index link
outside *Old names*. Keep a route from the newest list to earlier ones.
Split before the [size limit](../../standard.md#the-size-budget).
Check old links and section anchors directly after each move. Lint
skips *Old names* and the audit skips history as a link source. Compare
active work and restrictions with the originals. Log the move last.
Leave it alone during installation or an unrelated upgrade.

## Slim an AGENTS.md

For an `AGENTS.md` that has grown past what every session should load.
**During an upgrade** use [Make room during an upgrade](#make-room-during-an-upgrade)
below instead of starting with a backup. Get one decision before any writes.

1. **Back up first, and take a baseline.** [Back up every affected
   file](#back-up-affected-files). Run `context-lint --audit <root>` and
   note the links already broken.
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
   - Keep the first line, the entire Workbench pointer, *Third-party
     checkouts* (sentence and table) and *Frozen instruction copies*
     exactly as they are. For a legacy root keep the inline marker and
     guidance intact.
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
   sizes. [Back up and verify every affected file](#back-up-affected-files),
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
   rules and prohibitions that still apply stay. Check each permission
   against its recorded ending and any withdrawal. An indefinite
   permission ends only if the user withdraws it. If unclear, ask before
   relying on it or moving it. Use
   [End a standing permission](#end-a-standing-permission) for each ended
   grant. Leave other grants in place within their original scope. The
   finished work still needs a new request.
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
   checkout and version first. Use its maintenance instructions. Before
   a whole-root preview, confirm permission for the names it can
   encounter, instructions it can read and link destinations it can
   inspect. Report any omitted scope without exposing private names.
   A partial preview leaves required whole-root checks pending. For each
   affected root, run the selected installer by absolute path
   with [these options](../../scripts.md#preview-an-upgrade). One
   `bin/context-audit --check-upgrade` can cover several authorized
   roots with the same trusted installation and budget. Check coverage
   against all affected projects, including those absent from the list.
   Reuse complete results. Keep the regular audit separate.
   - Personal · `~/.agents/context-workbench/install --check-upgrade "$root"`.
     Keep the original tool homes. If the global refresh alone exceeds
     the limit, pause for its owner. Project moves cannot free space in
     that file.
   - Project · `"$project/.agents/context-workbench/install" --project "$project" --check-upgrade`
     with the original `--within` flags, even for tracked rules. Omit
     `--update-rules` on the preview. To review a replacement block,
     use `--diff` privately on this single-project command. Confirm
     permission for its contents. Never copy the diff into shared logs.
   - Use the owner’s [budget](../../standard.md#the-size-budget).
     If different from 32768, pass `--budget-bytes N` on the preview,
     the install step that writes, lint and audit. Leave it off
     `install --check` and `install --version`.
   - For the project, **Refresh** determines the preview result. **Current** is
     for comparison. A changing personal Codex file can also exceed
     its own limit. Exit 1 reports an excess. Check the actual plan in
     step 2 even on exit 0. Exit 2, denial or missing evidence means
     stop before any change.
2. **Check the actual plan in memory.** Compare bytes at each step
   with the reported maximum for the root file. Include earlier
   checklist edits, refresh, guidance and final field. Check each
   other affected file and instruction chain too. Include any links
   to changing files. Stop on an unresolved link or size. Reuse the preview
   only where the exact text matches. Identify whether the preview
   counts copied text or the proposed replacement. The separately read
   sibling is measured apart from the automatic instruction chain.
   If adding or revising version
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
   - Measure the exact pointer and each selected descendant. The separate
     WORKBENCH.md read does not count toward Codex discovery. Check its
     content, links and scope separately. Stop on collisions or drift.
3. **If everything fits**, continue the authorized upgrade without
   asking about reorganization. Otherwise [make room](#make-room-during-an-upgrade)
   or pause. Never waive the installer’s own guard. Recheck inputs
   before each dependent edit. Stop and report any drift or failure.

## Move to WORKBENCH.md

Use this during the approved v0.5 upgrade. Preserve all personal and
project rules, privacy limits, decisions and grants. Never hide a
pointer under an override or inside another tool's managed block.

1. **Before switching the checkout**, confirm both files will be readable
   on every required route, including collaborators and restricted
   workers, at startup and after compaction. Where the procedure allows,
   provide reviewed full instructions for a worker unable to read the
   pointer's target. Pause the affected route if neither is possible.
   Never grant extra access.
   - A project owner may record a client outside this upgrade's scope
     only after establishing that nobody uses it on any project route.
     Include collaborators, delegated and restricted workers, and
     automatic and resumed work. Verify the client before adopting it.
     Unknown use or an unavailable required client leaves completion
     and the version field pending. Personal installs may wire one
     client. Project installs still wire both. Keep the installation
     and whole-root checks. Workbench release testing still covers both
     clients, and any stricter private verification hold still applies.
2. **After selecting the release and before the first refresh**, check its
   [path and list restrictions](../../CHANGELOG.md#optional-home-context)
   even if home setup is skipped. Confirm compatible tools for all
   collaborators and [preview every affected root](#check-sizes-before-an-upgrade).
   Get the owner's approval of the exact move, including section
   boundaries, custom wording, line endings, links and both files.
   Pause conflicting sessions and [verify the approved backups](#back-up-affected-files)
   before changing any files. Recheck the approved inputs just before
   the first write. Pause if they changed. Reuse a current pair after
   checking it against the release.
3. With a personal installation, refresh personal wiring separately from
   the project edit. Move the marker verbatim to the first line of
   WORKBENCH.md. Move only the Workbench version section there. Use
   `templates/root-WORKBENCH.md` to add missing personal guidance.
   Project installation uses `templates/project-WORKBENCH.md`. Put the exact
   Context Workbench section from the AGENTS template before a complete
   heading or after the user's text. With a project installation the approved
   installer refresh uses `--update-rules` to split the files and keep
   plain placement with the managed rules. Preserve Git's ignored
   placement. Never carry plain placement into Git.
4. Compare the result with the owner's approved text. Reconcile earlier
   version guidance with the new template before verification. Keep
   stricter wording and the owner's patch choice. Confirm the user text
   stayed intact. Check the Claude import and all links. Stop on a
   partial write. Compare with backups before completing or restoring
   both files together. Never overwrite intervening edits.
5. Run installation checks and whole-root lint. In every required fresh
   client verify both reads, placement, discovery and version before data,
   then verify ordinary work and pickup. Record the scope and results.
   Finish the checklist and verify before sharing the pair together.
   Never share candidate markers. For rollback remove new wiring using
   the new installer before reverting, restore compatible pairs, then
   run and check the old installer before resuming sessions.

## Update the installation

Explain which installation, release and shared uses an update would
affect. For an older compatible patch recommend updating. Once per
session ask “May I update this Workbench patch here, in a separate
thread, or should we keep it?” Continue work while waiting or after
a decline. For incompatible older tools, stop project work. Offer to
perform the required update and show the [steps](../../README.md#update). Preserve the marker even if old tools
call it malformed. A v0.3 checkout can print just `v0.3.x · change N`.

For “Update Workbench to the latest release”, do the work in place
once the installation owner authorizes it. If they choose another
thread, keep the same limits. Use these first steps on every release.

1. [Find and protect the installation](../../versioning.md#update).
   Check trust and placement before running local software. Confirm
   scope, other users, settings, local work, pins, trials and holds.
   Arrange a pause and one writer. Stop on uncertainty, including an
   unexplained detached checkout. Keep the original branch, commit,
   mode and scope in a private record.
2. [Verify the requested release](../../tester-migration.md#verify-the-release-on-main).
   Use the latest public final for “latest”. Restrict a patch to the
   agreed minor. Don’t ask the user to find a tag, commit or guide
   unless the evidence is missing or conflicts.
3. **Before switching**, read `skills/workbench-maintain/SKILL.md` from
   the verified commit, starting with *Update the installation*, plus
   `CHANGELOG.md` and the incoming steps they name. Use
   [these Git commands](../../versioning.md#choose-a-release). Follow that
   release’s procedure from here. Keep the original limits. A version
   mismatch can pause project work while allowing the owner’s requested
   installation update. Never bypass a denial or a trust check.

For [v0.5 to v0.6](../../upgrade-v0.6.md), prepare audit
callers, confirm any home edit and check each project installation
with its matching tools before switching. One refusal pauses a shared
switch. Check access for any [instruction split](#move-to-workbenchmd). Use the
[agreed switch](../../versioning.md#choose-a-release) once. Never pull
past the release. Confirm checkout and placement. [Preview](#check-sizes-before-an-upgrade)
all affected roots before the first refresh. [Review the project diff](../../upgrade-v0.6.md#review-the-project-rules)
and protect local rules before any project `--update-rules`. Repeat
review on change. [Reinstall and check](../../versioning.md#reinstall-and-check)
in the original mode and scope. Never uninstall as an update step.
Report software checks, outstanding project steps and stale chat
instructions separately. Hand off to a fresh session with the verified
commit, root, decisions and pending checks.

### If the upgrade pauses

Report the starting and current checkout, what changed, what stayed
intact, any backup and the next decision. A switched checkout may
already disagree with the installed rules even if root lint passes.
Leave the version field alone. Before any further change check authority,
holds, scope, placement and files again. Reconstruct progress from the
checkout, installation check, project log and backups. Compare any later
edits. If the starting point or permission is unclear, ask. Read the
verified release’s instructions again. For a [v0.5 transition](../../upgrade-v0.6.md#if-you-have-already-switched)
check for missed reminders. [Preview again](#check-sizes-before-an-upgrade).
Resume only the outstanding approved steps.

Never switch back automatically. If the owner wants the previous
checkout, check local work (including ignored files), shared uses,
settings, pins and compatibility with every affected project. Show the
exact safe return plan and get separate approval. If you refreshed wiring
or split the instructions, follow [Move to WORKBENCH.md, step 5](#move-to-workbenchmd)
as part of that plan. Check
[settings compatibility](../../tester-migration.md#if-you-need-the-earlier-setup)
before removing new wiring.

For a clean checkout with no wiring or project edits to undo, protect
any local files. Set `saved_commit` to the confirmed starting commit and
run `git switch --detach --no-overwrite-ignore "$saved_commit"` to leave
branches in place. Stop if the switch fails. Reconfirm placement. Run
`install --version` and the installation check in the original mode and
scope. Stop and report any uncertainty or mismatch. Never reset work or
lower the project’s field.

## Verify a release

Read and edit the marker only on the first line of WORKBENCH.md after
migration. For legacy inline records, preserve the AGENTS.md line until
conversion. Never fall back from a broken pair.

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
     keep the line. If later, continue independent work. Get the project owner’s approval and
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
   With a personal installation use `install --check`.
   With a project installation use `install --project "$project" --check` with any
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
   from [public release verification](../../tester-migration.md#verify-the-release-on-main).
   Reuse that evidence across sessions when available. The path, a local tag or another project’s
   field alone cannot establish publication. On an authorized update
   perform the lookup. Ask only if evidence conflicts or is unavailable.
   Leave the field and continue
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
   collaborators update their tools before sharing shorter instructions
   or the new field.
   Preserve the marker. [Check sizes](#check-sizes-before-an-upgrade)
   before any upgrade edits even when the installation is current.
2. Use the **released** [checklists](../../CHANGELOG.md), oldest first.
   Skip the draft under Unreleased, intermediate installs and marker
   edits. When an older checklist names `AGENTS.md` for the first-line
   marker, use the selected marker file for the current layout. A paired
   root keeps its root name, standard and version on line one of
   `WORKBENCH.md`. Leave the historical checklist text intact. Keep the
   agreed release and reuse confirmed upgrade steps.
   For v0.6 adoption, [review the startup section](../../upgrade-v0.6.md#adopt-v06-in-each-project)
   separately from line one. A personal root with the older section
   still needs the reviewed replacement. Preserve custom text and the
   owner’s patch choice. Check the new reminder and retained scoped
   checks in each project installation. Check fresh
   startup and audit reminders before recording either mode.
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

- Search, ignoring case, authorized `AGENTS.md`, `CLAUDE.md`, `logs/` and
  `context/` sources, history files included, for wording such as "authori",
  "permission", "grant", "allow", "without asking", "until". Old permissions
  hide in history files and old log entries that still read as live ("until
  I revoke"). A one-off approval isn't a standing permission. Before
  checking any memory, confirm the original project and obtain permission
  for the selected entries as in [Move, rename, split](#move-rename-split).
  Report gaps and hold verification if a required check is unresolved.
- The user decides whether a grant you find is still in force. One in
  force moves into the instructions for its scope with their go-ahead.
  Put a project grant in the root’s `AGENTS.md` and a user-wide one in
  the user’s global instructions. For an ended grant in `AGENTS.md`,
  follow *End a standing permission*. For one found elsewhere, note the
  date it ended in the appropriate existing log. Keep ended global
  grants and any private text in a private record. Take either kind out of
  `CLAUDE.md` and the selected tool memory only with authority to change
  those files. Leave history files and old log entries as they are.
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
- If a permission has become routine, ask the user whether it should
  become a rule. Explain that a rule has no ending of its own and the
  permission audit won’t list it. If they agree, show the exact wording
  with the same scope and conditions. With approval, put a project rule
  in that project’s `AGENTS.md`. Bring a user-wide rule to the user for
  the appropriate global instructions. Follow
  [End a standing permission](#end-a-standing-permission) for the
  original grant. Keep global and private text in a private record.
