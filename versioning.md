# Workbench versions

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
and [update the selected installation](README.md#update).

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
    the agent [updates the selected installation](README.md#update)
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
     - Keep that checkout. Confirm the release with the installation owner
       or match its tag and full commit ID to the trusted remote and
       announcement. Ask the maintainer for missing details. Stop on a
       conflict with the release or changelog.
   - **Need a different checkout version?**
     - Follow [Update](README.md#update) through [Reinstall and check](README.md#reinstall-and-check).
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
     If the installation still needs refreshing, [reinstall and check](README.md#reinstall-and-check)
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
| A name ending in `-dirty` | [Inspect local changes](README.md#recover-from-local-changes-in-the-installed-copy) before updating. |
| A short commit hash | No matching tag was reachable. This can happen in a shallow clone. |
| `unknown` and a reason | Git couldn’t identify the checkout, for example in an archive. The target can still be available. |

A trial, dirty checkout or unknown version can’t establish a release.
A reliable target still tells you which minor applies. Keep the version field.
If the target is absent or conflicts with the tag, resolve that first.

**Expected a different tag?** For a public release, confirm the full
commit ID and tag with the maintainer. Keep private candidate tags local.
For a release on `main` from a trusted `origin`, [verify just that
release](tester-migration.md#verify-the-release-on-main). Stop unless
you see `Verified` with the expected tag and commit. Stay on your
current checkout and rerun `./install --version` by itself. If you use
another remote or the result still surprises you, ask the owner before
recording anything.

Workbench ignores lightweight tags and tags outside the changelog’s
[release and candidate formats](CONTRIBUTING.md#writing-a-release-entry). [What the version check reads](scripts.md#version)
