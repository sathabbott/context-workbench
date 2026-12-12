# Workbench versions

Do you need to change anything in your project? Compare **Project upgrade
target** with the version on the first line of the project’s `AGENTS.md`.

- *Checkout* identifies the Workbench software you’re running.
- *Project upgrade target* is the version whose upgrade steps apply.
- *Adopted version* is the version whose steps the project has completed.

If you’re [moving from `testers` to `main`](tester-migration.md), switch
the checkout first.

## 1. Check your Workbench

In the Workbench checkout you use for this project, run this command on
its own, even for a project installation.

```bash
./install --version
```

At the clean, tagged v0.4.0 release you’ll see both lines agree.

```text
Checkout: v0.4.0
Project upgrade target: v0.4.0
```

**What if they differ?** Suppose you pulled two commits after v0.4.0
and neither changed the upgrade steps. `Checkout` might say
`v0.4.0-2-g1a2b3c4`. The [changelog](CHANGELOG.md) still gives you
`v0.4.0` as the **Project upgrade target**. Use that second line below.
[Other checkout results](#what-else-might-checkout-say)

## 2. Check your project

Open `AGENTS.md` in the folder containing the project’s
`context/README.md`. Look at the **last field on the first line**.
In `v0.4.0`, the major version is 0, the minor is 4 and the patch is 0.

| Last field | What to do for target v0.4.0 |
|---|---|
| `· version v0.4.0` or another v0.4 patch | Stop here. Leave the first line and the upkeep log alone. |
| `· change 3` | Follow the v0.4.0 checklist. Skip the baseline. |
| `· change 0` through `· change 2`, a version below v0.4, or nothing recorded | Check the [baseline](CHANGELOG.md#baseline-for-older-or-unrecorded-projects) and the v0.4.0 checklist. Reuse the steps you’ve verified. |
| A newer major or minor, an unknown legacy number or a damaged or repeated field | Stop. Preserve the line and check with the owner. If the project is ahead, update your checkout first. |

A patch asks nothing new of projects. For example, installing v0.4.1
would leave a project that adopted v0.4.0 at v0.4.0. The numbered
`change` fields come from v0.3.x and earlier.

## 3. Upgrade when there are steps to do

1. **If you share the project, tell collaborators to update first.**
   The v0.3.0 tools can find the project and lint it. Their audit
   reports the new version as unrecorded, and their setup tool can
   suggest removing it. Keep the version and update the tools.
2. **Check the checkout you intend to use.** [Update it](README.md#update)
   if needed and check both version lines again. Verify an exact tag
   against your trusted remote and the release announcement. If the
   checkout is unverified, confirm the local target with the owner
   before adopting it. A tag and changelog conflict must be resolved first.
3. **Open a fresh chat in the project.** Ask

   > Use workbench-maintain to upgrade this project. Show me which
   > checklist steps apply, what you verified and where you recorded it.

   Follow the [upgrade checklist](CHANGELOG.md#upgrade-an-existing-project).
   Look for the completed checks in the upkeep log and the adopted
   version on the first line of `AGENTS.md`. Unfinished steps leave the
   earlier line in place. [How the agent checks and records the change](skills/workbench-maintain/SKILL.md#upgrade-a-project)

**Did the last check fail because `AGENTS.md` is too long?** Replacing
` · change 3` with ` · version v0.4.0` takes six more bytes. A file that
just fit can go over the [size limit](standard.md#the-size-budget).
Check which first line is there now. Keep the upkeep entry. With the
owner, shorten the file without losing rules or permissions. Ask the
agent to retry the upgrade and verify the steps already recorded.

## What else might Checkout say?

| What you see | What it tells you |
|---|---|
| `v0.4.0` alone | An exact local *annotated tag*, the kind the maintainer puts on a release commit. |
| `v0.4.0-2-g1a2b3c4` | Two commits after that tag. |
| A name ending in `-dirty` | [Inspect local changes](README.md#recover-from-local-changes-in-the-installed-copy) before updating. |
| A short commit hash | No matching tag was reachable. This can happen in a shallow clone. |
| An older tag plus commits | Git found the older tag. You may be between releases or missing a tag. |
| `unknown` and a reason | Git couldn’t identify the checkout, for example in an archive. The target can still be available. |

**Expected a different tag?** Check the release announcement and your
remote first. In the Workbench checkout, fetch the tags from the trusted
remote with `git fetch --tags` and rerun `./install --version`. If the
result still surprises you, check with the owner before recording adoption.

Workbench ignores lightweight tags and tags outside the changelog’s
three-number format. [What the version check reads](scripts.md#version)
