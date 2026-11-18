# Changelog

Numbered changes are the ones existing context roots must act on. A root
records the last change it has taken on at the end of the first line of its
`AGENTS.md`: ` · change N`. A new root starts at the latest change. The
`workbench-maintain` skill's *Upgrade a project* goes through the changes
after a root's number.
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
*Migrate an existing project*. The first line of the root's `AGENTS.md` names
the root (its absolute path, or `.` at the top of a repository) and
`standard: ~/.agents/context-workbench/standard.md`. A whole-root lint
prints nothing.

## Change 1: standing permissions and finished work (2026-11-09)

`AGENTS.md` now also holds the standing permissions in force, each recorded
only when the user gave it, in their words, with the date given and the date
or event that ends it, or "indefinitely" when the user explicitly confirms
that (recorded on a marker line that `context-lint --audit` lists). A
permission doesn't change a tool's limits. Finished work can leave only a
short prohibition behind, and every prohibition in force keeps its own line
in `AGENTS.md`
([standard](standard.md#standing-permissions-and-finished-work)).

What existing roots must do, with the user:

1. Find the standing permissions agents rely on now, in `AGENTS.md` and in
   context files. For each, check that the user gave it, and keep its full
   wording and conditions. Ask the user only for what is missing or unclear
   (the date given, the date or event that ends it); never invent a date or
   wording. For a missing ending, or "until withdrawn" (not an ending), ask
   for a date or an event, or whether it runs indefinitely; if the user
   confirms that, add the line, as plain text,
   `Permission duration: indefinite; user-confirmed: YYYY-MM-DD`.
   If you can't establish that the user gave it, ask them to confirm it
   again, or retire it.
2. Move a permission in force that lives only in a context file into
   `AGENTS.md`. Note an ended one in an existing log, with the date it
   ended. Leave historical records as they are.
3. For a permission written to work around a tool's limit, explain the
   limit to the user (and a supported setting, if the tool has one), and
   retire the permission when they agree.
4. Check that every prohibition in force has its own line in `AGENTS.md`;
   restore any that moved out with a procedure.
5. Retiring finished work is optional.

Record ` · change 1` only when all of this is done and a plain
`context-lint <root>` prints nothing.

*Amended 2026-11-09, before any root in use had adopted it:* permissions may
run indefinitely when the user explicitly confirms it. This entry was
changed in place, an exception to never editing a released entry, because
only this repository (which has no standing permissions) and throwaway
test roots had recorded change 1.

## Note: the context-files skill retired (2026-11-09)

Nothing for existing roots to do. Its parts moved: setting up and migrating
to `workbench-setup`, checking a project and the installation to
`workbench-check`, reorganising and upgrading to `workbench-maintain`.
`install` removes its links on the next run.

## Change 2: decisions, dates and task handoffs (2026-11-17)

One chat can carry a user's decision to another. A pending task transfer
keeps the outgoing owner paused while the incoming chat checks the saved work.
New dates in context headers and logs use the user's calendar day and label
the time zone. The date format in permission markers stays the same.
[Decisions carried between chats](standard.md#decisions-carried-between-chats) · [Task ownership](standard.md#state-logs-and-tasks)

To adopt this change:

1. Review the defaults for relayed decisions and time zones. If the user
   chooses direct-only decisions or a particular time zone, put their choice
   in their global instructions. [Two examples](make-it-yours.md#choose-your-defaults)
2. Check active grants, including grants enforced by a tool setting. Keep
   the grant, its source, scope and ending in the appropriate instructions.
   For a setting, include a dated pointer. For grants that share one
   indefinite marker, name each grant immediately before it. Keep private
   sources and sensitive settings out of tracked files. If the original date
   is unknown, record that and keep the actual confirmation date.
   [Standing permissions](standard.md#standing-permissions-and-finished-work)
3. Keep earlier entries as written. Use labelled dates for new entries.
   When a project uses several writers, use its existing task sections
   for transfers and its own upkeep log for repairs.
4. Run `context-lint <root>`. When it exits successfully without output,
   record ` · change 2` on the first line of the root's `AGENTS.md` and
   lint that file.
