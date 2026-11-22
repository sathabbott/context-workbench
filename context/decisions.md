---
status: active
topic: settled decisions for Context Workbench, and the questions still open
as-of: 2026-11-22 · America/Chicago · version tags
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
  scripts, skills. It will be installed from a clone. Nobody edits it locally;
  updates arrive with `git pull`.
- **Personal layer:** each person's own additions to their Claude Code and
  Codex instructions, and their own skills. Personal rules add to the shared
  ones. Where the standard offers a choice, the user can set a personal
  default, such as a time zone or requiring decisions directly from them.
- [Make it yours](../make-it-yours.md) shows where personal rules and
  skills go, with worked examples.

## Install shape

- Clone the repository. One small install script symlinks the skills into the
  folders Claude Code and Codex read skills from, adds an import line to
  `~/.claude/CLAUDE.md`, and adds a marked block to `~/.codex/AGENTS.md` that
  is kept in sync with the shared rules (Codex has no import). Uninstall
  removes only what install added. Updating is `git pull`, then running
  install again, which refreshes the Codex block (Codex has no import);
  `install --check` reports a block that is out of date.
- No version pinning, install records, separate launcher program or
  per-project versions.
- A version is a Git tag tied to the numbered changes. It names what
  someone ran and promises nothing ([Releases](../CONTRIBUTING.md#releases)).
- Install changes no tool settings or permissions: whether a tool asks
  before running the scripts or reading the installed files is up to its
  own settings.
- Claude chat, Cowork and cloud sessions would need uploaded copies of
  skills: out of scope for now. A Claude Code plugin is optional, later.
- Check tool behaviour against the current documentation before building on
  it.

## Tooling

- Scripts need Python 3.11 or later and use only the standard library. The
  lint script is part of the kit.

## Repository roots

- A Git repository may be its own context root, with tracked, shareable
  context. Its `AGENTS.md` starts with `Context root: .`, because the
  absolute path is private and differs on every clone; it has no `notes/`.
  It may sit inside someone's workspace root; each file belongs to the
  nearest root, and the workspace's rules, prohibitions and privacy still
  apply there (agents read the workspace's `AGENTS.md` too). This repository
  is one.

## Process

- The repository follows its own standard.
- How changes are made and decided: [CONTRIBUTING.md](../CONTRIBUTING.md).
- The CHANGELOG lists the newest entry first and ends at a baseline, change
  3, which lists everything a project must do to record it. History from
  before the first outside user stays in Git.

## Open

None at the moment.
