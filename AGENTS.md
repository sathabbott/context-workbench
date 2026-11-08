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
- Work on a task branch. Every change gets an independent review (a fresh
  reviewer given the requirements, the diff and the test evidence) before it
  merges into `main`. Small, clear changes get proportionate checks.
- Scripts need Python 3.11 or later and use only the standard library.
- Tracked files hold only shareable content: no personal paths, machine
  names, private project names or email addresses. Check the diff and the
  commit metadata before every push.
