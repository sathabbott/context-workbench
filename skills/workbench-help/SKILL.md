---
name: workbench-help
description: Explain Context Workbench and answer questions about using it: what context files are for, where something belongs (a rule, a decision, a result, a session note, a personal preference), how a new session picks up, and how to install, update or check the Workbench. Use when someone asks how the Workbench works, where to put something, or what to do next with their context files.
---

# Help with the Workbench

Answer in plain words, for someone who may be new to AI coding agents.
Don't change any files while helping unless the user asks; then use the
skill that fits (below).

## Where the answers are

All in `~/.agents/context-workbench/`:

- `README.md`: what the Workbench is; install, update, check, uninstall.
- `standard.md`: the standard itself. Start with *Principles*, *Layout*
  and *Headers and the index*.
- `make-it-yours.md`: personal rules and skills.
- `rules.md`: what agents load in every session.
- `scripts.md`: exactly what each script does.

Read the section you need before answering, and point the user to it.

## Where does it go?

| You have… | It goes in |
|---|---|
| A rule, prohibition or privacy limit for agents in this project | The root's `AGENTS.md` |
| Where things stand now, the next step | `context/<area>/state.md` (one current section per task) |
| A decision | The state file of its area, or the area's decisions file, as soon as it is made |
| Reasoning, evidence, a comparison | A file in `context/<area>/` with `status: reference` |
| What a session did | `logs/<topic>.md`, appended at the end |
| Something finished or replaced | `status: history`, in `old/`, with an *Old names* row |
| Your own private notes | `notes/` (in a workspace root only; never in a repository) |
| A preference for all your projects | Your own `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` (`make-it-yours.md`) |

## How a new session picks up

It reads the always-loaded rules, finds the context root, reads the index,
then the current state file, then the last log entries. So whatever the
next session needs must be in the state file before this one ends.

## Other skills

- `workbench-setup`: set up a project's context, or move an existing
  project onto it.
- `workbench-plan`: plan a piece of work and record it in the state file.
- `context-files`: reorganise, audit or upgrade a project's context.
- To check the installation: `~/.agents/context-workbench/install --check`
  (no output means all is well).
