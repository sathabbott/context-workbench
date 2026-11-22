# Changelog

Numbered changes are the ones existing context roots must act on. A root
records the last change it has taken on at the end of the first line of its
`AGENTS.md`: ` · change N`. A new root starts at the latest change. The
`workbench-maintain` skill's *Upgrade a project* goes through the changes
after a root's number.
Unnumbered notes ask nothing of existing roots. How entries are written and
reviewed: [CONTRIBUTING.md](CONTRIBUTING.md).

Version tags follow these numbers. In a version `v0.N.P`, N is the latest
numbered change at that commit and P counts the tags since it
([Releases](CONTRIBUTING.md#releases)).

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

## Change 3: simpler planning and handoffs, clearer pauses (2026-11-19)

The prototype Claude plugin is retired. Its two commands called the
planning and handoff skills, which the ordinary install provides directly.
A check of what can run still finds out who owns a task before it opens any
input; a missing input now blocks only its own step and the steps that
depend on it, and the other requested steps are still assessed. A pause on
running work leaves room to answer a question about a file, within the
task's ownership and holds. A pause on all work covers inspection too, and
when the wording could mean either, the agent asks first. The standard
gives a transfer as four steps. A withdrawal before the switch keeps the
original owner, and a withdrawal notice the user forwards stays pending
until its receipt is confirmed. A plan for several chats now says how each
chat closes out and who takes the final action. The reader guides were
reorganised, with a new guide to models and efforts.
[Transfer a task](standard.md#transfer-a-task) · [Planning work across chats](chat-planning.md) · [Models and efforts](models-and-efforts.md)

To adopt this change:

1. Once per Workbench installation, run the three
   [update commands](README.md#update) and open a fresh session. Use that
   installation for each root you upgrade.
2. Check the launchers and project instructions in use for the retired
   plugin. Remove its `--plugin-dir` argument and keep the launcher's other
   options. Replace `/context-workbench:plan` and
   `/context-workbench:handoff` with `/workbench-plan` and
   `/workbench-handoff`. Update any link to the withdrawal procedure, which
   moved to [the handoff exceptions](skills/workbench-handoff/exceptions.md#withdraw-a-transfer-or-recover-its-notice).
3. Check the root's `AGENTS.md` for lines that repeat the earlier planning,
   readiness or pause rules. With the user, remove a copy the shared rules
   now cover, or keep it as the project's own stricter rule. Changing a
   rule's wording needs the user's approval.
4. Keep any pending transfer, its owner and its holds as recorded. Adoption
   can finish while a transfer is pending; its publisher follows
   [Transfer a task](standard.md#transfer-a-task) when it resumes. Earlier
   log entries stay as written.
5. Run `context-lint <root>`. When it exits successfully without output,
   record ` · change 3` on the first line of the root's `AGENTS.md` and
   lint that file. Note in the project's upkeep log what changed and what
   didn't apply, then lint the log.

## Note: a list of known roots (2026-11-20)

Nothing for existing roots to do. `context-init` now adds each root it sets
up to `~/.agents/context-workbench-roots.txt`, one absolute path per line,
and `context-audit` with no folders checks every root on it, so
`workbench-check` can check all your projects without asking for them.
Roots set up before this, and repository roots you cloned, aren't on the
list: once per machine, add each one's absolute path as a line of its own,
by hand or by asking your agent ([scripts.md](scripts.md#the-list-of-known-roots)).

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

## Note: version tags and `install --version` (2026-11-22)

Nothing for existing roots to do. Releases now carry a version tag such as
`v0.3.0`, and `install --version` prints the version of the checkout you
run it from with its latest numbered change: `v0.3.0 · change 3`. A normal
`git pull` brings the tags on the commits it fetches. A checkout older
than the first version tag shows a commit instead. If a tag is missing,
run `git fetch --tags` in the checkout. A project's ` · change N`
checkpoint keeps its meaning, and a version makes no compatibility promise.
[What the line means](scripts.md#version)
