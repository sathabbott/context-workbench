# Changelog

Numbered changes are the ones existing context roots must act on. A root
records the last change it has taken on at the end of the first line of its
`AGENTS.md`: ` · change N`. A new root starts at the latest change. The
`context-files` skill's *Upgrade a project* goes through the changes after a
root's number.
Unnumbered notes ask nothing of existing roots. How entries are written and
reviewed: [CONTRIBUTING.md](CONTRIBUTING.md).

The scripts read only headings of the form `## Change N: <title> (YYYY-MM-DD)`
outside fenced code blocks. N runs 0, 1, 2, … with no gap or repeat; the
last one is the latest change. Any other heading starting `## Change` makes
this file unusable.

## Change 0: Context Workbench (2026-11-08)

The context-file standard as Context Workbench ships it, with
`context-root`, `context-init`, `context-lint`, the templates and the
`context-files` skill.

What existing roots must do: be a context root as the standard describes,
created by `context-init` or migrated with the `workbench-setup` skill's
*Migrate an existing project*. The first
line of the root's `AGENTS.md` names the root (its absolute path, or `.` at
the top of a repository) and `standard: ~/.agents/context-workbench/standard.md`.
A whole-root lint prints nothing.
