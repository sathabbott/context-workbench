# Changelog

The newest entry is first.

- **Numbered changes**
  - A project must act on these. A project
    records the last one it has taken on at the end of the first line of its
    `AGENTS.md`: ` · change N`. A new project starts at the latest change.
- **Notes**
  - These ask nothing of existing projects.
- **The baseline**
  - This is the oldest numbered change, at the end of this file.
    It lists everything a project must do to record that number, so nothing
    older is kept here.

To bring a project up to date, ask the `workbench-maintain` skill to upgrade
it. It takes the changes after the project's number, oldest first, or
starts at the baseline when the project has no number.
How entries are written and reviewed: [CONTRIBUTING.md](CONTRIBUTING.md).

Version tags follow these numbers. In a version `v0.N.P`, N is the latest
numbered change at that commit and P counts the tags since it
([Releases](CONTRIBUTING.md#releases)).

The scripts read only headings of the form `## Change N: <title> (YYYY-MM-DD)`
outside fenced code blocks. From the top, N runs down by one with no gap or
repeat: the first is the latest change and the last is the baseline. Any
other heading starting `## Change` makes this file unusable.

## Note: version tags and `install --version` (2026-11-22)

Nothing for existing roots to do. Releases now carry a version tag such as
`v0.3.0`, and `install --version` prints the version of the checkout you
run it from with its latest numbered change: `v0.3.0 · change 3`. A normal
`git pull` brings the tags on the commits it fetches. A checkout older
than the first version tag shows a commit instead. If a tag is missing,
run `git fetch --tags` in the checkout. A project's ` · change N`
checkpoint keeps its meaning, and a version makes no compatibility promise.
[What the line means](scripts.md#version)

## Note: installing inside a project (2026-11-20)

You can now keep the Workbench inside the folder your agent can access.
Choose project setup before cloning and confirm which parent rules apply.
You can also use a checkout at a path you choose and complete setup in
your terminal. Both the setup skill and the terminal use the same scripts.
[Choose an installation](getting-started.md#3-install-step-by-step).

Existing personal installations, adoption checkpoints and private roots
lists continue to work. Use the full path from `pwd -P` for hand-written
entries. An entry beginning with a literal `~/` is reported as unchecked.
Project setup uses a roots list only when you
choose one. To check just the current project, name its folder.

Project skills only is the default in a project installation. Each user
can allow selected personal skill directories in guided or terminal setup.
A sandbox refusal ends optional skill lookup. Independent project checks
continue. Existing personal installations need no action. If you tried an
earlier project installation, rerun project install and its check to pick
up the new rules. Follow your usual project review for a tracked block.

## Note: a list of known roots (2026-11-20)

Nothing for existing roots to do. `context-init` now adds each root it sets
up to `~/.agents/context-workbench-roots.txt`, one absolute path per line,
and `context-audit` with no folders checks every root on it, so
`workbench-check` can check all your projects without asking for them.
Roots set up before this, and repository roots you cloned, aren't on the
list: once per machine, add each one's absolute path as a line of its own,
by hand or by asking your agent ([scripts.md](scripts.md#the-list-of-known-roots)).

## Change 3: the baseline (2026-11-19)

Everything a project must do to record ` · change 3`. `context-init`
writes the latest number only in a fresh folder. A project without a number
(one set up in a folder that already held files, or migrated from older
notes and instructions) works through this list with the user.

1. **Update the Workbench first.** Follow [Update](README.md#update) for
   your kind of installation, then open a fresh session.
2. **Be a context root as the standard describes.** The first line of the
   root's `AGENTS.md` names the root (its absolute path, or `.` at the top
   of a repository) and the standard. [Layout](standard.md#layout)
3. **Find the standing permissions agents rely on now**, in `AGENTS.md`,
   context files, logs and tool memory.
   [Standing permissions](standard.md#standing-permissions-and-finished-work)
   - For each, check that the user gave it, and keep its full wording and
     conditions. Ask the user only for what is missing or unclear (the date
     given, the date or event that ends it). Never invent a date or
     wording. If you can't establish that the user gave it, ask them to
     confirm it again, or retire it.
   - For a missing ending, or "until withdrawn" (not an ending), ask for a
     date or an event, or whether it runs indefinitely. If the user
     confirms that, add the line, as plain text,
     `Permission duration: indefinite; user-confirmed: YYYY-MM-DD`. For
     grants that share one such line, name each grant immediately before
     it. If the original date is unknown, record that and keep the actual
     confirmation date.
   - Record each permission in force in the instructions for its scope,
     with its source, scope and ending: a project's in the project's
     `AGENTS.md`, a user-wide one in the user's global instructions. One
     that lives only in a context file moves there. Note an ended one in an
     existing log, with the date it ended. Leave historical records as they
     are.
   - For a grant a tool setting enforces, put a dated pointer to the
     setting in the same place. Keep private sources and sensitive
     settings out of tracked files.
   - For a permission written to work around a tool's limit, explain the
     limit to the user (and a supported setting, if the tool has one), and
     retire the permission when they agree.
4. **Check that every prohibition in force has its own line in
   `AGENTS.md`.** Restore any that moved out with a procedure. Retiring
   finished work is optional.
5. **Review the defaults for relayed decisions and time zones.** If the
   user chooses direct-only decisions or a particular time zone, put their
   choice in their global instructions.
   [Two examples](make-it-yours.md#choose-your-defaults)
6. **Keep earlier dated entries as written.** Use labelled dates for new
   ones. When a project uses several writers, use its existing task
   sections for transfers and its own upkeep log for repairs.
7. **Check `AGENTS.md` for lines that repeat the shared rules** on
   planning, readiness checks or pauses. With the user, remove a copy the
   shared rules now cover, or keep it as the project's own stricter rule.
   Changing a rule's wording needs the user's approval.
8. **Keep any pending transfer, its owner and its holds as recorded.**
   Adoption can finish while a transfer is pending.
   [Transfer a task](standard.md#transfer-a-task)
9. **Finish as *Upgrade a project* says.** Once `context-lint <root>`
   exits successfully without output, it records the checkpoint on the
   first line of the root's `AGENTS.md` (` · change 3`, or the latest
   change when later ones are done too), notes in the project's upkeep log
   what changed and what didn't apply, and lints both files.

This entry replaces the separate entries for changes 0 to 3, which only
described setups from before the first outside user. Git keeps them.
