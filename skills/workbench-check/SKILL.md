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

If the Codex limit differs from 32,768 bytes, pass `--budget-bytes N`
to each lint and audit of project files, using that limit in bytes.
Group projects with the same limit. Leave this option off discovery
and the installer’s `--check`.

Use the installation selected by the project’s instructions. Run each
command separately by absolute path, with absolute folder arguments.
Wait for its output and exit status.

- **Project installation**
  - Follow [placement and scope](../../project-rules.md) first. Use the
    installed `"$project/.agents/context-workbench"` copy. Pass
    `--within "$project"` to each context script. Repeat any approved
    extra `--within` paths needed for the check, including for Git
    metadata. Keep the original scope on installer checks. Stay out of
    the home folder.
- **Personal installation**
  - Use `~/.agents/context-workbench`.

For both [audits](../../scripts.md#automated-audits), read the report
even on 0. Flag violations on 1. Treat 2, unexpected exits, errors on
stderr or 1 without standard output as incomplete. Keep completed results.
On 2, report any findings printed for the failed root. Leave unchecked
work and that root’s upgrade status unknown.

- **One project or files only**
  - Use [Check one project](#check-one-project) for each requested project.
    For files only, skip the installation check. Keep the required
    startup and version checks. If the folders are unclear, ask which
    to include.
- **Several projects and their installations**
  - Use [Check several projects](#check-several-projects).
- Do the [fuller check](#a-fuller-check-when-asked) only when asked
  or as part of a content review.
- Only for a **comprehensive cleanup** or a request to **review the
  content**, also [review what the files say](#review-what-the-files-say)
  for each root in scope before reporting.

## Check one project

1. **Find the root.** Keep the requested folder. Run `bin/context-root <folder>`
   from the selected installation.
   If the result is home and the request named another folder, stop and
   report that folder as unchecked. Never substitute home.
   For home itself, run the [bounded audit](../../scripts.md#home-checks)
   with the original folder and go straight to step 4. Check global wiring
   only on a separate request.
   If discovery succeeds with no output, stop and report any missing
   declared root. If none was declared, report that no root was found,
   offer `workbench-setup` and skip step 2.
2. **Check the root’s structure.** Run `bin/context-lint --audit <root>`
   from the selected installation once on the whole root.
3. **Check the installation once**, unless asked about files alone.
   For a project installation run
   `"$project/.agents/context-workbench/install" --project "$project" --check`
   with the original scope. For a personal installation run
   `~/.agents/context-workbench/install --check`. This only reports.
   Handle an accepted [update](../workbench-maintain/SKILL.md#update-the-installation)
   separately.
4. **Report coverage and outcome first.** Name the requested scope, which
   checks completed, and any unchecked paths or unavailable checks.
   Use the [exit codes](../../scripts.md#how-to-read-the-result).
   Count findings by action and keep the detailed locations available.
   - **Violations** include plain lint problems such as missing headers,
     invalid instructions, changed frozen copies or files over budget.
     Explain each fix. The only `audit:` violation is `malformed permission marker`.
     Review it with the user even if plain lint passed.
   - **Advisories** include all other `audit:` findings.
     - *Links.* Verify the target, heading, case and path from the
       linking file. Some files move or stay out of Git.
       To preserve links to a renamed heading, suggest an anchor
       above it (`<a id="old-name"></a>`).
     - *Instruction pair.* If Git tracks only one file, check what a
       new clone would receive. Never stage either file during a check.
       Flag private paths or rules before suggesting a shared copy.
     - *Stale files*: an `active` file whose `as-of` is over 30 days old.
       Check what the file claims against its source. Propose a new
       `as-of` only after confirming the claim, or a move to `history` or
       `reference` when it is no longer current.
     - *Near the budget* applies to a file or a set of instructions
       loaded together that exceeds 75% of the budget but still fits.
       Check growth, ownership and preservation requirements before
       proposing a split.
     - *Standing permissions*: use the marker lines to find their records
       in `AGENTS.md`. A marker can cover several explicitly named grants.
       A date alone gives no authority. List the covered grants and
       report missing or unclear endings and missing evidence of the
       grant. Confirm any correction with the user. A permission that ends at a date or
       event needs no marker. For a named setting, see
       [Check a setting](settings-and-memory.md#check-a-setting).
     - *Verification*. Check the setup evidence. A missing field alone
       can’t distinguish fresh setup awaiting verification from an older
       project that needs an upgrade. Reuse each current
       [compatibility result](../../scripts.md#version). Report minimum
       conflicts, missed steps and pending verification separately.
       Compare suspect startup text privately with the verified release.
       Check custom rules even when the audit finds no known old text.
       Keep checks read-only even on a newer patch.
     - *Third-party instruction size*: group locations when you can show
       they use the same dependency. Keep each location and measured size.
       Client truncation requires separate evidence.
     - *Frozen copies*: matching hashes are information. Compare a mismatch
       to the approved original before changing the copy or recorded hash.
   - **The installation check**, if run. Require no output and exit 0 for
     success. Otherwise report each line with the fix it names,
     usually rerunning the installer in the same mode and scope. Local
     edits in the clone are the user's to keep or discard. A personal
     `AGENTS.override.md` finding means the path exists, even if the file
     is empty. Check which instructions the client loaded if you can.
     Otherwise report that as unknown. The owner decides how to
     preserve the rules and move the override aside before retrying a
     blocked installation. For a newer version, follow
     [Update](../../README.md#update).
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
2. **Check the roots and installation.** Run the selected
   `bin/context-audit` by absolute path with the approved scope. Supply
   named folders to bypass the list. Otherwise omit folders and use
   the selected list. If the list is unavailable, ask for folders.
   The command checks each distinct root it can reach. Project wiring
   needs the same trusted checkout. Scoped audits leave personal wiring
   unchecked. Report unavailable checks separately even when every
   completed check passes. For a listed audit, compare coverage counts
   with the list. A missing root is unchecked in either mode. Apply the
   [same reporting rules](#check-one-project) to each completed root,
   including reminders on 0. Review each root's permission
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
2. **Check current claims against their sources.** Include applicable
   instructions and every active file in scope, even recent files and
   those indexed by folder. Use [link checks](../../scripts.md#audit-link-checks)
   to find broken references. Open permitted sources even on a clean audit.
   - Compare examples with governing rules and defaults with code.
     Check decisions and open findings against later approvals, changes
     and evidence. Keep the reasons for superseded or declined advice.
   - For a full authorized scan, compare [private status](../../scripts.md#current-work)
     with the active sources. Account for gaps, including restrictions
     under checked items or closed headings. Never send record text
     with aggregate findings. A clean result cannot establish permission.
   - Compare owner, revision, writer and recipient with the current
     assignment. Check receipt, outstanding promises, transfers and holds.
     Verify future dates in the recorded time zone.
3. **Ask what still helps.** Flag conflicting, vague or repeated rules
   and history that looks current. Check who still relies on recurring
   duties and `read-when` directions. Keep useful pointers.
4. **Report structure and content separately.** Keep the usual results
   for structure. For content, say what you covered, what you couldn't
   verify and why. Missing evidence alone doesn't make a claim obsolete.
   Give each finding's location, evidence, effect and proposed fix or
   question. For conflicts, show both sources and leave the choice
   to the owner.

Leave files, assignments and holds unchanged. A stale copy of an assignment
doesn't transfer ownership. Ask before changing or retiring any rule.
