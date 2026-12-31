# Versions and updates

[Check the installation](#check) · [Update](#update) · [Recover local changes](#recover-from-local-changes-in-the-installed-copy) · [Uninstall](#uninstall)

<a id="workbench-versions"></a>

Can you keep working with the Workbench you have? Check each *context
root* (the folder with `context/README.md`) separately, including
[home](scripts.md#home-checks) if enabled. Compare the tools you use
there with the *marker*, the `Context root:` line in `WORKBENCH.md`.
Older projects may still have it in `AGENTS.md`.

- **Checkout**
  - Your *checkout* is the folder with the Workbench software you use.
    The `Checkout` line identifies the copy in that folder.
- **Project upgrade target**
  - The last required checklist in the [changelog](CHANGELOG.md).
    It stays the same through patches and optional minors.
- **Software minor**
  - The major and minor these tools support, even without Git.
- **Requires Workbench**
  - The oldest software minor that can read these rules. Look in
    `WORKBENCH.md`. Recording a newer release leaves this limit alone.
- **Verified release**
  - The latest Workbench version verified for that context root.
    Its installation and project files passed structural checks then.
    Those checks can’t tell whether the project’s conclusions are right.

The `verified` field starts with v0.5. The versions below are examples.
Keep earlier records until you [upgrade the project](#3-upgrade-when-there-are-steps-to-do).

The public interface covers documented commands, options, output, file
formats and skill workflows. During 0.x it can change. A [minor release](CONTRIBUTING.md#releases)
can add features without requiring a project upgrade. Patches are
compatible fixes. From 1.0 the plan is [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## 1. Check your Workbench

Your agent checks each root at startup and after compaction. To check for
yourself, start with the installation named by `standard:`.

- **Project installation**
  - Check *placement* first. Match the physical project folder and
    checkout to the private record and read the confirmed parent rules.
    If they don’t match, [confirm placement again](getting-started.md#a-new-clone-worktree-or-move)
    before running local software.
- **Personal installation**
  - Use `~/.agents/context-workbench`.

Look for the regular file `templates/WORKBENCH.md` in the selected
installation. If you’ve confirmed the tools are absent, [follow the
available project rules](#2-check-your-project). If the tools are present
but the file is missing or you can’t confirm it, stop and ask the owner.
Otherwise run this command by itself from the selected checkout.

```bash
./install --version
```

Suppose v0.6 requires a project change and v0.7 adds an optional feature.
At v0.7.2 the *major* is 0, the *minor* is 7 and the *patch* is 2.

```text
Checkout: v0.7.2
Project upgrade target: v0.6.0
Software minor: v0.7
```

Check for success and all three lines. Only [confirmed v0.5 tools](upgrade-v0.6.md)
use two. For missing lines or versions before v0.5, stop and
[check recovery](upgrade-v0.6.md#v050-recovery). If `Checkout` doesn’t give an exact release,
[check what it means](#what-else-might-checkout-say).

## 2. Check your project

Open `WORKBENCH.md` beside the project’s `context/` folder.
For an older project, look for the marker in `AGENTS.md` instead.
The *pointer* in `AGENTS.md` tells the agent to read `WORKBENCH.md`. If you find
only one half of a managed pair, or both files have a marker, stop
and check with the owner. The optional *version field* ends the marker.
Look for `· verified` and the release number. An older `· version` or
`· change` records earlier upgrade steps only.

**No field on a new project yet?** Show the agent the successful
`context-init` output for this folder. Keep `context root:`, the
`created:` entries for both `AGENTS.md` and `WORKBENCH.md`, and
`to do: Fresh setup:` with its target. For [home](getting-started.md#optional-home-context),
keep `context root:` and `Fresh setup:` from home setup.

If the target still matches, the agent checks the installation and
the whole root. Even when both pass, the field stays blank until the
agent confirms the exact release and the owner approves the first entry.
Decide separately whether to allow later patch edits. If the target
changed or the evidence is missing, [check the upgrade steps](#3-upgrade-when-there-are-steps-to-do).

Your agent never requests project data, even a CSV header, before
or alongside a required placement or version check. If that check is
missing, pending, denied, failed or inconclusive, those reads stay
on hold. The agent can still help resolve the problem.

**Can you work with a teammate’s newer file?** Suppose they verified
the project on v0.7.2. An existing installation can keep using v0.6
if the file says `Requires Workbench: v0.6`. Keep the marker and rules
intact. Use matching trusted tools to set up a new clone, repair or
remove the project installation, or change its rules or private settings.

Have your agent run the [compatibility check](scripts.md#version) on
each root. In the trusted checkout, use `./install --compatibility "$root"`
for a personal installation. For a project installation use
`./install --project "$project" --compatibility` with the same
`--within` options as before. Run just the one command.

| Result | What to do |
|---|---|
| Stop or check failed | Keep the file. Resolve missing or conflicting information with the owner. If your software is below the minimum, [update it](#update). |
| Required steps since verification | Offer the owner the [project upgrade](#3-upgrade-when-there-are-steps-to-do). Wait for approval. Independent work can continue. |
| Later compatible release, no required steps | Offer [verification](skills/workbench-maintain/SKILL.md#verify-a-release). Keep the old marker until approved. |
| Same final release | Keep working. |
| Older installed patch | Keep working. Choose whether to update here, in another chat or leave it. |
| Newer installed patch | The agent starts verification. It can record the patch only with both task and project permission. Tracked edits need review. |
| Trial, dirty or unknown checkout | Only the software minor and required steps are known. Keep the field. |
| Private release candidate | Keep it private. Check the [candidate order](skills/workbench-maintain/SKILL.md#verify-a-release) and get approval before advancing. |

A v0.5 file may have no minimum. Keep its evidence when you update.
A file verified at v0.6 or later needs a minimum. If it’s missing, stop
and recover the reviewed instructions. Never invent a value or lower a
record. After any wait, [repeat verification](skills/workbench-maintain/SKILL.md#verify-a-release)
before editing.

- **What if the installation is unavailable?**
  - A denied read, a broken link or missing required rules still stop
    the work that needs them. Never switch to a different installation.
  - If Workbench is present and the saved project path is confirmed
    stale, [confirm placement again](getting-started.md#a-new-clone-worktree-or-move)
    to resume Workbench. While it’s paused, the agent first confirms and
    reads the current parent rules or confirms none apply here. The old
    record alone cannot establish this. If unsure, the agent pauses and
    asks. Once confirmed, independent work such as a permitted CSV row
    count needs no Workbench command or version result. Holds, privacy
    rules and known incompatibilities still apply.

## 3. Upgrade when there are steps to do

Use this for a missed checklist, an older project record or a setup whose
evidence is missing or out of date. Reuse steps you can confirm.

| Last field on line one | Where to start |
|---|---|
| `· verified v0.5.2` with newer tools | Apply required checklists after v0.5, oldest first. Skip optional minors. |
| `· version` at v0.4.0 or later | Check earlier steps, then take required steps after the recorded minor. |
| `· change 3` | Follow v0.4.0 and later required checklists. Skip the baseline. |
| `· change 0` through `· change 2`, a version below v0.4, or no field without current setup evidence | Check the [baseline](CHANGELOG.md#baseline-for-older-or-unrecorded-projects), then each required checklist. |
| Unknown major or change number, conflicting or damaged fields | Stop. Keep the line and resolve it with the owner. |

1. **Choose the release once.**
   - **Already using the agreed release?**
     - Keep that checkout. Reuse the installation owner’s confirmation
       or [check the public release](#verify-the-release-on-main).
       Stop on a conflict with the release or changelog.
   - For [v0.6 adoption](upgrade-v0.6.md#plan-the-conversion), plan the
     full conversion before switching or editing. A safe, approved
     refresh can proceed while one project’s conversion waits. Keep
     that project’s earlier marker. Pause the affected work. A declined
     required refresh or uncertain compatibility stops a shared switch.
   - **Need a different checkout version?**
     - Follow [Update](#update) through [Reinstall and check](#reinstall-and-check).
       Check access before switching and preview the projects before
       refreshing. If the update pauses, resolve the problem there.
       After success, return here for the project steps.
2. **Check each affected project before the first refresh or any project edits.**
   - For v0.5, check [paths and private roots lists](CHANGELOG.md#optional-home-context)
     even if you skip home setup. For an instruction split, follow
     [Move to WORKBENCH.md](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
     for access, compatible tools, the exact plan, owner approval and
     verified backups.
   - Have the agent [preview every affected root](scripts.md#preview-an-upgrade)
     and check the actual text at each step, even if your tools are
     current. Reuse an earlier preview only for the same inputs and
     proposed text. Check any remaining edits before making them.
     If everything fits, skip reorganization.
   - If space is short, review the moves, destinations, replacement
     pointers, backup and sizes together. One approval covers those
     moves. Your rules and permissions stay in the instructions. If
     you decline or nothing fits safely, the agent leaves the files
     alone and pauses the upgrade. If the checkout already changed,
     the installed rules may still match the previous release.
     [Check where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses)
     before continuing.
3. **Check that installation is complete.**
   - Already reinstalled and checked this version? Continue to step 4.
     If the installation still needs refreshing, [reinstall and check](#reinstall-and-check)
     in the same mode and scope after the preview. Stop on an error.
   - A project refresh can update recognized rules. A personal project
     edit needs separate approval.
     Have collaborators update before sharing a new field.
4. For v0.6, [apply and check all active records](upgrade-v0.6.md#finish-the-conversion)
   before verifying. **Open a fresh chat in the project.** Give it the release and check
   results. Ask

   > Use workbench-maintain to upgrade this project. Show me which
   > checklist steps apply, what you verified and where you recorded it.

5. **Check the result.**
   - Follow the [released checklists](CHANGELOG.md) oldest first. Skip
     intermediate installs and marker edits. Check the upkeep log and
     [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).
   - Keep the old line until every step passes and the owner approves
     the first entry. Preserve `standard:`. Have the agent replace
     just the old `version`, `change` or `verified` field. If there
     was none, have it append ` · verified vX.Y.Z` using the full
     `Checkout` version. Keep any private candidate suffix. Read back
     the line and lint the whole root again.

**Did the last check fail because `AGENTS.md` is too long?** Check the
retained first line in `WORKBENCH.md` or, for a legacy root without a
pointer or managed sibling, in `AGENTS.md`. Stop on a damaged pair and
review the original instructions with the owner. Keep the upkeep entry.
Ask the agent to recheck the completed steps and [size limit](standard.md#the-size-budget)
before proposing any moves.

## What else might Checkout say?

| What you see | What it tells you |
|---|---|
| `v0.4.0` alone | An exact local *annotated tag*, the kind the maintainer puts on a release commit. |
| `v0.5.0-rc.1` | First private *release candidate* for v0.5.0. The upgrade target is v0.5.0. |
| `v0.5.0-2-g1a2b3c4` | A *trial*, two commits past the tag. You may be between releases or missing a tag. |
| A name ending in `-dirty` | [Inspect local changes](#recover-from-local-changes-in-the-installed-copy) before updating. |
| A short commit hash | No matching tag was reachable. This can happen in a shallow clone. |
| `unknown` and a reason | Git couldn’t identify the checkout, for example in an archive. The target can still be available. |

A trial, dirty checkout or unknown version can’t establish a release.
Use the reported software minor for compatibility. Keep the version field.
Resolve missing lines or conflicts with the tag before continuing.

**Expected a different tag?** Keep private candidate tags local.
For a release on `main` from a trusted `origin`, [verify just that
release](#verify-the-release-on-main). Stop unless
the checks pass for the expected tag and commit. Stay on your
current checkout and rerun `./install --version` by itself. If you use
another remote or the result still surprises you, ask the owner before
recording anything.

Workbench ignores lightweight tags and tags outside the changelog’s
[release and candidate formats](CONTRIBUTING.md#writing-a-release-entry). [What the version check reads](scripts.md#version)

## Check

- **Did the installation work?**
  - Personal install · Run `~/.agents/context-workbench/install --check`.
  - Project install · From the top of the project, run
    `./.agents/context-workbench/install --project "$(pwd -P)" --check`
    with any original `--within` flags.
  - Expect **no output and exit status 0**. [Troubleshoot install messages](getting-started.md#install-messages).
- **Are the project files in order?**
  - Ask `workbench-check` to check one folder or several. For regular
    checks, [fill your private list and check coverage](getting-started.md#choose-a-private-list-of-known-roots).
  - Running it yourself? [Check one project](scripts.md#two-checks-you-can-run-now)
    or [audit several](scripts.md#context-audit-folder).
- **Is the guidance still right?**
  - Even a file edited today can name the wrong owner. Try “Use
    `workbench-check` to review the content of this project’s context
    files. Show me what needs attention. Leave the files unchanged.”
- **Did you change Codex’s instruction limit?**
  - The installer, lint and audit use 32 KiB in both modes. They don’t read
    your Codex settings. [Pass your limit in bytes](scripts.md#whats-the-size-budget)
    if it differs.
- **Do I need to upgrade a project?**
  - In the Workbench checkout run `./install --version` on its own.
    [Check the result against the project](#2-check-your-project).
  - A file audit can flag an upgrade even on exit 0. To record a release,
    [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).

## Update

> Update Workbench to the latest release.

**Still on v0.5?** Give the agent the [one-time guide](upgrade-v0.6.md)
with that request. From v0.6 on it can find the incoming procedure
itself. Use the ordinary installer in place. Keep existing settings.

Update once per *checkout*, the copy that supplies the Workbench scripts.
Already installed and checked the agreed version?
[Compare it with each project](#2-check-your-project).
Paused partway through? [Check where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).

1. **Find the copy you use.** Work in `~/.agents/context-workbench` or
   the project’s `.agents/context-workbench`, following any link to the
   actual folder. Check that `git rev-parse --show-toplevel` names that
   copy. Inspect `git branch -vv` and `git remote -v` locally. Stop on any
   unexpected folder, branch or remote. Check `git worktree list`.
   [If main has diverged](#if-main-has-diverged), preserve it.
2. **Protect local work.** Check `git status` for an operation in progress.
   Run `git status --porcelain --untracked-files=all`. Expect success
   with no output. Also run `git status --short --ignored`. Inspect
   ignored paths locally. [Save anything you need](#recover-from-local-changes-in-the-installed-copy)
   outside Git before switching. Stop on any error, unfinished operation,
   unsaved work or doubtful path.

### Choose a release

Confirm who owns the copy and which projects use it. Pause other users.
Record the starting branch or detached state, `git rev-parse HEAD`,
installation mode, settings and scope privately. Respect holds, pins
and trials. An exact release detached during setup can be ordinary.
If it is unclear why this copy is detached, ask before changing it.

- **A public release** · [Verify the release on main](#verify-the-release-on-main).
  Stay within the agreed minor for a patch. Keep the exact `commit`.
- **Every change on `main`, only if requested** · On `main` tracking the
  trusted `origin/main`, run `git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main`.
  Use `git rev-parse --verify refs/remotes/origin/main` to set `commit`.
  Get agreement on any new minor. A commit past a tag can support
  ordinary work but can’t verify a release.

**Read before switching.** From the trusted checkout read the incoming
procedure, including *Update the installation*, and the checklists.

```bash
git show "$commit:skills/workbench-maintain/SKILL.md"
git show "$commit:CHANGELOG.md"
```

Read linked steps the same way at `commit`. If a tool truncates a
file, read through the missing text before proceeding. For [v0.5 to v0.6](upgrade-v0.6.md)
complete the guide’s [pre-switch checks](upgrade-v0.6.md#before-the-switch),
including the [caller checklist](scripts.md#automated-audits).
If the marker is still in `AGENTS.md`, check access for the
[move to WORKBENCH.md](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
before switching. Stop on any failure, conflict or missing instruction.

**Switch once.** Recheck authority, the starting commit and local work.
Require `git merge-base --is-ancestor HEAD "$commit"` to succeed. If
already there, go straight to confirmation. Otherwise use the agreed route.

- On clean, unpinned `main` tracking `origin/main`, run
  `git merge --ff-only --no-overwrite-ignore "$commit"`.
- On a clean detached release with confirmed permission to update
  in place, use `git switch --detach --no-overwrite-ignore "$commit"`
  with Git 2.23 or later.
- For any other branch, a trial, a failed check or an unclear choice,
  stop and agree on a separate plan. Never reset the checkout.

### Verify the release on main

**For v0.6 and later**, start in the checkout you want to verify.
Never take the program from the release under review.
[Checking v0.5.0?](upgrade-v0.6.md#v050-recovery)

- **Updating?** Use the [owner’s trusted guide](upgrade-v0.6.md#verify-from-v05)
  on v0.5 or the [installed verifier](bin/verify-release.py) from v0.6 on.
- **Fresh clone or already on the release?** Reuse the installation
  owner’s confirmation of the tag and commit here if available. Otherwise
  use the absolute path to a separately trusted verifier in step 2,
  or copy just the command from the owner’s trusted guide.

1. Check the [installation, local work and authority](#update) first.
   Confirm the trusted origin independently. Inspect `git branch -vv`
   and `git config --get-all remote.origin.fetch` privately. Stop on
   unfamiliar mappings or upstreams. [An old fetch failed?](#check-old-fetch-settings)
2. With Git 2.20+ and Python 3.9.25+ run the chosen check. Use the
   agreed URL, even if the checkout reports another one. A mismatch stops
   the check. Replace `latest` with a minor such as `v0.6` for its newest
   patch or an exact tag for one specific release.

   ```bash
   python3 -IB bin/verify-release.py https://github.com/sathabbott/context-workbench.git latest
   ```

3. Expect exit 0 and `Verified` with the requested final release and
   full commit ID. Check any agreed ID. Use this ID for `commit` in
   [Choose a release](#choose-a-release). Never replace a tag. On
   missing or conflicting evidence, stop and ask the maintainer.

The check selects finals numerically, fetches main and the chosen
tag, and checks the advertised object, annotation, latest first-parent
[release notice](CONTRIBUTING.md#preparing-a-release-branch) for that
version and first changelog heading at the tagged merge. Git can
update local refs even on failure. The checkout stays put. A later
ordinary commit on main doesn’t change the release.

### Confirm the checkout

1. Compare `git rev-parse HEAD` with the full commit ID you selected.
   Repeat the clean status checks above. For v0.5 or later, confirm
   `templates/WORKBENCH.md` is a regular file here before running Workbench code.
2. Run `./install --version` by itself. For a release, `Checkout` must
   be the exact agreed tag. Check the [project upgrade target](#1-check-your-workbench)
   separately. Stop on any mismatch. If you see a commit where you
   expected a tag, [check for missing tags](#what-else-might-checkout-say).
   An older commit may predate the first tag.

### Preview each project

1. From v0.5 on check [path and list restrictions](CHANGELOG.md#optional-home-context)
   even if you skip home setup. Ask your agent to use the selected
   checkout’s `workbench-maintain` to [preview every affected project](scripts.md#preview-an-upgrade)
   **before the first refresh**. Keep the original scope and any custom size limit.
2. [Review the private preview](scripts.md#preview-an-upgrade). Check
   backups and stop if the inputs change. The installer cannot split
   [inline instructions](upgrade-v0.6.md#v050-recovery).
3. Need more room? Review the proposed moves, pointers, backups and sizes
   together. One approval covers the reorganization. Active rules and
   permissions stay in place. If you decline or there’s no safe fit, keep
   the originals and pause. The checkout may already have changed.
   [Check what’s installed and where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).

### Reinstall and check

Repeat the clean checkout checks. Recheck the approved files
against the backup plan. Use the same settings folders. If you changed
the [size limit](scripts.md#whats-the-size-budget), include `--budget-bytes N`
on the install step only. **Stop at the first error.**

- **Personal installation**
  - Confirm any [enabled home change](scripts.md#updating-home) first.
    Run `./install`, then `./install --check`. Keep the backup path private.
- **Project installation**
  - Will the refresh change tracked instructions or managed rules?
    [Review all planned changes](scripts.md#preview-an-upgrade) privately.
    If an edited block stops the refresh, [preserve the owner’s rules](upgrade-v0.6.md#review-the-project-rules).
    Add `--update-rules` only to the approved project install command.
    Leave it off preview and check. Without approval, stop and use a matching copy.
  - For each project, set `project` to its absolute path. Run
    `./install --project "$project"` and `./install --project "$project" --check`
    with the original `--within` flags on both.

Expect **no output and status 0** from each installation check.
Run `./install --version` separately and confirm the output again.
Open a fresh session before relying on
the new rules. [Carry your custom size limit into lint and audit](scripts.md#whats-the-size-budget).
[Compare each project with the installed version](#2-check-your-project).

If you used the prototype with `claude --plugin-dir`, start plain `claude`
and ask for `workbench-plan` or `workbench-handoff`.

### Recover from local changes in the installed copy

Run these commands **inside the Workbench checkout** you are updating.
Quote paths with spaces when you change folders, for example
`cd "$project/tools/Workbench copy"`. Check that `git rev-parse --show-toplevel`
names the Workbench checkout before going on.

```bash
git status --porcelain --untracked-files=all
git status --short --ignored
git diff
git diff --cached
```

Check untracked and ignored files separately. Save what you need privately
outside the checkout and check the copies.
[Keep personal rules and skills in your settings](make-it-yours.md).
Never stash private material or someone else’s work.

For your own remaining changes you can also keep a local Git backup.
It includes staged, unstaged and untracked files. It skips ignored files.
Run the stash command only if there’s work to save.

```bash
git stash push --include-untracked -m "Save local Workbench changes"
```

Stop on failure. Check `git stash list` for your new entry. Ask the owner
about local commits. A stash won’t move them. Resume only after you’ve
protected ignored files and this command succeeds silently.

```bash
git status --porcelain --untracked-files=all
```

### If main has diverged

If main has local commits, is ahead of the release or is in use in
another worktree, keep it. Don’t reset, rename or force a switch.
Check `git worktree list`. With the owner, agree on a new copy and
how to undo the selection. Keep local work, branches and reports.
A spare clone alone doesn’t change which copy your projects use.

- **Personal** · [Select the new copy](getting-started.md#a-personal-installation-at-another-path)
  only once the owner has arranged a free path.
- **Project** · Preserve the selected physical path or arrange
  [new placement](getting-started.md#a-new-clone-worktree-or-move)
  separately. The project link and private record must agree.

Use the [verified tag](#verify-the-release-on-main) and an unused
absolute path for `new_folder`. From the agreed trusted remote, run
`git clone --branch "$tag" https://github.com/sathabbott/context-workbench.git "$new_folder"`.
Check the new origin, clean state and exact commit against the verified
ID before running anything there. Read the incoming procedure and
complete pre-switch checks before changing the selection. Recheck
placement, then [confirm the checkout](#confirm-the-checkout) at the
installed path. Keep the original until verification passes.

### Check old fetch settings

**`couldn't find remote ref refs/heads/testers`** · Some clones kept
an extra fetch mapping after moving to main. Even a successful release
check can leave an ordinary fetch broken. Never fetch to diagnose this,
even with `--dry-run`.

1. In the trusted checkout, confirm the origin independently. Inspect
   `git branch -vv`, `git config --get-all remote.origin.fetch` and
   `git config --local --no-includes --get-all remote.origin.fetch`.
   From v0.6 run this read-only check with the agreed URL.

   ```bash
   python3 -IB bin/verify-release.py https://github.com/sathabbott/context-workbench.git --check-fetch
   ```

2. Only consider **one local** `+refs/heads/testers:refs/remotes/origin/testers`
   alongside one working main or wildcard mapping. Both lists must match.
   Leave main or wildcard alone. Stop on a failed check, duplicate,
   inherited, custom, conflicting or changing settings, or only testers.
   Confirm main tracks `origin/main`.
3. **Removing that mapping can leave a local testers branch without
   a usable upstream.** Pause if anyone still needs it. Get separate
   permission. Save the configuration, branch and upstream details,
   refs, work and reports privately. Recheck the inputs with one writer.
   Only if unchanged, run this once.

   ```bash
   git config --local --unset remote.origin.fetch '^[+]refs/heads/testers:refs/remotes/origin/testers$'
   ```

4. Require exit 0. Reread both lists. Compare with the saved copies.
   Only that one value should be gone. Check every branch, ref, upstream
   setting, other setting, report and local change before a separately
   authorized ordinary fetch. Stop on any discrepancy. Never prune or
   reassign branches as part of this repair.

### Check settings before a return

Get separate approval for the exact [return plan](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).
Stop if the earlier tools cannot support the recorded versions,
placement or [enabled home](scripts.md#home-checks).

1. **Before switching back**, back up files and settings privately.
   Verify the backups. Use the newer installer to undo only the
   incompatible wiring, [skill settings](scripts.md#personal-skill-settings)
   or [roots-list choices](scripts.md#the-list-of-known-roots) in the plan.
   [Project removal](#uninstall) clears personal skill choices.
2. **After returning to the agreed commit**, restore compatible files
   together. Preserve later edits. Run the older installer and its
   `--check` in the original mode and scope. Verify fresh startup
   before resuming.

## Uninstall

Your checkout, saved context, private list and list setting stay in place.
[If the installer reports an edited instruction block, stop and preserve the file](getting-started.md#install-messages).

- **One project**
  - In the selected Workbench checkout, set `project` to the project’s
    absolute path. Run `./install --project "$project" --uninstall`
    with the original scope flags.
  - Removal clears the project’s personal skill selection, generated
    skill links, source link if present and Git placement record.
    It removes a pair created only by the installer if it’s untracked
    and unchanged. Tracked or initialized instructions stay, including
    placement in a plain workspace.
  - Claude imports and Git ignore rules stay too. Check whether `@AGENTS.md`
    still has a file to read. [Review any further removal with the project owner](scripts.md#project-wiring).
- **Personal installation**
  - If you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, set them as you did
    at installation. Run `~/.agents/context-workbench/install --uninstall`.
  - It removes the skill links and personal pointer blocks it added,
    and an instruction file if nothing remains in it. Before removing
    the checkout yourself, check whether another project still uses it.
