---
name: workbench-refresh
description: End a session, or move a long conversation to a fresh one, without losing anything, in a project with Context Workbench context files. Save where one person's work stands into the project's state file and log, then tell the user how the next session picks up. Use when someone asks to update the state file and log before stopping, wrap up, hand off to a fresh session, start fresh or continue in a new session, or when the conversation has grown long or been compacted. In a new session, use it for "Pick up where we left off". Not for handing work to another person or coordinating agents; explaining how picking up works is workbench-help.
---

# Refresh: save, start fresh, pick up

A conversation is temporary; the project's files last. A fresh session
reads the files, not this conversation, so everything it needs goes into
them before this session ends.

## Save (before stopping or starting fresh)

If the user didn't ask to save (you noticed a long or compacted
conversation), suggest it and wait for their yes. After compaction, check
what you write in steps 3 to 5 against the files (the state file,
`git status`, the results), not the conversation's summary, and ask about
anything you can't confirm.

1. **Find the context root** (the always-loaded rules say how). If there is
   none, say so, say where things stand in the conversation instead, and
   offer the `workbench-setup` skill; never create context files unasked.
2. **Find the task's state file**: the one the index (`context/README.md`)
   points to for this work. Reread it just before editing; other sessions
   may be working. If the work has no state file yet, create the area's
   `state.md` from `~/.agents/context-workbench/templates/header.md`, with a
   row in the index. If the topic has no log, create `logs/<topic>.md` from
   `~/.agents/context-workbench/templates/log.md`.
3. **Record anything settled that isn't written down yet**, where it
   belongs: a decision and its reason in the state file (or the decisions
   file the index lists), a result in the task's section with a pointer to
   the file that holds it, a lesson in its topic file.
4. **Update the task's current section** (add one if there is none) so a
   fresh session needs nothing from this conversation. Make sure it says
   what the task is, its scope and who is doing it (keep these, and any
   agreed plan with its steps, if they're there; tick the finished steps),
   and:
   - what is done, with results and where they are;
   - what is half-done: changes not yet committed, jobs still running, and
     how to check on them (in a repository root, whose files are shared,
     leave out machine paths, host names and user names, and tell the user
     instead);
   - what is next, concrete enough to start on, or "nothing";
   - open questions, and what to read before continuing.

   If the task is finished, say so and relabel its heading
   (`## Done: <task> (YYYY-MM-DD)`). Say what is true now; don't append
   dated updates. Update the file's `as-of`.
5. **Log the session** in `logs/<topic>.md`: the date, what changed,
   decisions and where they are recorded, open questions. One entry per
   session: if this session already started one, add to it; otherwise
   append a new one at the end. Never rewrite an older entry.
6. **Lint** every path you changed.
7. **Tell the user** in two or three sentences where things stand, and give
   them the words for the next session: start it in the project folder (or
   the worktree, or the checkout on the branch, that holds the updated
   state file) and say "Pick up where we left off on <the task>". Mention
   anything they should know first, such as uncommitted changes.

## Pick up (in the new session)

1. Read the index, then the task's current section in the state file and
   what it says to read before continuing, then the last entries of the
   log. The files are the record, not an old conversation. If several
   tasks have current sections and the user didn't name one, ask which. If
   nothing is recorded yet, say so and ask what to work on.
2. Check what is cheap to check: do the files and results it names exist,
   is the work it calls half-done still in that state (for example, what
   `git status` shows)? If the state file and what you find disagree, tell
   the user before acting.
3. Tell the user where things stand and name the next step. Wait for them,
   unless they asked you to carry on; even then, ask before anything hard
   to undo.
