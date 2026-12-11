# Workbench versions

Use this guide to find which Context Workbench you ran and whether a project
has an upgrade to do. The *checkout release* identifies the Workbench
software. A project's *adoption marker* records the upgrade steps its owner
finished. For example, after installing v0.4.1, a project that already adopted
v0.4.0 can keep using that marker.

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

Open the first line of your context root's `AGENTS.md`. A project that
adopted v0.4.0 ends that line with ` · version v0.4.0`. The checkout and
project are up to date with each other when their major and minor numbers
match. An older ` · change N` is the marker used by v0.3.0.

## 3. Upgrade when there are steps to do

Update the Workbench in [your installation mode](README.md#update), open a
fresh session and ask it to use `workbench-maintain` to upgrade the project.
It follows the [changelog checklist](CHANGELOG.md). If the checkout release
is unverified, confirm whether you mean to adopt the local target before
changing the marker. If the installer says the checkout tag conflicts
with the newest changelog entry, resolve that conflict before continuing.

Tell collaborators to update their copies before changing a shared project
marker. The shipped v0.3.0 tools can find the project and lint its files.
Their audit reports the new marker as unrecorded. Their init can suggest
removing it. Keep the newer marker and update the checkout first.

[Testers switching to main](tester-migration.md) have an extra checkout step.
