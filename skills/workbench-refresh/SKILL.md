---
name: workbench-refresh
description: End a session or start fresh on one person's own work within a Context Workbench project. Save the state and log when asked to wrap up or start fresh. If you notice a long or compacted conversation, offer to save and wait for agreement. Use this for "Pick up where we left off" in the new session. Use workbench-handoff when an existing assignment or continuing role moves to another chat or person, or workbench-help to explain pickup.
---

# Refresh: save, start fresh, pick up

A conversation is temporary; the project's files last. A fresh session
reads the files, not this conversation, so everything it needs goes into
them before this session ends.

If “start fresh” could mean moving an assigned role or redirecting work or
results that still go to the old chat, ask which the user means. Use
[handoff](../workbench-handoff/SKILL.md) if either applies.

With a personal installation, use `~/.agents/context-workbench`.
With a project installation, use that project’s installed copy and pass
`--within <project folder>` to each context script. See
[project installation](../workbench-setup/SKILL.md#personal-and-project-installations).

## Save (before stopping or starting fresh)

For an [ended assignment](../workbench-roles/SKILL.md#end-an-assignment),
record the settled change under the project’s writer rules. For an
optional session summary the user didn’t request, suggest it and wait
for agreement. After compaction, check
what you write in steps 3 to 5 against the files (the state file,
`git status`, the results), not the conversation's summary, and ask about
anything you can't confirm.

1. **Find the context root** (the always-loaded rules say how). If there is
   none, say so, say where things stand in the conversation instead, and
   offer the `workbench-setup` skill; never create context files unasked.
2. **Find the task's state file** in the index (`context/README.md`).
   Follow the project’s writer assignments for state and logs. Give
   updates you don’t own to the assigned writer. If that writer is
   unavailable, ask the user who should record them. Reread the file
   just before editing. If the task section has a pending handoff, leave
   its named owner, stop and saved version in place. Report the pause.
   Stop here for that task and continue only for other work you're
   authorized to save. The publisher handles any change to the transfer
   through [handoff](../workbench-handoff/SKILL.md).
   If the work has no state file yet, create the area’s `state.md`
   from the selected installation’s `templates/header.md`. Add an
   index row. If `AGENTS.md` lacks a link to the new state file, add it
   only when authorized. Otherwise report the missing link. Keep the
   startup pointer intact. If the topic has no log, create
   `logs/<topic>.md` from that installation’s `templates/log.md`.
3. **Record anything settled that isn't written down yet**, where it
   belongs: a decision and its reason in the state file (or the decisions
   file the index lists), a result in the task's section with a pointer to
   the file that holds it, a lesson in its topic file.
4. **Update the [current record](../../standard.md#current-work)** so a
   fresh session needs nothing from this conversation. Make sure it says
   what the task is, its scope and who is doing it (keep these, and any
   agreed plan with its steps, if they're there; tick the finished steps),
   and:
   - what is done, where the result is and whether delivery is confirmed
   - what is half-done: changes not yet committed, jobs still running, and
     how to check on them (in a repository context root, whose files are shared,
     leave out machine paths, host names and user names, and tell the user
     instead)
   - what is next, concrete enough to start on, or "nothing"
   - remaining holds, open questions and what to read before continuing.

   Keep separate owners on steps and check linked holds. Finished
   steps and duties leave restrictions in force. Move surviving holds
   and promises into active records before closing. Log the evidence
   for any release. If the task is finished, relabel its heading
   (`## Done: <task> (YYYY-MM-DD)`). Keep existing links working.
   If the old heading is linked, keep its anchor above the new heading.
   Update `as-of`. Read back the changed section against the result
   and remaining holds. Correct stale status. Keep dated updates in the log.
5. **Log the session** in `logs/<topic>.md`: the date, what changed,
   decisions and where they are recorded, open questions. One entry per
   session: if this session already started one, add to it; otherwise
   append a new one at the end. Never rewrite an older entry.
6. **Lint** every path you changed.
7. **Tell the user** in two or three sentences where things stand, and give
   them the words for the next session: start it in the project folder (or
   the worktree, or the checkout on the branch, that holds the updated
   state file) and say "Pick up where we left off on `<the task>`". Mention
   anything they should know first, such as uncommitted changes.

## Pick up (in the new session)

1. Read the index, the task's current section, linked holds and the last entries of the
   log. The files are the record, not an old conversation. If several
   tasks have current sections and the user didn't name one, ask which. If
   nothing is recorded yet, say so and ask what to work on.
   If a handoff is pending, report the current owner, the publisher and the
   scope on hold. Only the publisher's verified switch or authorized
   withdrawal can release the handoff. End this task's reply with that
   next step for the publisher. Leave held actions, including suggested
   read-only checks, out of this pickup. The recipient named on the pending
   line, when asked to verify the saved work for acknowledgment, follows
   [the handoff procedure](../workbench-handoff/SKILL.md#pause-confirm-switch).
2. Leave ended duties closed. [Check follow-up requests](../workbench-handoff/SKILL.md#check-a-request)
   before opening inputs. Once clear to resume, read what the task names.
   Check what is cheap to check: do the files and results it names exist,
   is the work it calls half-done still in that state (for example, what
   `git status` shows)? If the state file and what you find disagree, tell
   the user before acting.
3. Tell the user where things stand and name the next step. Wait for them,
   unless they asked you to carry on; even then, ask before anything hard
   to undo.
