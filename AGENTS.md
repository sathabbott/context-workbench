# Context Workbench: instructions for agents

This repository is Context Workbench: a small standard for keeping a
project's context in files that Claude Code and Codex both read, with the
scripts and templates that support it. The project follows its own standard.

## Finding context

- `context/state.md`: where the work stands and what comes next. First stop.
- `context/README.md` indexes the context files. Read a file's 7-line header
  before its body, then only the sections you need.
- `CONTRIBUTING.md`: how changes are made, reviewed and decided.

## Rules

- Pre-release (0.x): no compatibility promises. Anything may be rewritten.
- Changes follow [CONTRIBUTING.md](CONTRIBUTING.md): a task branch and an
  independent review before merging; changes to the standard's rules or
  behaviour start as a proposal.
- Scripts need Python 3.11 or later and use only the standard library.
- Check tool behaviour (Claude Code, Codex) against their current
  documentation before building on it.
- Tracked files hold only shareable content: no personal paths, machine
  names, private project names or email addresses. Check the diff and the
  commit metadata before every push.
- The lint asks for a `Context root:` first line in this file. Never add
  one: it would commit a private path (see `context/decisions.md`, *Open*).
