---
name: workbench-check
description: Check a project's Context Workbench files and the Workbench installation, and explain in plain words what needs attention. Use when someone asks to check, audit or health-check a project's context, look for broken links, stale or oversized files, or check that the Workbench is installed correctly. It changes nothing unless the user asks for repairs.
---

# Check a project's context

A check reads and reports. It changes nothing unless the user then asks for
repairs (a session log entry, if the project's rules ask for one, is fine).

Run the scripts by their full path, with absolute paths, each on its own
(not chained with `;`, `&&` or a pipe), so its output and exit status stay
clear. `bin/` isn't on your PATH:

- `~/.agents/context-workbench/bin/context-root <folder>`
- `~/.agents/context-workbench/bin/context-lint --audit <root>`
- `~/.agents/context-workbench/install --check`

What each line of their output means exactly is in
`~/.agents/context-workbench/scripts.md`. A message starting
`context-root:`, `context-lint:` or `install:` (exit status 2) is an
error: that check didn't run. Report the message, and never call the
project clean.

## Steps

1. **Find the root.** Run `context-root` with the project's folder. If it
   prints nothing, the folder has no context root: say so, and offer the
   `workbench-setup` skill. Then skip step 2.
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
       file that doesn't exist, to a heading that isn't there, or to a name
       whose upper and lower case differ from the file's. Common causes: a
       file moved, a heading was renamed, a path was written from the root
       instead of from the linking file's folder, or the file is kept
       elsewhere (not downloaded, ignored by Git). The check is a
       heuristic: look at the target before proposing a fix. Usually the
       fix is to correct the link. If a renamed heading is linked from
       several files, an anchor with the old name above it
       (`<a id="old-name"></a>`) keeps them all working.
     - *Stale files*: an `active` file whose `as-of` is over 30 days old.
       Someone should recheck what it claims: if it is still right, update
       its `as-of`; if it is no longer current, it becomes `history` (or
       `reference`).
     - *Near the budget*: a file over 75% of the size budget. Split it
       before it fails (standard, *The size budget*).
     - *Permissions that run indefinitely*: each line marked
       `Permission duration: indefinite`. Nothing is wrong; list them so
       the user can say whether each should still stand. A *malformed
       permission marker*: show the line to the user and correct it only
       to what they confirm, never filling in "indefinite" or a date
       yourself; a permission that ends at a date or an event needs no
       marker. Reading `AGENTS.md`, also point out any standing permission
       with no ending, or one that only restates withdrawal ("until I say
       so").
     - *Adoption*: the root hasn't recorded the latest change. The
       `workbench-maintain` skill's *Upgrade a project* takes it through.
     - *Third-party checkouts over the budget* and *frozen copies that
       match*: for information; nothing to fix in this project.
   - **The installation** (`install --check`). No output means it is
     installed correctly. Otherwise report each line with the fix it names,
     usually running `~/.agents/context-workbench/install`. Local edits in
     the clone are the user's to keep or discard. An
     `AGENTS.override.md` line means Codex ignores the Workbench rules; what
     to do with that file is the user's call. To get the latest Workbench
     (an update, not a repair): `git -C ~/.agents/context-workbench pull`,
     then `install`.
   - **What a clean run means**: the files are well-formed. It doesn't mean
     what they say is true.
5. **Offer repairs.** Make them only when the user asks: targeted edits,
   then lint every path you changed, as the always-loaded rules say.
   Moving, splitting, slimming and upgrading are the `workbench-maintain`
   skill's.

## A fuller check, when asked

Read what a new session would read: the index, then the current state
file it points to. Say whether, in those two reads, you can tell where the
work stands and what comes next. If you can't, say what is missing (no
current section, an old plan that looks current, a next step nobody
recorded).
