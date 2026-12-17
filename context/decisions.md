---
status: active
topic: settled decisions for Context Workbench, and the questions still open
as-of: 2026-12-17 · America/Chicago · installed modes and shared instructions
read-when: before changing the scope, the layers, the install shape, the tooling or the process
superseded-by: —
---

# Decisions

## Scope

- **The standard is the product.** The first release ships the context-file
  standard, cleaned up, with its scripts, its templates and its skills,
  small and in plain language.
- **Audience:** close collaborators first (scientists, many of them new to
  LLM tools); broader sharing later. Publishing the repository is not broad
  sharing.
- **Pre-release (0.x):** no compatibility promises.

## Skills

- Small separate skills with a `workbench-` prefix, each for one kind of
  request, so each description picks it for the right requests and none
  collides with a user's own skills. Each procedure lives in one skill.
- The first skill, `context-files`, retired once `workbench-setup`,
  `workbench-check` and `workbench-maintain` covered all of it; install
  removes its links on the next update.

## Shared and personal layers

- **Shared layer:** the Workbench itself: rules, standard, templates,
  scripts, skills. Install it from a checkout and use the
  [update procedure](../README.md#update) to change versions.
- **Personal layer:** each person's own additions to their Claude Code and
  Codex instructions, and their own skills. Personal rules add to the shared
  ones. Where the standard offers a choice, the user can set a personal
  default, such as a time zone or requiring decisions directly from them.
- [Make it yours](../make-it-yours.md) shows where personal rules and
  skills go, with worked examples.

## Install shape

- [Personal installation](../scripts.md#personal-wiring) links skills
  into the tools' personal skill folders and gives both clients a pointer to
  `templates/WORKBENCH.md`. Select the installation from the project
  instructions before reading the home template.
- [Project installation](../scripts.md#project-wiring) wires one project
  from a checkout inside the project or at a chosen path. It uses project
  skills by default. The [installation design](project-install-proposal.md)
  covers when users can opt into personal skill lookup.
- Keep the project marker, version guidance and any project installation
  rules together in `WORKBENCH.md`. Keep user rules and the short
  separate-read pointer in `AGENTS.md`. Preserve existing user text. The
  separate read leaves room for project instructions. Confirm access,
  placement, the instruction chain and ordinary work before recording
  verification.
- Both modes support `--check` and `--uninstall`. After updating, rerun
  the installer in the same mode and run its check.
- No separate launcher or per-project checkout pinning.
- [Workbench versions](../versioning.md) distinguishes the selected checkout,
  the minor upgrade target and the project's latest verified release.
  Record a full release only after its checks pass. Earlier version fields
  show completed upgrades and remain in place until migration.
- Install changes no tool settings or permissions: whether a tool asks
  before running the scripts or reading the installed files is up to its
  own settings.
- Claude chat, Cowork and cloud sessions would need uploaded copies of
  skills: out of scope for now. The Claude Code plugin prototype was
  retired in [Milestone 3](state.md#milestones).
- Check tool behaviour against the current documentation before building on
  it.

## Tooling

- Workbench scripts need Python 3.9.25 or later and use only the standard
  library. This lets both installation modes run on older shared systems.
- Lint and audit use a fixed [size budget](../standard.md#the-size-budget)
  in both modes. Reading Codex’s `config.toml` could miss other sources
  of the limit. Python 3.9 and 3.10 would also need a separate TOML parser.
  The standard library added [`tomllib`](https://docs.python.org/3/library/tomllib.html)
  in Python 3.11.
  Use `--budget-bytes` for a different limit. Recheck the documented
  default [at each release](../CONTRIBUTING.md#releases).
- The [guide site](../CONTRIBUTING.md#preview-the-guides) builds from the
  Markdown people read in the repository. Its build tools stay separate
  from both Workbench installations.

## Repository roots

- A Git repository may be its own context root, with tracked, shareable
  context. After migration its `WORKBENCH.md` starts with `Context root: .`, because the
  absolute path is private and differs on every clone; it has no `notes/`.
  It may sit inside someone's workspace root; each file belongs to the
  nearest root, and the workspace's rules, prohibitions and privacy still
  apply there (agents read the workspace's `AGENTS.md` too). This repository
  is one.

## Process

- The repository follows its own standard.
- How changes are made and decided: [CONTRIBUTING.md](../CONTRIBUTING.md).
- The [changelog](../CHANGELOG.md) keeps project upgrade instructions under
  their release. Earlier release history stays in Git.

## Open

None at the moment.
