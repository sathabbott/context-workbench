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

Installed paths below are personal-mode. In a project, use the copies its
instructions name and add `--within <project folder>` to every helper (see
[project mode](../workbench-setup/SKILL.md#personal-mode-and-project-mode));
a plan never widens what the agent or the user has authorized.

Use [workbench-handoff](../workbench-handoff/SKILL.md) to move an existing
assignment, and [workbench-refresh](../workbench-refresh/SKILL.md) to resume
with the same owner. If "fresh chat" could mean either, ask whether a role
or a route for incoming work or results is moving to the new chat.

## Get a task ready to run while the user is away

1. Find the root and locate the task through its index. Leave project-wide
   searches, logs and inputs alone. Read the existing task section on its
   own and wait for the result. A confirmed absence of a root or task
   record skips this check. If ownership is unverified or a transfer is
   pending, report the blocker and stop checking that scope. For a pending
   transfer, give only this sentence for that step, using the recorded names.
   “This step stays paused with [current owner] until [publisher] records
   a verified switch or an authorized withdrawal.” The recipient named on the
   pending line, when explicitly asked to acknowledge the transfer, uses
   [the handoff procedure](../workbench-handoff/SKILL.md#pause-confirm-switch).
2. For each independent step the user asked about, reuse the saved evidence
   and make the smallest authorized check needed to determine readiness.
   If column names suffice, read only the header of the named file.
   If an input is missing, say which step needs it and where to restore it.
   Leave that step and its dependents blocked. Identify any independent
   step that can still run from its own inputs. Only use a substitute
   the user has authorized.
3. Report the ready work, its exact outputs and stopping point, any check
   left for the next session, and who decides each open choice. Leave open
   choices without defaults. Keep a new choice in the draft until the user
   agrees to save it. Ask whether to save the ready step and wait. If
   nothing is ready, give the blocker and what would let the user try again.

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
with a reason, assignments, recipients and stopping points.
Show who receives findings, makes fixes and rechecks the result. Give
copyable briefs and include this line in the draft:
`◆ <owning chat's title> — return here`. Use the title from the request or
task record. If it has no title, label a proposed title and use it on the
return line and in the reviewer's brief.

- **Close out every chat, including this one.** For each proposed chat
  give two things. *Retire when*: the concrete event that ends its
  assignment, the same stopping point its steps use. An assignment that
  ends at delivery ends there, even if a review or sign-off is still
  pending. *After retirement*: when to propose archiving it, or why it
  stays visible (an audit, say). The archive advice never extends the
  assignment.
- **Name the final action owner.** After the list of chats, write
  **Final action owner**: the person or chat, their action and anything
  it waits for. This matters most when the working chats will already
  be closed by then.
- **Title the planning chat.** A chat that only drafts the plan gets
  `[plan]` as its first tag, after any ◆, then a short subject written
  fresh from the assignment (not `[plan] Plan …`). Keep its other role
  tags. If the title already starts with `[plan]`, leave it, even if
  the user edited it. A chat that already leads the work keeps its
  title when it plans within that work.
- **Give ◆ to one accountable chat per piece of work.** Choose the owner
  first, then the marker: the lead when there is one, otherwise the chat
  that owns the work and leads it itself (in a small plan, often the
  implementer). A coordinator doesn't get it automatically. Move it
  only after the publisher records the switch
  ([workbench-handoff](../workbench-handoff/SKILL.md)), and remove it
  when the responsibility ends. Waiting on a dependency
  doesn't end it. The task record decides who owns the work. The marker
  only helps people find that chat.
- **Decide whether the work needs a lead.** Propose a separate `[lead]`
  when someone must choose priorities, reconcile changed evidence or
  recover handoffs across several assignments. A small task keeps
  leadership with its owner. Add a coordinator beside a lead only for
  routing and checking that would otherwise crowd the lead. Put the
  duties from [Lead and coordinator duties](lead-and-coordinator.md) in
  the briefs of the lead and coordinator, or of the owner that leads
  its own work when there is no `[lead]`. The installed copy is at
  `~/.agents/context-workbench/skills/workbench-plan/lead-and-coordinator.md`.

Use the settings available in the user's tool. Treat suggested titles,
settings and owners as proposed until confirmed. Creating, messaging,
renaming, transferring or archiving chats requires its own authority:
propose a new title, and apply it only when the user has allowed
renaming and the tool can do it.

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
   For chat plans, copy the draft's **Final action owner** line into the
   saved task section.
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
check in the saved section. If the user specified an exact output list,
check the paths the step created, including temporary helpers, and verify
that only the requested work files remain. Once all checks pass, have it
tick that step, update the section's next action and log the verified result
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
