---
status: active
topic: upkeep log for this repository's own context root, newest last
as-of: 2026-12-30 · America/Chicago · current work in the repository
read-when: before upgrading, moving or retiring this repository's context files; append an entry after each upkeep change
superseded-by: —
---

# Upkeep log: this repository's context root

Every upkeep change appends an entry at the end: the date, what changed and
what didn't apply. When this file nears the size budget, its oldest entries
move to `context/old/upkeep-log-<YYYY-MM>.md` (with a header and an index
row).

## 2026-11-19 · America/Chicago · project upkeep

The maintainer updated the installation and verified `install --check`.
The repository had no references to the retired plugin, no repeated planning
or readiness rules and no pending transfer. Repository lint passed, and
its then-current adoption was recorded as `change 3`.

## 2026-12-10 · America/Chicago · v0.4.0 upgrade steps

1. **Software:** Versioning work was checked directly in a disposable
   checkout. The v0.4.0 tag and publication are pending.
2. **Placement and collaborators:** Checked the repository-relative root.
   The published branch still has its earlier marker. The migration guide
   tells users to update their tools first and keep the new marker.
   Publication of that guide is pending.
3. **Baseline:** Already covered by the November 19 upkeep.
4. **Wiring:** No separate Workbench installation belongs to this checkout.
5. **Adoption:** Repository lint passed with the v0.4.0 marker in the
   versioning worktree. Rerun this check on the release candidate.

## 2026-12-11 · America/Chicago · v0.4.0 repository check

- The first line keeps the repository-relative root and adopted version
  `v0.4.0`. The November 19 entry above was condensed when the versioned
  checklist replaced the earlier procedure.
- Checked the repository with its own `bin/context-lint`. It exited 0
  without output. The adopted version records completed upgrade steps.
  Publication needs approval of this revision and separate approval to push
  the annotated tag. Verify both refs before following the tester guide.

## 2026-12-14 · America/Chicago · Python and size checks

- [OpenAI’s AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
  reports 32 KiB for `project_doc_max_bytes`. The default for lint and
  audit matches it. Both accept `--budget-bytes` for a custom limit.
- Updated the Python requirement and the [tooling decisions](../context/decisions.md#tooling).
  The project upgrade target remains v0.4.0.
- Added [local preview and publication instructions](../CONTRIBUTING.md#preview-the-guides).
  Checked the site locally. No deployment was run.
- Prepared the [v0.4.1 patch entry](../CHANGELOG.md#v041-2026-12-14).
  The repository keeps its adopted version v0.4.0.

## 2026-12-14 · America/Chicago · project installation checks

- Moved the [original acceptance checks](../context/project-install-checks.md)
  out of the [installation proposal](../context/project-install-proposal.md#evidence-required-before-release).
  The proposal keeps the original heading and links to the checks.
- Updated the [current state](../context/state.md#now) after publication
  of the reader guides. The project upgrade target stays at v0.4.0.

## 2026-12-14 · America/Chicago · v0.4.2 release checks

- Checked [OpenAI’s AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
  The default for `project_doc_max_bytes` is 32 KiB (32,768 bytes).
  It matches `DEFAULT_BUDGET` in [workbench_scope.py](../bin/workbench_scope.py).
- The [v0.4.2 patch](../CHANGELOG.md#v042-2026-12-14) requires no project
  changes. This repository keeps its v0.4.0 marker.

## 2026-12-15 · America/Chicago · v0.5 verification candidate

- Updated the version guide and [decision](../context/decisions.md)
  to distinguish verification from an upgrade. Preserved the first line
  of this repository’s `AGENTS.md`. The draft checklist leaves the
  released upgrade target at v0.4.0.

## 2026-12-16 · America/Chicago · Separate Workbench instructions

- Updated the [install decision](../context/decisions.md#install-shape),
  templates, guides and draft migration together. Existing user text
  stays in the instruction files. The repository retains its legacy
  marker until the project upgrade. The target remains v0.4.0.

## 2026-12-17 · America/Chicago · v0.5.0 release context review

- Moved [completed milestones and checks](../context/old/milestones.md)
  to indexed history and checked the preserved text and links.
- Updated [current state](../context/state.md#now) and the
  [installation summary](../context/decisions.md#install-shape).
  The repository still has its v0.4.0 version record.
- Checked the default for `project_doc_max_bytes` in
  [OpenAI's AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
  It remains 32 KiB (32,768 bytes), matching
  `DEFAULT_BUDGET` in [workbench_scope.py](../bin/workbench_scope.py).

## 2026-12-22 · America/Chicago · Repository instructions for v0.5

- Applied the [v0.5 checklist](../CHANGELOG.md#upgrade-to-v05) to this
  repository. [AGENTS.md](../AGENTS.md) keeps the project rules and
  points to [WORKBENCH.md](../WORKBENCH.md) for the version checks.
- Replaced `version v0.4.0` with `verified v0.5.0` and moved the marker
  to `WORKBENCH.md`.
- On December 17, 2026, the installer check on the exact v0.5.0 release,
  repository lint and fresh Codex and Claude Code startup checks passed.
- Kept `Context root: .` so the same files work in other clones.
  The Claude import and installation mode are unchanged.

## 2026-12-30 · America/Chicago · Tester program retired

- Replaced the migration task with [release verification](../versioning.md#verify-the-release-on-main)
  and [fetch recovery](../versioning.md#check-old-fetch-settings).
  The [v0.5.0 procedure](https://github.com/sathabbott/context-workbench/blob/v0.5.0/tester-migration.md)
  preserves the old steps. Keep the branch available for existing clones.
  No change to this repository’s verified release.

## 2026-12-30 · America/Chicago · Current work

- Marked the [branch restriction](../context/state.md#now) as a standalone
  hold so it remains visible after retirement. Preserved the recovery
  link, approval rules and `verified v0.5.0`. Release verification is separate.
- Made the maintainer’s release decision explicit in that hold.
  Kept the separate tag requirement and checked the recovery link.
