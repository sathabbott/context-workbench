---
name: workbench-plan
description: Draft and save a plan for a task, including how to split work across future chats, assign roles and reviewers, choose models, or order dependent steps. Also use when the user asks to get a task ready to run while away or asks how much of a plan can run without them. Use workbench-setup for setup or migration, workbench-refresh for same-owner pickup, and workbench-handoff to transfer an existing assignment. Planning leaves live coordination to separately authorized work.
---

# Plan a piece of work

**A draft stays in chat.** From the first tool call, use only the read-only
root lookup and the reads needed to draft. Wait for agreement before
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

Use the optional sections below only when their triggers apply. For an
ordinary plan, keep to the draft above.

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

## Get a task ready to run while the user is away

Use this route when the user asks to prepare a task or asks whether the rest
of a plan can run without them. A new task uses the same draft and agreement
above. On an existing plan, the readiness check is also a draft. Report
what you found in chat and wait for agreement on the proposed update before
checking off a prerequisite, editing the task section or writing a log entry.
An earlier agreement to the original plan does not approve these changes.

For either draft, stay within the user's named outputs. If a header answers
the readiness question, read just that header and stop. Leave data rows,
counts, scripts and plots for the authorized work. If the user asked for
transient code, keep it transient when the work starts. End a ready draft
by asking whether to save the proposed step. Give its start sentence only
after approval and saving (or after agreement in a folder without context files).

1. Find the first decision or approval the user must make. Check only the
   prerequisites that can change what is ready. Use the smallest authorized,
   read-only check in the intended session when possible, such as reading
   an input header. If the header establishes readiness, stop reading there.
   Leave counts, fits and plots for the authorized analysis. Leave a
   dependency open if checking it would start the
   work or need a new grant. If they will launch in another session, name
   what is still unverified there.
2. Recommend a bounded choice for each consequential decision the user can
   make now. Keep routine choices within scope. Identify what can finish
   independently of an open choice, what to check and save, where to stop,
   and what would unblock the rest.
3. Present your readiness findings in chat. Say what you checked, what is
   ready and what still needs the user. If every step is blocked, explain
   how to restore the prerequisite and ask for a recheck. End there,
   without a start sentence. If a step is ready, ask for agreement on
   its scope and stop. Wait here before saving a new or revised plan.
4. On agreement, save only the agreed changes using the steps below.
   Give the user a separate start sentence for the ready step, naming the
   task, outputs and stopping point. For example, “Run the spectrum-summary
   step in our peak-fit plan. Save the summary and plot, then stop before
   fitting.” With no context root, put the agreed inputs, checks, outputs
   and stop in a copyable brief. End the turn after saving and giving
   the sentence. Begin work when the user instructs you to start. They
   may explicitly approve the plan and start the work in one message.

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

## While the work goes on

- Tick steps as they finish; record decisions where they belong as soon as
  they are made.
- When the plan changes, edit the affected part of the current section to
  say what is true now. Record the change and its reason in the log.
- When the task is done, say so in the section and relabel its heading (for
  example `## Done: fit the signal peak (2026-11-12)`), keeping its content
  as dated history. To move finished sections out of a crowded state file,
  use the `workbench-maintain` skill.
