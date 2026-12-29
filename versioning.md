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
  - The newest minor in that checkout’s [changelog](CHANGELOG.md),
    shown with patch zero.
- **Verified release**
  - The latest Workbench version verified for that context root.
    Its installation and project files passed structural checks then.
    Those checks can’t tell whether the project’s conclusions are right.

The `verified` field starts with v0.5. The versions below are examples.
Keep earlier records until you [upgrade the project](#3-upgrade-when-there-are-steps-to-do).
If you’re [moving from `testers` to `main`](tester-migration.md), switch
the checkout first.

Workbench follows [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).
Its public interface covers documented commands and options, documented
output and file formats, and documented skill workflows. During 0.x,
[a minor requires a project upgrade and a patch doesn’t](CONTRIBUTING.md#releases).

## 1. Check your Workbench

Your agent checks each root on first use in a session. To check for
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

Suppose you installed v0.5.3. In this example the *major* is 0, the
*minor* is 5 and the *patch* is 3. A patch adds no upgrade steps, so
the target stays at v0.5.0.

```text
Checkout: v0.5.3
Project upgrade target: v0.5.0
```

Already have a single line like `v0.3.x · change N`? That’s the older
v0.3 format. For a v0.5 project, stop project work, keep the marker
and [update the selected installation](#update).

Otherwise check for success and both lines. Resolve any error or missing
target before continuing. If `Checkout` doesn’t give an exact release,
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

Compare the major and minor in **Project upgrade target** with the
project’s record first. Ignore the older tag in a [trial](#what-else-might-checkout-say).

If those numbers match and the project has a `verified` field, look for
an exact release in `Checkout`.

- **Either one is a private release candidate**
  - [Order candidates by number, before all finals in that minor](skills/workbench-maintain/SKILL.md#verify-a-release).
    A match needs no action. Stop if your checkout is earlier. If it’s
    later, continue independent work while the owner reviews the
    checklist and approves verification. Keep candidate records private.
- **Both are final releases**
  - Compare patches numerically.

Suppose your project says `· verified v0.5.2`.

| You run | Project verified at v0.5.2 |
|---|---|
| Confirmed absent | The agent offers setup. Follow available rules, holds and known limits. A broken link or denied read is a reason to stop. |
| v0.4.2 | Stop project work. The agent explains and offers the required tool update. Keep the version field even if older tools reject it. |
| v0.5.0 | Keep working. The agent recommends an optional update. Choose this chat, a separate chat or keep your version. |
| v0.5.2 | Keep working. No further check is needed. |
| v0.5.3 | The agent starts verification automatically. Keep working while it checks the patch. No upgrade checklist. |
| v0.6.0 | The agent offers the owner the [required project upgrade](#3-upgrade-when-there-are-steps-to-do). Independent work can continue. |

- **What if I decline the patch?**
  - Your version is compatible. You can also keep working while you
    decide. The project’s record never moves backward. If you accept,
    the agent [updates the selected installation](#update)
    and checks it with its owner’s approval.
- **What changes after a successful check?**
  - The agent checks the installation and lints the entire project.
    If it needs confirmation that v0.5.3 is the release you installed,
    it asks before recording it. You can keep working.
  - The agent can record `· verified v0.5.3` if the project allows
    automatic patch edits and the task permits this edit, or if the
    owner approves the proposed change within the task’s scope. Use
    normal review on an authorized branch for tracked files. A failed
    check or read-only task leaves the field alone. After any wait,
    [repeat verification](skills/workbench-maintain/SKILL.md#verify-a-release),
    including the final version check just before writing.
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

Use this for a newer minor, an older project record or a setup whose
evidence is missing or out of date. Reuse steps you can confirm.

| Last field on line one | Where to start |
|---|---|
| `· verified v0.5.2` with a newer minor installed | Start with the next minor after v0.5. |
| `· version` at v0.4.0 or later | Start with the next minor after the one recorded. Recheck completed steps and guidance even if the minor is current. |
| `· change 3` | Follow v0.4.0 and later minor checklists. Skip the baseline. |
| `· change 0` through `· change 2`, a version below v0.4, or no field without current setup evidence | Check the [baseline](CHANGELOG.md#baseline-for-older-or-unrecorded-projects), then each applicable minor. |
| Unknown major or change number, conflicting or damaged fields | Stop. Keep the line and resolve it with the owner. |

1. **Choose the release once.**
   - **Already using the agreed release?**
     - Keep that checkout. Reuse the installation owner’s confirmation
       or [check the public release](tester-migration.md#verify-the-release-on-main).
       Stop on a conflict with the release or changelog.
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
   - An approved project refresh can split the files. A personal install
     updates personal settings, so the project edit is separate.
     Have collaborators update before sharing a new field.
4. **Open a fresh chat in the project.** Give it the release and check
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
| `v0.4.0-2-g1a2b3c4` | A *trial*, two commits past the tag. You may be between releases or missing a tag. Use the target for the minor. |
| A name ending in `-dirty` | [Inspect local changes](#recover-from-local-changes-in-the-installed-copy) before updating. |
| A short commit hash | No matching tag was reachable. This can happen in a shallow clone. |
| `unknown` and a reason | Git couldn’t identify the checkout, for example in an archive. The target can still be available. |

A trial, dirty checkout or unknown version can’t establish a release.
A reliable target still tells you which minor applies. Keep the version field.
If the target is absent or conflicts with the tag, resolve that first.

**Expected a different tag?** Keep private candidate tags local.
For a release on `main` from a trusted `origin`, [verify just that
release](tester-migration.md#verify-the-release-on-main). Stop unless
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
    [Compare both lines with the project’s verified release](#2-check-your-project).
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
   unexpected folder, branch or remote. On `testers`?
   [Follow the tester migration](tester-migration.md) instead.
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

- **A public release** · [Verify the release on main](tester-migration.md#verify-the-release-on-main).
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

Read linked steps the same way at `commit`. For [v0.5 to v0.6](upgrade-v0.6.md)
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
2. For a split, get the owner’s approval for the exact move and verify
   backups before any refresh. Pause if the inputs changed. The project
   installer makes the approved split. With a personal installation,
   [move the project instructions separately](skills/workbench-maintain/SKILL.md#move-to-workbenchmd).
3. Need more room? Review the proposed moves, pointers, backups and sizes
   together. One approval covers the reorganization. Active rules and
   permissions stay in place. If you decline or there’s no safe fit, keep
   the originals and pause. The checkout may already have changed.
   [Check what’s installed and where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).

### Reinstall and check

Repeat the clean checkout checks. For a split, recheck the approved files
against the backup plan. Use the same settings folders. If you changed
the [size limit](scripts.md#whats-the-size-budget), include `--budget-bytes N`
on the install step only. **Stop at the first error.**

- **Personal installation**
  - Confirm any [enabled home change](scripts.md#updating-home) first.
    Run `./install`, then `./install --check`. Keep the backup path private.
- **Project installation**
  - Will the refresh change the instruction pair when either file is
    tracked, replace managed rules or convert the old inline layout?
    [Review the change first](getting-started.md#install-messages).
    Use the [private diff](scripts.md#preview-an-upgrade) to check
    `WORKBENCH.md` for local edits the refresh would erase.
    For inline rules, compare the old block in `AGENTS.md` yourself.
    The new file shows only additions.
    Add `--update-rules` only to the approved project install command.
    Leave it off preview and check. Without approval, stop and use a matching copy.
  - For each project, set `project` to its absolute path. Run
    `./install --project "$project"` and `./install --project "$project" --check`
    with the original `--within` flags on both.

Expect **no output and status 0** from each installation check.
Run `./install --version` separately and confirm both lines again.
For a split, [finish the move and check the result](skills/workbench-maintain/SKILL.md#move-to-workbenchmd),
including fresh client checks. Open a fresh session before relying on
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
