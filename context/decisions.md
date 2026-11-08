---
status: active
topic: settled decisions for Context Workbench, and the questions still open
as-of: 2026-11-08
read-when: before changing the scope, the layers, the install shape, the tooling or the process
superseded-by: —
---

# Decisions

## Scope

- **The standard is the product.** The first release ships the context-file
  standard, cleaned up, with its scripts, its templates and its own skill
  (`context-files`). Further skills come in the next milestone, small and in
  plain language.
- **Audience:** close collaborators first (scientists, many of them new to
  LLM tools); broader sharing later. Publishing the repository is not broad
  sharing.
- **Pre-release (0.x):** no compatibility promises.

## Shared and personal layers

- **Shared layer:** the Workbench itself: rules, standard, templates,
  scripts, skill. It will be installed from a clone. Nobody edits it locally;
  updates arrive with `git pull`.
- **Personal layer:** each person's own additions to their Claude Code and
  Codex instructions, and their own skills. Personal rules add to the shared
  ones and never quietly override them.
- A guide with a worked example will show where personal rules and skills go.

## Install shape

- Clone the repository. One small install script symlinks the skill into the
  folders Claude Code and Codex read skills from, adds an import line to
  `~/.claude/CLAUDE.md`, and adds a marked block to `~/.codex/AGENTS.md` that
  is kept in sync with the shared rules (Codex has no import). Uninstall
  removes only what install added. Updating is `git pull` (for Codex, see
  *Open*).
- No version pinning, install records, separate launcher program or
  per-project versions.
- Claude chat, Cowork and cloud sessions would need uploaded copies of
  skills: out of scope for now. A Claude Code plugin is optional, later.
- Check tool behaviour against the current documentation before building on
  it.

## Tooling

- Scripts need Python 3.11 or later and use only the standard library. The
  lint script is part of the kit.

## Process

- The repository follows its own standard from its first commit, apart from
  the context-root question below.
- How changes are made and decided: [CONTRIBUTING.md](../CONTRIBUTING.md).

## Open

- **A repository as its own context root.** The current standard expects a
  root's `AGENTS.md` to start with a `Context root:` line naming the root's
  absolute path. That path differs on every machine and is private, so it
  can't go in a tracked file. The standard also says a root is never a Git
  checkout and roots don't nest, yet a clone of this repository is a
  checkout and may sit inside someone's own root. The standard's rewrite
  will settle this. Until then this repository's `AGENTS.md` has no
  `Context root:` line, and a whole-repository lint reports that one
  problem, which is expected.
- **Re-syncing the Codex block.** `git pull` updates what Claude Code
  imports, but the Codex block is a copy. How it is refreshed after an update
  will be decided when the install script is written.
