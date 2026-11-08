---
status: active
topic: settled decisions for Context Workbench, with the reason for each
as-of: 2026-11-08
read-when: before changing the scope, the layers, the install shape, the tooling or the process
superseded-by: —
---

# Decisions

## Scope

- **The standard is the product.** The first release ships the context-file
  standard, cleaned up, with its scripts and templates. Skills built on it
  come next, small and in plain language. Why: the standard is what makes
  sessions pick up reliably; tools only help apply it.
- **Audience:** close collaborators first, many of them new to LLM tools;
  broader sharing later. Publishing the repository is not broad sharing.
- **Pre-release (0.x):** no compatibility promises. Why: the design is still
  settling, and nobody depends on it yet.

## Shared and personal layers

- **Shared layer:** the Workbench itself: rules, standard, templates,
  scripts, skill. It is installed from a clone. Nobody edits it locally;
  updates arrive with `git pull`.
- **Personal layer:** each person's own additions to their Claude Code and
  Codex instructions, and their own skills. Personal rules add to the shared
  ones and never quietly override them.
- A guide with a worked example shows where personal rules and skills go.
- Why: one person's habits stay out of everyone's instructions, and updates
  never collide with local edits.

## Install shape

- Clone the repository; one install script links the skill into the folders
  each tool reads, adds an import line to `~/.claude/CLAUDE.md`, and adds a
  marked block to `~/.codex/AGENTS.md` (Codex has no import). Uninstall
  removes only what install added. Updating is `git pull`.
- No version pins, journals, launchers or per-project versions. Why: each
  adds machinery to maintain and explain, for little gain at this size.
- Claude chat, Cowork and cloud sessions would need uploaded copies of
  skills: out of scope for now. A Claude Code plugin is optional, later.
- Check tool behaviour against the current documentation before building on
  it.

## Tooling

- Scripts need Python 3.11 or later, standard library only. The lint script
  is part of the kit.
- No hooks: agents run the lint right after each change, while they still
  know what the change meant.

## Process

- The repository follows its own standard from its first commit.
- How changes are made and decided: [CONTRIBUTING.md](../CONTRIBUTING.md).

## Open

- **A tracked repository as a context root.** Today's standard requires the
  root's `AGENTS.md` to name the root's absolute path, which can't be
  committed, and forbids roots that are Git checkouts or nest inside another
  root. This repository is both. The standard's rewrite settles it; until
  then, its `AGENTS.md` has no marker line.
