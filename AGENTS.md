## Context Workbench

Read and follow [WORKBENCH.md](WORKBENCH.md) in a separate tool call.
Wait for the full result before requesting any task data. Never combine
these reads or run them in parallel. If you cannot read the file, stop
and report it. After compaction, read it again before continuing.

# Context Workbench: instructions for agents

This repository is Context Workbench: a small standard for keeping a
project's context in files that Claude Code and Codex both read, with the
scripts, templates and skills that support it. The project follows its own standard.

## Finding context

- `context/state.md`: where the work stands and what comes next. First stop.
- `context/README.md` indexes the context files. Read a file's 7-line header
  before its body, then only the sections you need.
- `CONTRIBUTING.md`: how changes are made, reviewed and decided.

## What is where

| Path | What |
|---|---|
| `getting-started.md` | For newcomers: install walkthrough, first project, daily routine. |
| `example/` | The three practice files for `use-it.md`. |
| `tutorial/` | Short exercises across chats, using the files in `example/`. |
| `chat-planning.md` | Choose chat roles, return findings and close an assignment. |
| `models-and-efforts.md` | Starting model and effort by plan, the four presets, settings by chat role, your own preset. |
| `standard.md` | The standard: the reference for people and agents. |
| `WORKBENCH.md` | This repository's root, version checks and verified release. |
| `templates/WORKBENCH.md` | Shared Workbench rules. `rules.md` keeps the old Claude import working. |
| `project-rules.md` | The extra rules `./install --project` adds to a project's `WORKBENCH.md`. |
| `make-it-yours.md` | Where personal rules and skills go, with worked examples. |
| `scripts.md` | What each script does, exactly. |
| `install` | Install, check and uninstall the Workbench's wiring, for a person or inside one project. |
| `bin/` | `context-root`, `context-init`, `context-status`, `context-lint`, `context-audit`, `verify-release.py`. |
| `skills/` | The skills install links into both tools: `workbench-setup`, `workbench-plan`, `workbench-roles`, `workbench-handoff`, `workbench-refresh`, `workbench-check`, `workbench-maintain`, `workbench-help`. |
| `templates/` | Templates the scripts and the skills fill in. |
| `tests/run-tests` | The test suite. |
| `website/`, `.github/workflows/pages.yml` | [Build and preview the reader guides](CONTRIBUTING.md#preview-the-guides) from their Markdown. |
| `.github/workflows/tests.yml` | Runs [tests and lint](CONTRIBUTING.md#which-checks-do-i-need) on Linux and macOS for pull requests and pushes to `main` and `dev`. Check each branch’s copy. |
| `versioning.md` | Compare the verified release, installed checkout and project upgrade target. |
| `upgrade-v0.6.md` | One-time guide and trusted release check for v0.5 installations. |
| `CHANGELOG.md` | Release notes and project upgrade steps, newest first, down to the baseline. |
| `context/`, `logs/` | This repository's own context and session logs. |

## Rules

- Pre-release (0.x): no compatibility promises. Anything may be rewritten.
- For new work, [start a task branch](CONTRIBUTING.md#making-a-change)
  from `main` or `dev` and open a pull request against the same branch.
  Both require independent review, passing checks and maintainer approval
  before merging. Changes to the standard's rules or behaviour start
  as a proposal.
- After each update to `main`, the maintainer [syncs `dev`](CONTRIBUTING.md#keeping-dev-current).
  Clean merges of reviewed changes with passing checks and no edits
  have standing approval. Skip the extra pull request and review.
  On conflict, stop and ask the maintainer before resolving it. Get
  approval for the resolution. Always check the combined files locally
  and verify the resulting files and tests on `dev`.
- After verifying a merge into `dev`, follow the
  [issue closing steps](CONTRIBUTING.md#closing-issues-on-dev) for each issue it fully resolves.
- Workbench scripts need Python 3.9.25 or later and use only the standard library.
  The optional site build has its own requirements and needs Python 3.11 or later.
- Check tool behaviour (Claude Code, Codex) against their current
  documentation before building on it.
- Tracked files hold only shareable content: no personal paths, machine
  names, private project names or email addresses. Check the diff and the
  commit metadata before every push.
- The first line of `WORKBENCH.md` uses `Context root: .`. Never replace
  the dot with an absolute path, which would be private and wrong on other
  clones.
- Lint this repository with its own `bin/context-lint` (it reads this
  checkout's CHANGELOG), not the installed copy.
