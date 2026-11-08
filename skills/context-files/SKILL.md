---
name: context-files
description: Set up, migrate, reorganise, audit or upgrade a project's context files (context/, logs/, the root AGENTS.md) under the Context Workbench standard, or check the Workbench installation. Use when the user asks to create a context root, move an existing project onto the standard, move/rename/split context files, check a project's context, record its adoption of the latest change, or check that the Workbench is installed correctly. Routine edits and the lint need only the always-loaded rules.
---

# Context files: set up, migrate, reorganise, audit, upgrade

The standard is `~/.agents/context-workbench/standard.md`; read the sections a
task needs. The scripts' exact behaviour is in
`~/.agents/context-workbench/scripts.md`. The always-loaded rules still
apply: find the root, record settled decisions at once, lint after each
change.

Scripts (always by their full path; `bin/` isn't on your PATH):
`~/.agents/context-workbench/bin/context-root <folder>`,
`~/.agents/context-workbench/bin/context-init <folder>`,
`~/.agents/context-workbench/bin/context-lint [--audit] <path>...`. Passing a
root's folder to `context-lint` checks the whole root. Below, the scripts
are named short. Templates:
`~/.agents/context-workbench/templates/`. Changes:
`~/.agents/context-workbench/CHANGELOG.md`. Never edit the installed
Workbench: it is a clone, updated with `git pull` and then
`~/.agents/context-workbench/install`. To check the installation itself
(the skill links, the rules import, the Codex block), run
`~/.agents/context-workbench/install --check` and report its lines.

## Set up a new context root

Only when the user asks for one. First decide with the user which kind
(standard, *Layout*):

- **a workspace**: a plain folder that holds the project's repositories;
  its context stays private on this machine;
- **a repository**: the top folder of a Git repository; its context is
  tracked and shared with everyone who can read it, so nothing private goes
  in it.

1. Run `context-init <folder>`. It never overwrites; read its "to do" lines.
   It refuses a folder inside a Git checkout below the checkout's top, and
   roots inside roots (except a repository's own root inside a workspace).
2. With the user, fill in `AGENTS.md`: what the project is, its rules and
   prohibitions, privacy (what is private, and where it must never go), and
   what is where. Keep it to rules and pointers; state goes into context
   files.
3. If a `CLAUDE.md` already existed, make it `@AGENTS.md` plus Claude-only
   notes, moving everything both tools need into `AGENTS.md`.
4. If there is content for it, create the first area:
   `context/<area>/state.md` from `templates/header.md`, and a table for the
   area in `context/README.md`. A session log, when one is needed:
   `logs/<topic>.md` from `templates/log.md`.
5. `context-lint <root>` must print nothing.
6. In a folder that already held files (an existing repository, say), the
   first line has no adoption checkpoint yet: finish with *Upgrade a
   project*. Tell the user what was created.

## Migrate an existing project

1. **Take stock first, change nothing.** List the instruction files
   (`AGENTS.md`, `AGENTS.override.md`, `CLAUDE.md`, nested ones), the notes
   and documents agents use, the logs, and their sizes (standard, *The size
   budget*). Note which parts of each are rules, state, history, and what is
   private.
2. **Write a migration plan and agree it with the user** before moving
   anything. It says: the kind of root and its folder; the areas; where each
   existing file or section goes, under which name and status; what stays in
   `AGENTS.md`; what gets split and how; what happens to large data files;
   the *Old names* rows.
3. **Do it in small steps, linting each:** `context-init` for the missing
   pieces (in a folder that already holds files it writes no adoption
   checkpoint; don't add one during the migration); move state out of
   `AGENTS.md` into `context/<area>/state.md`; give every Markdown file in
   `context/` and `logs/` a header (`as-of`: when its claims were last
   checked, not today unless you checked them); index every file; split what
   is over the budget; add *Old names* rows; update references to moved
   files (search the root, the repositories' untracked notes, and tool memory
   for the old paths).
4. Rules, prohibitions and privacy stay in `AGENTS.md`, never only in context
   files. Keep the user's wording where it carries a decision.
5. `context-lint <root>` prints nothing. A checkout of someone
   else's repository whose instructions are over the budget can be listed
   under *Third-party checkouts* with the user's agreement (standard,
   *Third-party checkouts*). Any other problem you can't fix goes to the
   user, never around the lint.
6. Record the migration in the session log, record the root's adoption
   checkpoint with *Upgrade a project* (going through every change from 0,
   with the migration as evidence), and tell the user what moved.

## Reorganise: move, rename, split

1. Reread `context/README.md` and the files involved just before editing;
   other sessions may be working in them.
2. Move or split with targeted edits. A split file becomes several files by
   topic in the same area, each with its own header and index coverage; a
   log moves its oldest entries to `context/old/<topic>-log-<YYYY-MM>.md`.
3. Give each old path a row under *Old names* (old path → new paths). Update
   references to it: other context files' text and `superseded-by`, the
   root's `AGENTS.md`, logs (new entries only: never rewrite old ones),
   untracked notes in the repositories, tool memory.
4. A file that is no longer current: `status: history`, `superseded-by` its
   successor, and an `old/` home if it moves.
5. Run `context-lint` with every absolute path touched, old paths included:
   it must print nothing.
6. Tell the user (and any session working alongside you) what moved.

## Audit: when the user asks to check a project's context

Read-only unless the user asks for repairs. Run `context-lint --audit <root>`
once and report its lines to the user, grouped as problems (to fix) and
`audit:` advisories (for example: stale `active` files, files near the
budget, a missing or older adoption checkpoint, third-party checkouts over
the budget, matching frozen copies). A clean lint means
well-formed, not that the claims are true. Make repairs only when the user
asks for them, and lint the paths you change.

## Upgrade a project: record its adoption of the latest change

When the user asks, or at the end of a migration.

1. Read the checkpoint from the first line of the root's `AGENTS.md`:
   ` · change N` at its end, or nothing (unrecorded). Read the latest change
   M in the CHANGELOG. If N is M, there is nothing to do.
2. Run `context-lint --audit <root>` for its problems and advisories.
3. Take the numbered changes after N (or every one from 0 if there is no
   checkpoint), in order. For each, read *What existing roots must do* and
   decide whether it applies. If it does, check whether the root already
   does it, reusing evidence you have (a migration plan, earlier logs, the
   lint's output). Do what remains, with the user's agreement where the
   entry asks for it.
4. If any required action remains, or plain `context-lint <root>` (without
   `--audit`, whose advisories always mention the checkpoint here) prints
   anything, stop: keep the old checkpoint (or its absence) and tell the user
   what remains and why.
5. Only when every required action through M is done (or doesn't apply) and
   plain `context-lint <root>` prints nothing: reread `AGENTS.md`, change only
   its first line so it ends with ` · change M`, and lint that path.
6. Record the upgrade in the session log: each change checked, what was
   done, what didn't apply.
