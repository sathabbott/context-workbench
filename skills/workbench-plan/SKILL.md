---
name: workbench-plan
description: Draft and save a plan for a task, including how to split work across future chats, assign roles and reviewers, choose models, or order dependent steps. Also use when the user asks to get a task ready to run while away or asks how much of a plan can run without them. Use workbench-setup for setup or migration, workbench-refresh for same-owner pickup, and workbench-handoff to transfer an existing assignment. Planning leaves live coordination to separately authorized work.
---

# Plan a piece of work

**A draft stays in chat.** Before the first root lookup or project read,
tell the user what you'll check and that you'll wait before saving or
starting. If you've already said so, go straight to the check. Use only
the read-only root lookup and the reads needed to draft. Wait before
attempting any write, including a session log or a readiness update.
Once the user agrees to save, record the plan where the next session can
find it. Follow the always-loaded rules and
[State, logs and tasks](../../standard.md#state-logs-and-tasks).

Use [workbench-handoff](../workbench-handoff/SKILL.md) to move an existing
assignment, and [workbench-refresh](../workbench-refresh/SKILL.md) to resume
with the same owner. If "fresh chat" could mean either, ask whether a role
or a route for incoming work or results is moving to the new chat.

## Before planning

1. Find the context root. If there is none, give the plan and any return
   instructions in chat. For several chats, still use the role guide below.
   Include the owning chat's return line in that reply so the user can
   carry findings back even without a sidebar or messaging. Offer
   `workbench-setup` if the user wants files
   later. Create a root only when asked.
2. Read the root's `AGENTS.md`, the index, the state file of the area the
   work belongs to, and the last entries of the log for that topic. Reuse
   the current plan and settled choices. Honor any pending handoff and
   other holds, including who can edit the affected task section.
3. Ask the user only what the plan depends on: the goal, what "done" looks
   like, limits (time, data, tools, what must not change), and what is out
   of scope. Use what the context files already say instead of asking again.

## Get a task ready to run while the user is away

If the user is preparing a task or asking which part of an agreed plan
can run, use this section for the whole reply. The four-part plan format
below is for ordinary planning. Keep a readiness check in chat.

Read the task section **before** opening its inputs. If a handoff is
pending, the reply for the held step ends with its current owner and
the publisher who must record a verified switch or authorized withdrawal.
Leave the data and log alone. A new decision about the work, or a request
for a start sentence if anything is ready, still leaves this step on hold.

1. Identify the first step that can run on its own and the decision where
   it must stop. Keep the user's named inputs and outputs. If they asked
   only for results, run any code needed to make them without saving a script.
2. Check only the prerequisite that could block that step. For a CSV where
   the column names suffice, check the **named file's first line once**.
   Set the read tool's line limit to `1` or use `head -n 1` on that path.
   A preview, a row count and a checksum all read beyond the header. Leave
   them for execution, even when the eventual output must include a checksum.
   **Missing input ends this turn.** The entire reply is “I couldn't find
   `<named path>`. Please restore it there and ask me to recheck.”
   Use the actual path. Skip all remaining steps, including the draft
   and the save question. Search for a substitute only on a new request.
3. Report what the check actually returned. Describe the proposed outputs,
   the open decision and who will make it. Say what a different session
   still has to verify. If checking a prerequisite would itself begin work
   or need a new grant, leave it open.
4. **End a ready draft by asking whether to save it.** The question is
   the last line. Omit the launch prompt everywhere in this reply,
   including examples, previews and conditional instructions.

## Draft a short plan

- **Goal and scope.** State what the work is for, what it covers and its
  limits.
- **Done when.** Give an observable result or check.
- **Steps.** Number the steps and give each a result you can verify. Keep
  one owner for ordinary work, including routine sign-off. If a result
  changes what can proceed, give a next action for **each** outcome the
  user named, including who must decide at a stop. If the work needs more
  than about ten steps, split it and plan the first part.
- **Open questions and risks.** Recommend a choice for each user decision
  and briefly say what could change the plan. Put a decision in the steps
  when it depends on a result.

For an ordinary plan, keep to the draft above. Add chat roles only when
the work needs them.

Show the draft in chat before writing anything to the project. If the user
asks to revise just one part, return that part and flag any dependency it
affects. Explain that agreement accepts your recommendations except for
choices the user changes or leaves open. Acceptance of a proposal to save
lets you save the plan. If the user has only endorsed an idea, stay in chat.
Start the work only on an explicit instruction. The user can give both
instructions in one request. Resolve any consequential choices still open
before executing the steps that depend on them.

## Plan work across chats when needed

Use [Planning work across chats](../../chat-planning.md) when the user
asks about chats, roles, reviewers, model choices or a future handoff, or
when different owners must do the work or a material result changes what
can proceed. Keep a single owner's decision branch in their steps. The
installed copy is at `~/.agents/context-workbench/chat-planning.md`.

Use the smallest set of owners that meets the goal. Put the proposed chats
in start order with their prerequisites, suggested titles, model and effort
with a reason, assignments, recipients, stopping points and archive advice.
Show who receives findings, makes fixes, rechecks the result, and takes
the final action. Give copyable briefs and include this line in the draft:
`◆ <owning chat's title> — return here`. Use the title from the request or
task record. If it has no title, label a proposed title and use it on the
return line and in the reviewer's brief.
Use the settings available in the user's tool. Treat suggested titles,
settings and owners as proposed until confirmed. Creating, messaging,
renaming, transferring or archiving chats requires its own authority.

## Record only the agreed plan

With no context root, keep the agreed plan in chat and skip these writes.

1. If the area has no `state.md` yet, create it from
   `~/.agents/context-workbench/templates/header.md` and add a row for it in
   `context/README.md`.
2. Reread the state file before editing. Add or update the task's one
   current section with the goal, scope, completion check, owner, steps
   (`[ ]` or `[x]`), next action, open questions and risks, and what to read.
   Preserve the rest of the file and apply only agreed changes. Record
   accepted choices once, with their reasons, here or in the indexed
   decisions file. Keep open the choices the user left open. For a chat
   plan, save the accountable owner and the shareable roles, labels, return
   paths, stopping points and archive advice the task needs. Mark future
   assignments as planned until verified pickup. Give any private label
   mapping privately and keep personal overrides, account details and
   messaging grants out of the task section. Update `as-of`. Read the
   saved section back. Can a fresh chat point to an explicit owner and
   next action? If either is missing, add it before calling the plan saved.
3. Note in the topic's session log that the plan was made and where it is.
   If there is no log yet, create `logs/<topic>.md` from
   `~/.agents/context-workbench/templates/log.md`. Update this session's
   entry if one already exists, and follow the project's log ownership rules.
4. Lint the absolute paths you changed:
   `~/.agents/context-workbench/bin/context-lint <absolute paths>`. No
   output means clean.

After saving an agreed readiness step, give the user one start sentence
naming the task, outputs and stopping point. With no context root, give it
after agreement with a copyable brief of the inputs, checks, outputs and
stop. End the turn there unless the user also explicitly asked to start.

## While the work goes on

- Tick steps as they finish; record decisions where they belong as soon as
  they are made.
- When the plan changes, edit the affected part of the current section to
  say what is true now. Record the change and its reason in the log.
- When the task is done, say so in the section and relabel its heading (for
  example `## Done: fit the signal peak (2026-11-12)`), keeping its content
  as dated history. To move finished sections out of a crowded state file,
  use the `workbench-maintain` skill.
