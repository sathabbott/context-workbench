---
status: active
topic: where Context Workbench stands and what comes next
as-of: 2026-12-22 · America/Chicago · repository instructions for v0.5
read-when: first, at the start of work in this repository
superseded-by: —
---

# Context Workbench: state

## Now

- **Releases.** [v0.5.0](../CHANGELOG.md#v050-2026-12-17) introduced the
  [v0.5 upgrade checklist](../CHANGELOG.md#upgrade-to-v05). Check the
  [published tags](https://github.com/sathabbott/context-workbench/tags)
  for the latest release.
- **This repository.** [AGENTS.md](../AGENTS.md) holds the project rules.
  [WORKBENCH.md](../WORKBENCH.md) holds the repository-relative root,
  version checks and verified release. Review changes to the pair
  [on a task branch](../CONTRIBUTING.md#making-a-change).
- **Reader guides.** The [published guides](https://sathabbott.github.io/context-workbench/)
  update automatically after matching changes reach `main` and the
  site build passes. [Preview changes locally](../CONTRIBUTING.md#preview-the-guides).
- **Tester migration.** Keep the `testers` branch available while testers
  [verify the tag and switch to main](../tester-migration.md).
- **Future releases.** Verify the release tree and checks before merging.
  Verify the approved commit on `main` before tagging. Each
  [tag push](../CONTRIBUTING.md#public-tags) needs separate approval.

## Milestones

[Completed milestones and checks through v0.4.2](old/milestones.md) cover
the original standard, tutorial runs, handoffs and project installation.
