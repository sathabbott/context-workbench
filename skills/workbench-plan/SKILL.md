---
name: workbench-plan
description: Draft and save a plan for a task, including how to split work across future chats, assign roles and reviewers, choose models, or order dependent steps. Also use when the user asks to get a task ready to run while away or asks how much of a plan can run without them. Use workbench-setup for setup or migration, workbench-refresh for same-owner pickup, and workbench-handoff to transfer an existing assignment. Planning leaves live coordination to separately authorized work.
---

# Plan a piece of work

**Choose the stage for this turn before using a tool.**

- **Draft or revise.** Tell the user what you'll check. A draft or
  readiness question stays in chat, even on an approved plan. Leave
  files unchanged, including the log. Reserve start instructions for
  the save stage.
- **Save.** [Record the plan](#record-the-plan) when the user agrees to
  save or asks you to prepare unattended work. Honor read-only limits.
  Agreement with an idea alone keeps the work in draft.
- **Start.** A request to start a named proposal accepts just that step.
  Ask about any unanswered choice it needs. Start only the requested
  work once its prerequisites are met.

For readiness and unattended preparation, follow
[Get a task ready](#get-a-task-ready-to-run-while-the-user-is-away).

Installed paths below are for a personal installation. With a project
installation, use the copies its instructions name and pass
`--within <project folder>` to each context script. See
[project installation](../workbench-setup/SKILL.md#personal-and-project-installations).
A plan gives no extra authority.

Use [workbench-handoff](../workbench-handoff/SKILL.md) to move an existing
assignment, and [workbench-refresh](../workbench-refresh/SKILL.md) to resume
with the same owner. If "fresh chat" could mean either, ask whether a role
or a route for incoming work or results is moving to the new chat.

## Get a task ready to run while the user is away

1. Find the root and locate the task through its index. Leave project-wide
   searches, logs and inputs alone. Read the existing task section on its
   own and wait for the result. Check linked limits within scope.
   Never add a root-wide status scan to this check. A confirmed absence of a root or task
   record skips this check. Check the step's own entry. `Owner: unassigned`
   is clear even when someone owns the whole task. If someone else owns
   the step, ownership is unclear or a transfer is pending, stop checking
   that step. The named recipient asked to verify a transfer uses
   [the handoff procedure](../workbench-handoff/SKILL.md#pause-confirm-switch).
2. For each independent step the user asked about, reuse the saved evidence
   and make the smallest authorized check needed to determine readiness.
   If column names suffice, read only the header of the named file.
   If an input is missing, say which step needs it and where to restore it.
   Leave that step and its dependents blocked. Identify any independent
   step that can still run from its own inputs. Only use a substitute
   the user has authorized.
3. A readiness question changes no files. Before the user leaves, ask
   about anything the work would otherwise have to stop for. Use small
   rounds and recommend an answer to each question. Check the intended
   worker's access and flag any sign-in the user must do. Say how to
   check important inputs, such as which dates a file covers.
4. When asked to prepare unattended work, [save the plan](#record-the-plan)
   where safe, even if nothing can run. List each blocker, who can
   resolve it and what waits. Saving never starts work.

## Draft a short plan

For an ordinary plan, find the context root. In a root, read its
instructions, index, relevant task section and recent topic log. Honor
the recorded owner and holds. With no root, keep the plan and any return
line in chat. Offer `workbench-setup` if the user wants files later.
Ask only for missing facts that affect the plan.

Check existing authority when planning and at each real blocker.
For a recurring need, offer one bounded grant naming actions, paths,
limits and an end event. Offer a one-time approval or deferral too.
Record only actual grants with scope, source and expiry. Follow
[standing permission rules](../../standard.md#standing-permissions-and-finished-work)
and keep tool approvals separate.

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
the work needs them. For an assigned role, use
[workbench-roles](../workbench-roles/SKILL.md).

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
  pending. Name any promised recheck and its stop separately.
  *After retirement*: when to propose archiving it, or why it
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
  routing and checking that would otherwise crowd the lead.
- **Give each chat its assignment.** Name [workbench-roles](../workbench-roles/SKILL.md)
  and the duties it holds. Include the outcome, plan location, delegated
  and reserved decisions, who accepts each result, authorized follow-ups
  and their recipients. Name how a coordinator can reach the lead even
  when idle and where the answer comes back. Flag routes needing approval.
- **Plan for questions.** If workers may need advice later, name the
  planner chat in the plan and keep it open until the work is done.
  For long work, give a trigger such as “Ask if the same check fails
  twice.” The user can relay the question and answer.

Use the settings available in the user's tool. Treat suggested titles,
settings and owners as proposed until confirmed. Creating, messaging,
renaming, transferring or archiving chats requires its own authority:
propose a new title, and apply it only when the user has allowed
renaming and the tool can do it.

## Record the plan

Record the plan when the user agrees to save or asks you to prepare
unattended work. Outside a root, keep ordinary plans in chat. For explicit
unattended preparation, use an existing plan or an established output folder
for this work. Ask where to save if there's no clear, safe place. Don't
create a context root.

In a root, follow [State, logs and tasks](../../standard.md#state-logs-and-tasks).

1. If the area has no `state.md` yet, create it from the selected
   installation’s `templates/header.md` and add an index row. If
   `AGENTS.md` lacks a link to the new state file, add it only when
   authorized. Otherwise report the missing link. Keep the Workbench
   startup pointer intact.

   In `context/README.md` describe the file (“Tasks, owners and
   decisions”). Keep its file status and working links. Put changing
   progress, owners, holds and next actions in the task section alone.
   Fix a misleading row for this plan only if authorized to edit it.
   Otherwise flag it for the writer. Starting a step grants no index edits.
2. Reread the state file. Update the [current record](../../standard.md#current-work).
   Keep plan numbers. Use `Next` for each actionable step or a link
   to it. Link further steps. Keep separate scopes independent. Put
   decisions and what waits under `Waiting for`. Give paused work a
   scoped `Hold`. Check standalone limits before adding new tasks.
   Include the goal, scope, completion check, owner, steps
   (`[ ]` or `[x]`), next action, open questions, risks and what to read.
   Record accepted decisions and reasons once, here or in the indexed
   decisions file. Keep deferred choices open. For chat plans, save the
   shareable roles, labels, return routes, stops and archive advice.
   Save the draft's **Final action owner** line too. Keep private label
   mappings, personal overrides, accounts and messaging grants out of
   shared files.

   Name each step’s worker on its own `Owner:` line and identify the
   writer. Until assigned use `Owner: unassigned`. Neither a proposed
   title nor owning the whole task assigns a step. Where a numbered
   plan already records the worker, point the `Next` owner line to
   that step and check the source. Never copy a changing assignment.
   The owner updates the task's section, unless the plan names a
   coordinator to do it. If whoever updates the record is unavailable,
   ask the user who should do it.

   Update `as-of`. Read back the saved plan. Match progress to actual
   delivery, remaining holds and who acts next. Correct stale lines.
3. Note where to find the plan in the topic log, updating this session's
   entry under the project's log ownership rules. For a new log use
   the selected installation’s `templates/log.md` at `logs/<topic>.md`.
4. Run the selected installation’s `bin/context-lint` on all absolute
   paths you changed. Keep the project scope and any
   [custom budget](../../scripts.md#whats-the-size-budget). Require no
   output and exit 0. Report a failed check before claiming the plan
   is ready.

After saving an agreed readiness step, give one start sentence for the
new chat. End this turn unless the user also explicitly asked you to start.

- **With a context root**
  - Include the actual project-relative state path and heading. Tell the
    new chat to read that section after the required startup checks and
    stop before opening inputs if the file or heading is missing or unreadable.
  - Name the step, recorded owner or `Owner: unassigned`, shared-record
    writer, holds, exact output paths and agreed stop. Apply the
    [pickup rules](../../standard.md#start-a-planned-step) below.
  - Require the new chat to verify every saved requirement and check.
    For an exact output list, account for all paths created, including
    temporary helpers. Verify that only the requested work files remain.
  - If a check fails, leave the step open and report the failure. On
    success, a chat that owns only the step gives the writer the checked
    result and paths. The assigned writer ticks the step, updates the
    next action and logs the verified result under the project’s rules.
    Confirm what the next reader will find. Finish at the agreed stop.
- **Without a context root**
  - After agreement give a copyable brief with inputs, checks, outputs
    and stop. Tell the new chat in the start sentence to use that brief
    and report the verified result in chat.

## While the work goes on

- Check authority, holds and ownership. Start an assigned step immediately.
  If unassigned, record pickup or ask the coordinator once and proceed.
  Tiny independent tasks can report pickup with completion. Stop on
  conflict. Wait for the record before overlapping edits or irreversible
  actions. For a
  [transfer](../workbench-handoff/SKILL.md#pause-confirm-switch), wait for
  the publisher's switch and read it back before acting.
- Tick finished steps and record decisions. Keep holds and promises
  open. Only their own release conditions can end them. If the coordinator owns
  the record, send them the update. Check that the index description
  from startup still fits. Report a mismatch outside your edit scope.
- When the plan changes, edit the affected part of the current section to
  say what is true now. Record the change and its reason in the log.
- [Close each duty](../workbench-roles/SKILL.md#end-an-assignment) at
  its agreed stop, even if other steps remain open.
- Before closing, move surviving obligations to active records and
  link them from affected tasks. Then relabel the finished heading
  (for example `## Done: fit the signal peak (2026-11-12)`), keeping its
  content as dated history. If the old heading is linked, keep its anchor
  above the new heading. To move finished sections out of a crowded state
  file, use the `workbench-maintain` skill.
