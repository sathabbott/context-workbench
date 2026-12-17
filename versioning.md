# Workbench versions

Can you keep working with the Workbench you have? Compare your
installation with the first line of the context root’s `WORKBENCH.md`. Here’s
what the three versions mean. One installation can serve several
context roots. Check verification separately for each one, including
[home](scripts.md#home-checks) if enabled.

- **Checkout**
  - The Workbench software you’re running.
- **Project upgrade target**
  - The latest minor upgrade in that checkout’s [changelog](CHANGELOG.md).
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

Your agent checks locally on first use in a session. For a project
installation, confirm placement before running this command. To check
for yourself, run it on its own in the Workbench checkout you use
for the project.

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

If the first line doesn’t give an exact release, [check the checkout
result](#what-else-might-checkout-say) before recording anything.

## 2. Check your project

Open `WORKBENCH.md` beside the project’s `context/` folder.
An older project may still have the marker in `AGENTS.md`. If a
pointer exists, stop on a missing file or competing marker. The *version
field* is the last part of line one, starting with `· verified`.
An older `· version` or `· change` records earlier upgrade steps only.

**No field on a new project yet?** Give your agent the `context root:`
and `to do: Fresh setup:` lines from this project’s successful setup.
If the upgrade target still matches, the agent verifies the release
after setup. Agree on recording it and whether to allow automatic patch
edits. If the target changed or the output is missing, [check the
upgrade steps](#3-upgrade-when-there-are-steps-to-do).

Your agent never requests project data, even a CSV header, before
or alongside a required placement or version check. If that check is
missing, pending, denied, failed or inconclusive, those reads stay
on hold. The agent can still help resolve the problem.

Compare patches only between two final releases. If either exact release
is a candidate, [compare candidate numbers before finals in that minor](skills/workbench-maintain/SKILL.md#verify-a-release).
A match needs no action. Stop if the checkout is earlier. With a later
checkout, continue independent work while the owner reviews the checklist
and approves verification. Keep candidate records private.

For example, suppose your project says `· verified v0.5.2`. Compare
the major and minor first. Compare patches when those match.

| You run | Project verified at v0.5.2 |
|---|---|
| None | The agent recommends installation. Continue ordinary work under the available project rules. |
| v0.4.2 | Stop project work. The agent explains and offers the required tool update. Keep the version field even if older tools reject it. |
| v0.5.0 | Keep working. The agent recommends an optional update. Choose this chat, a separate chat or keep your version. |
| v0.5.2 | Keep working. No further check is needed. |
| v0.5.3 | The agent verifies this patch automatically. No upgrade checklist. |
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
  - With permission to edit `WORKBENCH.md`, the agent can then advance the
    field to `· verified v0.5.3`. Shared files follow the usual review.
    A read-only task or failed check leaves the field in place.
    If you approve the edit later, the agent checks the version,
    installation and whole project again, even in the same chat.
    It rechecks the version just before writing.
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
| `· version v0.4.0` or another old `version` | Use the completed minor as the starting point. Recheck the steps before recording verification. |
| `· change 3` | Follow v0.4.0 and later minor checklists. Skip the baseline. |
| `· change 0` through `· change 2`, a version below v0.4, or no field without current setup evidence | Check the [baseline](CHANGELOG.md#baseline-for-older-or-unrecorded-projects), then each applicable minor. |
| Unknown major or change number, conflicting or damaged fields | Stop. Keep the line and resolve it with the owner. |

1. **Check the release and the space it needs.**
   - Select the release in [Update](README.md#update). Verify it
     against your trusted remote and the maintainer’s announcement.
     Resolve any tag and changelog conflict before use. If this upgrade
     splits instructions, start [the move procedure](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
     before switching.
   - Before any project edits, your agent
     [checks how much space each step will need](scripts.md#preview-an-upgrade)
     to refresh the rules, add guidance and record the release. If
     everything fits, no reorganization is needed.
   - If space is short, review the moves, destinations, replacement
     pointers, backup and sizes together. One approval covers those
     moves. Your rules and permissions stay in the instructions. If
     you decline or nothing fits safely, the agent leaves the files
     alone and pauses the upgrade. If the checkout already changed,
     the installed rules may still match the previous release.
     [Check where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses)
     before continuing.
2. **Update and check the installation.**
   - Keep the original mode and scope. Have collaborators update
     before sharing a new version field.
3. **Open a fresh chat in the project.** Ask

   > Use workbench-maintain to upgrade this project. Show me which
   > checklist steps apply, what you verified and where you recorded it.

4. **Check the result.**
   - Follow the [released checklists](CHANGELOG.md) oldest first.
     Look for completed steps in the upkeep log and the full verified
     release in `WORKBENCH.md`. Unfinished steps leave the previous line
     in place. [How the agent verifies a release](skills/workbench-maintain/SKILL.md#verify-a-release)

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
| `v0.4.0-2-g1a2b3c4` | Two commits after that tag. |
| A name ending in `-dirty` | [Inspect local changes](README.md#recover-from-local-changes-in-the-installed-copy) before updating. |
| A short commit hash | No matching tag was reachable. This can happen in a shallow clone. |
| An older tag plus commits | Git found the older tag. You may be between releases or missing a tag. |
| `unknown` and a reason | Git couldn’t identify the checkout, for example in an archive. The target can still be available. |

A trial, dirty checkout or unknown version can’t establish a release.
A reliable target still tells you which minor applies. Keep the version field.
If the target is absent or conflicts with the tag, resolve that first.

**Expected a different tag?** Check the release announcement and your
remote first. In the Workbench checkout, fetch the tags from the trusted
remote with `git fetch --tags` and rerun `./install --version`. If the
result still surprises you, check with the owner before recording verification.

Workbench ignores lightweight tags and tags outside the changelog’s
[release and candidate formats](CONTRIBUTING.md#writing-a-release-entry). [What the version check reads](scripts.md#version)
