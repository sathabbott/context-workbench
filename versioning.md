# Workbench versions

Use this guide to find which Context Workbench you ran and whether a project
has an upgrade to do. The *checkout release* identifies the Workbench
software. A project's *adopted version* tells you which upgrade steps
its owner completed. For example, after installing v0.4.1, a project that already adopted
v0.4.0 keeps v0.4.0 on file.

## 1. Check your Workbench

In the Workbench checkout, run:

```bash
./install --version
```

At the v0.4.0 release this reports:

```text
Checkout: v0.4.0
Project upgrade target: v0.4.0
```

The first line comes from Git. An *annotated tag* is the label the maintainer
puts on a release commit. Workbench skips names that do not match the
changelog's three-number format and ignores lightweight tags. A commit
after a valid annotated tag can show a description such
as `v0.4.0-2-g1a2b3c4`. Local edits add `-dirty`. A shallow clone may show
only a commit hash. An archive or a failed Git check reports an unknown
checkout release and its reason. An exact local release tag appears as
`Checkout: vMAJOR.MINOR.PATCH` with nothing after the three numbers. Use
your trusted Workbench remote and the release announcement to confirm the
published release.

The second line comes from the checkout's changelog. The middle number is
the *minor version*. A new minor has required actions for existing
projects. The last number is the *patch*. Patches keep the same project
upgrade target.

## 2. Check your project

Open the first line of your context root's `AGENTS.md`. Look at its last
field. Compare the adopted version with **Project upgrade target**. Between
releases, `Checkout:` can still describe a commit after v0.3.0 while the
upgrade target is already v0.4.0.

| Last field | What to do for target v0.4.0 |
|---|---|
| `· version v0.4.0` or another v0.4 patch | Nothing. The major and minor match. |
| `· change 3` | Complete just the v0.4.0 upgrade steps. |
| `· change 0` through `· change 2`, a version below v0.4, or no recorded version | Check the baseline too. Reuse the steps you've already verified. |
| A newer major or minor, an unknown legacy number or a damaged or repeated field | Stop. Keep the line intact and check with the project owner. |

The numbered fields come from v0.3.x and earlier. If the project is ahead
of your Workbench, update your checkout before you try to upgrade it.

## 3. Upgrade when there are steps to do

Update the Workbench in [your installation mode](README.md#update), open a
fresh session and ask it to use `workbench-maintain` to upgrade the project.
It follows the [changelog checklist](CHANGELOG.md). If the checkout release
is unverified, confirm whether you mean to adopt the local target before
recording the adopted version. If the installer says the checkout tag conflicts
with the newest changelog entry, resolve that conflict before continuing.

Tell collaborators to update their copies before changing a shared project's
adopted version. The shipped v0.3.0 tools can find the project and lint its files.
Their audit reports the new version as unrecorded. Their init can suggest
removing it. Keep the newer version and update the checkout first.

[Testers switching to main](tester-migration.md) have an extra checkout step.
