---
name: workbench-check
description: Check one or more projects' Context Workbench files without editing them. Use for health checks, audits, broken links, stale or oversized files and installation checks. For a content review or comprehensive cleanup, also check whether the guidance is still correct and useful.
---

# Check project context

For home use [home checks](../../scripts.md#home-checks) throughout,
including content review. Never enumerate home or inspect notes. Check
children separately. Report excluded references as unchecked.

Before discovery, an audit or an inventory, confirm permission for the
filenames it can enumerate, the contents it can read or hash and the link
targets it can inspect. Naming a root can still cause a descendant scan.
Check only permitted paths. Describe any unchecked scope without exposing
excluded names. Keep required whole-root verification pending when only a
partial check is allowed.

By default, check structure and report. “Check this project's context
files” stops there, however many files it covers.

- If you're checking **one project**, use the steps below.
- If you're checking **several projects from one place**, use
  [Check several projects](#check-several-projects).
- Do the [fuller check](#a-fuller-check-when-asked) only when asked
  or as part of a content review.
- Only for a **comprehensive cleanup** or a request to **review the
  content**, also [review what the files say](#review-what-the-files-say)
  for each root in scope before reporting.

## Check one project

Run the scripts by their full path, with absolute paths, each on its own
(not chained with `;`, `&&` or a pipe), so its output and exit status stay
clear. `bin/` isn't on your PATH:

- `~/.agents/context-workbench/bin/context-root <folder>`
- `~/.agents/context-workbench/bin/context-lint --audit <root>`
- `~/.agents/context-workbench/install --check`

**Project installation.** Paths below are for a personal installation. When project instructions
name the Workbench, use the installed copies they name, add
`--within <project folder>` to each helper, and run `"$project/.agents/context-workbench/install" --project "$project" --check`.
Include the original `--within` options on that installer check. Don't
probe the home folder, even if a registry or memory is missing. See
[Personal and project installations](../workbench-setup/SKILL.md#personal-and-project-installations).
This check only reports. For an accepted update, follow [Update the installation](../workbench-maintain/SKILL.md#update-the-installation) separately.

What each line of their output means exactly is in
`~/.agents/context-workbench/scripts.md`. A message starting
`context-root:`, `context-lint:` or `install:` (exit status 2) is an
error: that check didn't run. Report the message, and never call the
project clean.

1. **Find the root.** Keep the requested folder. Run `context-root` with it.
   If the result is home and the request named another folder, stop and
   report that folder as unchecked. Never substitute home.
   For home itself, run the [bounded audit](../../scripts.md#home-checks)
   with the original folder and go straight to step 4. Check global wiring
   only on a separate request.
   If discovery prints nothing elsewhere, report no context root and offer the
   `workbench-setup` skill. Then skip step 2.
2. **Run `context-lint --audit <root>`** once, on the whole root.
3. **Run the installation check for your mode** once. Skip it only if the user asked about
   the project's files alone.
4. **Report coverage and outcome first.** Name the requested scope, which
   checks completed, and any unchecked paths or unavailable checks.
   Use the [exit-code example](../../scripts.md#how-to-read-the-result).
   Count findings by action and keep the detailed locations available.
   - **Problems** (lines without `audit:`). The project breaks the standard
     here, and a plain `context-lint` fails. Say what each kind means and
     the usual fix: a missing header or index row, a file over the size
     budget, a wrong first line in `WORKBENCH.md` (legacy `AGENTS.md`), a symlink in `context/`.
   - **Advisories** (`audit:` lines), grouped:
     - *Broken links*: a link in `AGENTS.md`, `WORKBENCH.md` or a context file points to a
       file that doesn't exist, to a heading that isn't there, or to a name
       whose upper and lower case differ from the file's. Common causes: a
       file moved, a heading was renamed, a path was written from the root
       instead of from the linking file's folder, or the file is kept
       elsewhere (not downloaded, ignored by Git). The check is a
       heuristic: look at the target before proposing a fix. Usually the
       fix is to correct the link. If a renamed heading is linked from
       several files, an anchor with the old name above it
       (`<a id="old-name"></a>`) keeps them all working.
     - *Stale files*: an `active` file whose `as-of` is over 30 days old.
       Check what the file claims against its source. Propose a new
       `as-of` only after confirming the claim, or a move to `history` or
       `reference` when it is no longer current.
     - *Near the budget*: a file over 75% of the size budget. Check its
       growth, owner and preservation requirements before proposing a split.
     - *Standing permissions*: use the marker lines to find their records
       in `AGENTS.md`. A marker can cover several explicitly named grants.
       A date alone gives no authority. List the covered grants and
       report malformed markers, missing or
       unclear endings, and missing evidence of the grant. Confirm any
       correction with the user. A permission that ends at a date or
       event needs no marker. For a named setting, see
       [Check a setting](settings-and-memory.md#check-a-setting).
     - *Verification*: distinguish fresh setup awaiting verification
       from missing, legacy or older records. Report the applicable
       [next step](../../versioning.md#2-check-your-project). Keep
       checks read-only even when the local patch is newer.
     - *Third-party instruction size*: group locations when you can show
       they use the same dependency. Keep each location and measured size.
       Client truncation requires separate evidence.
     - *Frozen copies*: matching hashes are information. Compare a mismatch
       to the approved original before changing the copy or recorded hash.
   - **The installation check**, if run. Require no output and exit 0 for
     success. Otherwise report each line with the fix it names,
     usually rerunning the installer in the same mode and scope. Local
     edits in the clone are the user's to keep or discard. An
     `AGENTS.override.md` line means Codex ignores the Workbench rules.
     What to do with that file is the user's call. For a newer version,
     follow [Update](../../README.md#update).
   - **What a clean run means**: the files are well-formed. It doesn't mean
     what they say is true.
5. **Offer repairs.** Make them only when the user asks: targeted edits,
   then lint every path you changed, as the always-loaded rules say.
   Moving, splitting, slimming and upgrading are the `workbench-maintain`
   skill's.

## Check several projects

1. **Get the folders.** Use the paths the user gives you. If they name
   none, the selected private list supplies them in step 2. Keep private
   paths in the user's local report. With a project installation, use the project's
   installed command and `--within <project folder>`. The list defaults
   to off, and a saved project choice applies unless the user gives a
   one-call override. If access is refused or disabled, ask for folders
   and keep the private list as it is.
2. **Check their roots and the installation.** Run
   `~/.agents/context-workbench/bin/context-audit <folder> <folder> ...`
   with the selected paths, or with no folders to check the known roots.
   With a project installation run `"$project/.agents/context-workbench/bin/context-audit"`
   with `--within "$project"` and any explicitly named folders.
   If it can't use the list (missing, empty or unreadable), ask the user
   which projects to include. It resolves folders, audits each distinct
   root and reports missing folders and errors. It checks each project's
   local wiring separately and checks personal wiring once when needed
   and accessible. An unavailable check stays on the report even when the other
   checks pass. Review each root's audit results and the permission
   records in its applicable instructions. Within the same cleanup,
   share each dated result with its owner. Reuse it while the root, scope,
   budget, installation and inputs match. Run affected checks after
   changes and run any fresh checks required for verification.
3. **Check global grants and tool memory once.** Skip this for a home-only
   check unless separately requested. Follow
   [Check settings and memory](settings-and-memory.md) for the global
   instructions, setting pointers in them or in the listed roots, and
   memory folders in scope. Report evidence you couldn't check and why.
   With a project installation, check only the instructions and folders the project
   or user names; no home probes.
4. **Give the user one report.** Include each root's result and the
   installation and global results. Keep excerpts and identifiers local
   and give counts or safe summaries for anything shared. Organize the
   follow-up by who can act.
   - **For you to decide.** Include permissions that need confirmation,
     settings with conflicting evidence, unclear memory paths and checks
     that need access or another folder.
   - **Housekeeping you can approve together.** Group like fixes with their
     projects and scope, such as correcting links whose targets you
     verified. Leave project judgment, rule changes and ownership with
     each project.
   - **For each project's owner.** Give a short request the user can copy.
     For example, "Use workbench-maintain to roll over the session log.
     Use our existing upkeep log, lint the changed files, and tell me
     where the older entries went." Name only the work supported by that
     project's findings and leave out unrelated private details.

The report changes no files or settings. The user's later repair request
sets the scope. Follow the project's rules and assigned writers for repairs
and log entries.

## A fuller check, when asked

After required startup checks, use only the index and the relevant
current state for this assessment. Read the state's header separately
before the relevant section. Say what you can establish about current
work, ownership, holds and the next action. Flag anything that would need
a further authorized read or is unknown. For the fuller check alone,
stop after the index and bounded state assessment.

## Review what the files say

Respect holds and privacy limits. Look outside the roots in scope or
contact an external service only when authorized.

1. **Try the [fuller check](#a-fuller-check-when-asked) first.** Say what
   the index and state alone tell a new reader about the current decision,
   owner, next step and any hold or pending transfer. Then follow the
   decision link if needed. Give the reason in one sentence and point
   to its source. Flag gaps, including a reason you can't find without
   reconstructing a conversation.
2. **Check the claims.** Review the applicable project instructions and
   every active context file in scope, including files indexed by folder.
   Include recent files even when lint and audit pass. Only report a
   future date if you can verify it in the recorded time zone.
   Check each current claim. Open its source when available and permitted.
   Compare an assignment with the task's current section, a default with
   the code that sets it or a decision with its recorded approval.
3. **Ask what still helps.** Flag obsolete, conflicting or vague directions,
   repeated instructions that can drift and old decisions that still look
   current. Distinguish these from useful pointers and dated explanations.
   Ask what still depends on each recurring duty, including `read-when`
   instructions left over from finished work. Flag unclear duties for
   a decision.
4. **Report structure and content separately.** Keep the usual results
   for structure. For content, say what you covered, what you couldn't
   verify and why. Missing evidence alone doesn't make a claim obsolete.
   Give each finding's location, evidence, effect and proposed fix or
   question. If a decision and the implementation disagree, show both
   and leave the choice to the owner.

Leave files, assignments and holds unchanged. A stale copy of an assignment
doesn't transfer ownership. Ask before changing or retiring any rule.
