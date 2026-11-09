---
name: workbench-check
description: Check a project's Context Workbench files and the Workbench installation, and explain in plain words what needs attention. Use when someone asks to check, audit or health-check a project's context, look for broken links, stale or oversized files, or check that the Workbench is installed correctly. It changes nothing unless the user asks for repairs.
---

# Check a project's context

A check reads and reports. It changes nothing unless the user then asks for
repairs.

Run the scripts by their full path, each as a bare command with absolute
paths (`bin/` isn't on your PATH):

- `~/.agents/context-workbench/bin/context-root <folder>`
- `~/.agents/context-workbench/bin/context-lint --audit <root>`
- `~/.agents/context-workbench/install --check`

What each line of their output means exactly is in
`~/.agents/context-workbench/scripts.md`.

## Steps

1. **Find the root.** Run `context-root` with the project's folder. If it
   prints nothing, the folder has no context root: say so, and offer the
   `workbench-setup` skill. Stop there.
2. **Run `context-lint --audit <root>`** once, on the whole root.
3. **Run `install --check`** once. Skip it only if the user asked about
   the project's files alone.
4. **Report in plain words**, in this order. With many lines, count them by
   kind and name the files; don't paste them all.
   - **Problems** (lines without `audit:`). The project breaks the standard
     here, and a plain `context-lint` fails. Say what each kind means and
     the usual fix: a missing header or index row, a file over the size
     budget, a wrong first line in `AGENTS.md`, a symlink in `context/`.
   - **Advisories** (`audit:` lines), grouped:
     - *Broken links*: a link in `AGENTS.md` or a context file points to a
       file that doesn't exist, or to a heading that isn't there. Usually a
       file moved or a heading was renamed. Fix the link; if other files
       link to the old heading, keep it, or add an anchor with the old name
       (`<a id="old-name"></a>`) above the new one.
     - *Stale files*: an `active` file whose `as-of` is over 30 days old.
       Someone should recheck what it claims. If it is no longer current,
       it becomes `history` (or `reference`).
     - *Near the budget*: a file over 75% of the size budget. Split it
       before it fails (standard, *The size budget*).
     - *Adoption*: the root hasn't recorded the latest change. The
       `context-files` skill's *Upgrade a project* takes it through.
     - *Third-party checkouts over the budget* and *frozen copies that
       match*: for information; nothing to fix in this project.
   - **The installation** (`install --check`). No output means it is
     installed correctly. Otherwise report each line: local edits in the
     clone, missing or foreign skill links, a missing import line, an
     out-of-date Codex block. The fix is usually
     `git -C ~/.agents/context-workbench pull`, then
     `~/.agents/context-workbench/install`; local edits in the clone are
     the user's to keep or discard.
   - **What a clean run means**: the files are well-formed. It doesn't mean
     what they say is true.
5. **Offer repairs.** Make them only when the user asks: targeted edits,
   then lint every path you changed, as the always-loaded rules say.
   Moving, splitting and upgrading are the `context-files` skill's.

## A fuller check, when asked

Read what a new session would read: the index, then the current state
file it points to. Say whether, in those two reads, you can tell where the
work stands and what comes next. If you can't, say what is missing (no
current section, an old plan that looks current, a next step nobody
recorded).
