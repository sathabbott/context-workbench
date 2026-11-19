---
name: workbench-plan
description: Draft and save a plan for a task, including how to split work across future chats, assign roles and reviewers, choose models, or order dependent steps. Also use when the user asks to get a task ready to run while away or asks how much of a plan can run without them. Use workbench-setup for setup or migration, workbench-refresh for same-owner pickup, and workbench-handoff to transfer an existing assignment. Planning leaves live coordination to separately authorized work.
---

# Plan a piece of work

**Choose the stage for this turn before using a tool.**

- **Draft or revise.** Tell the user what you'll check and that you'll
  wait before saving or starting, if you haven't said so already. A draft
  uses read-only checks and ends in chat. This includes a readiness check
  on a previously approved plan. Leave every file unchanged, including
  the log. Reserve all copyable start instructions for the save stage.
  If asked to prepare a step or check what can run, use the readiness
  procedure below for this whole turn.
- **Save.** When the user accepts a proposal to save the draft you showed
  them, use “Record only the agreed plan” below. Agreement with an idea
  alone keeps the work in draft.
- **Start.** Begin only on an explicit instruction to start. The user can
  approve saving and starting together. Recheck ownership, holds and
  decisions before any action that depends on them.

Use [workbench-handoff](../workbench-handoff/SKILL.md) to move an existing
assignment, and [workbench-refresh](../workbench-refresh/SKILL.md) to resume
with the same owner. If "fresh chat" could mean either, ask whether a role
or a route for incoming work or results is moving to the new chat.

## Get a task ready to run while the user is away

1. **Check the hold first.** Find the context root and the task record
   through its index. Open an existing task section in a separate call
   and wait for its result. Keep log reads, directory listings and data
   out of that call and out of its tool batch. A held or unreadable task
   gets only a reply from here. With no root or task record, there is no
   recorded hold to check. If the root lookup, index or record can't be
   checked, use the blocker reply before touching the data. If the task
   record shows a pending handoff,
   the entire reply for that step is “This step is paused. <Owner> still
   owns it. <Publisher> must record a verified switch or an authorized
   withdrawal before it can resume.” Use the recorded names. End here
   before opening the data, recommending a choice or drafting later steps.
2. **Make one bounded prerequisite check.** When column names answer the
   question, the only data operation is a standalone `head -n 1 <named-file>`
   or one native Read of that file with a one-line limit. Run it by itself.
   Keep previews, counts and hashes for the authorized work, even if a later
   output needs them. If the check needs a new grant, use the blocker reply.
3. **Use the result to choose the entire reply.**
   - **File missing:** stop all tools immediately. Reply “I couldn't find
     `<named path>`. Please restore it there and ask me to recheck.” End
     the turn. A substitute input needs a new request.
   - **Other blocker:** report what remains unverified and who can resolve
     it. End the turn without trying a second operation.
   - **Ready:** report only what the check returned, the proposed outputs,
     the stop, any choice left open with who decides it and no default,
     and any check left for the next session. If the user asked
     only for named results, list just those work files. Any code to make
     them runs transiently. A saved script in another folder would be an
     extra work file. End with “Should I save this step?”

## Draft a short plan

For an ordinary plan, find the context root. In a root, read its
instructions, index, relevant task section and recent topic log. Honor
the recorded owner and holds. With no root, keep the plan and any return
line in chat. Offer `workbench-setup` if the user wants files later.
Ask only for missing facts that affect the plan.

- **Goal and scope.** State what the work is for, what it covers and its
  limits.
- **Done when.** Give an observable result or check.
- **Steps.** Number the steps and give each a result you can verify. Keep
  one owner for ordinary work, including routine sign-off. If a result
  changes what can proceed, give a next action for **each** outcome the
  user named, including who must decide at a stop. If the work needs more
  than about ten steps, split it and plan the first part.
- **Open questions and risks.** Recommend choices the user wants help
  deciding. Keep a choice they explicitly left open as “open” in the
  plan and every brief, with no default. Name who decides it.
  Approval leaves that choice open.
  Put a decision in the steps when it depends on a result.

For an ordinary plan, keep to the draft above. Add chat roles only when
the work needs them.

Show the draft in chat. If asked to revise one part, return just that
part and any dependency it changes. Explain which recommendations
agreement would accept. Wait for the user's reply.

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

Start this stage only when the user agrees to save. Follow
[State, logs and tasks](../../standard.md#state-logs-and-tasks). With no
root, keep the agreed plan in chat and skip the file steps.

1. If the area has no `state.md` yet, create it from
   `~/.agents/context-workbench/templates/header.md` and add a row for it in
   `context/README.md`.
2. Reread the state file. Apply the agreed changes to the task's one
   section. Include the goal, scope, completion check, owner, steps
   (`[ ]` or `[x]`), next action, open questions, risks and what to read.
   Record accepted decisions and reasons once, here or in the indexed
   decisions file. Keep deferred choices open. For chat plans, save the
   shareable roles, labels, return routes, stops and archive advice.
   Mark future assignments as planned until verified pickup. Keep private
   label mappings, personal overrides, accounts and messaging grants out of
   shared files. Update `as-of` and read the section back. Fill in the
   owner or next action if either is missing.
3. Note where to find the plan in the topic log, updating this session's
   entry under the project's log ownership rules. For a new log use
   `~/.agents/context-workbench/templates/log.md` at `logs/<topic>.md`.
4. Lint the absolute paths you changed:
   `~/.agents/context-workbench/bin/context-lint <absolute paths>`. No
   output means clean.

After saving an agreed readiness step, give one start sentence for the
new chat. Tell it first to read the actual project-relative state file
at the saved task heading, and to stop and report before opening any
input if that file or heading is missing or unreadable. Put the path and
heading in the sentence. Name the agreed step and its exact output
paths, and require verifying the outputs against every requirement and
check in the saved section. Only when all of them pass, have it tick
that step, update the section's next action and log the verified result
under the project's rules; otherwise have it leave the step open and
report what failed. Finish with the agreed stop. With no context root,
give the start sentence after agreement with a copyable brief of the
inputs, checks, outputs and stop; that sentence tells the new chat to
work from the brief instead of a state file and to report the verified
result in chat. End the turn unless the user also explicitly asked to
start.

## While the work goes on

- Tick steps as they finish; record decisions where they belong as soon as
  they are made.
- When the plan changes, edit the affected part of the current section to
  say what is true now. Record the change and its reason in the log.
- When the task is done, say so in the section and relabel its heading (for
  example `## Done: fit the signal peak (2026-11-12)`), keeping its content
  as dated history. To move finished sections out of a crowded state file,
  use the `workbench-maintain` skill.
