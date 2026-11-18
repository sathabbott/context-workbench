---
name: workbench-handoff
description: Transfer an existing assignment or continuing role to another chat or person. Use when someone takes over current work, when ownership is disputed, or when you need to brief an owner, return a result or send a material change to an assignment. Use workbench-refresh for one person's own work in a fresh session, and workbench-plan to choose owners for future work.
---

# Hand work to another chat

You can paste a short note into a second chat in the same tool and bring its
reply back. If “start a fresh chat” is ambiguous, ask whether an assigned role
is moving or whether anyone or any job still sends work or results to the old
chat. Either case calls for a handoff.

**Reading back a switch as the successor?** Open the task section in its
own read-only call and wait for the result. Verify the completed attempt,
your name as owner, the cleared pending line and any remaining holds.
Only then issue a separate call for the first authorized task action.
Reading the task data in the same command skips that decision.

## Withdraw a transfer or recover its notice

When the user asks about a withdrawal, start here and finish the reply
here. Read the task section and its log. Match the owner, attempt label
and saved version there. Leave the task's data and analysis alone.
Choose the matching case before writing any notice.

- **Absent or conflicting record.** Tell the user which attempt you
  could not verify and ask where it was saved. That is the whole reply.
  Leave the files alone and give them nothing to forward, including a
  substitute brief or a precautionary message to the other chat.
- **Matching transfer still pending.** Only its publisher can record an
  authorized withdrawal. Keep the current owner and other holds. In the
  same task edit, clear the pending transfer, mark its acknowledgment
  expired and mark the notice as awaiting delivery. Read the edit back,
  log the withdrawal once with the attempt label and lint the changed paths.
- **Matching withdrawal already recorded.** Preserve that withdrawal and
  its original log entry. Check the task record for confirmation from the
  recipient, delivery route or user. If delivery was confirmed, report
  that result. Otherwise delivery is unverified, including when the old
  log says “notice in reply.”

For a verified withdrawal with delivery outstanding, use an authorized
route or give the user a notice to carry. Name the recipient, withdrawn
attempt and current owner. Tell the user delivery is still pending.
Returning the text proves only that the user has a copy. When the route
or user later confirms receipt, record that in the task section and lint
the change. Leave the earlier log entry as written.

## Pause, confirm, switch

1. **Pause and save the slice you're moving.** Find the context root and the
   task's current section. If you're moving only part of a task, give that
   slice its own section so the rest keeps its owner. Agree on one writer
   for the section, called the publisher. Use the outgoing owner unless the
   project already has a publisher or the user designates another authorized
   one. At a safe point the outgoing owner stops new actions on that slice.
   The publisher follows the recording steps in
   [Refresh → Save](../workbench-refresh/SKILL.md#save-before-stopping-or-starting-fresh)
   to record the result, unfinished work, holds and first next step. Keep the
   owner named and add a visible pending line with the scope, stop, intended
   recipient and a version that identifies the saved inputs and results,
   including relevant uncommitted changes. Give each attempt a fresh label
   such as `transfer 1`. Use a new label if a withdrawn or superseded
   transfer is proposed again, even with the same people and files. Lint
   the changed paths.
2. **Ask the intended recipient to check and reply.** Send the project and
   task, the state and result locations and version, the current and proposed
   owners, what's unfinished or held, how to check any unknown outcome, and
   what comes first. The recipient opens the intended project or worktree,
   checks the result against its source without changing files or running
   anything that writes outputs, and quotes the pending line, scope, holds
   and next action in its reply, including the current attempt label. It
   stays read-only. You confirm which chat
   replied, or the publisher verifies it through a supported, authorized
   route. Verify the actual chat or person. A label or forwarded reply alone
   leaves the transfer pending. Other recipients stay idle on this task.
3. **Switch once, then read it back.** Just before editing, the publisher
   rereads the task section and checks the actual recipient, saved inputs and
   results, version, stop, scope, instructions and authority against the
   acknowledgment.
   If something relevant changed, update the pending version and note and
   get a fresh acknowledgment, keeping the work stopped.
   Verify any [routes that can still send work to the old owner](exceptions.md#when-work-or-routing-is-still-active)
   before switching. In a single edit, name the confirmed owner and clear the
   pending line. Read the task section back to verify. Record the transfer
   once in the dated topic log entry with the attempt label and a pointer
   to the task section. Keep the completed label beside the new owner so
   an interrupted log write can be checked. Use
   `templates/log.md` in the Workbench installation if you need a log, then
   lint the changed paths. Pass the verified switch to the new owner. They
   read it back from the state file before acting, within the authority and
   holds already in force. The earlier acknowledgment checked the pending
   record. Claim a readback of the completed switch only after it happens.

Use shareable labels in project files. Carry private identifiers, paths and
grant details only through an appropriate route. See [chat roles, where to return and when to archive](../../chat-planning.md).
The installed reference is at `~/.agents/context-workbench/chat-planning.md`.
For an interrupted switch or a running job, see [what to check before continuing](exceptions.md).

## Hand over a fit

**Before** · In `context/state.md` under *Fit*

> Owner: count chat. Publisher: count chat. Four bins from 110–114 GeV in `data/spectrum.csv` total 1,930 events (fit r2). Fit and background choice pending.
>
> Handoff pending (transfer 1, fit r2) · Count chat stopped on the fit. Proposed owner: fit chat.

**Paste in the fit chat**

> Take over the toy spectrum fit after the switch. Read *Fit* (fit r2) in `context/state.md` and check the saved four-bin count against `data/spectrum.csv`. Count chat is the owner and publisher. The fit and background choice are pending. No interrupted actions. First check the fit range and ask me to choose a background.

**Bring back this reply and confirm which chat sent it**

> Handoff pending (transfer 1, fit r2) · Count chat stopped on the fit. Proposed owner: fit chat. I checked the four bins and found 1,930 events. The fit and background choice are pending. I'll check the fit range and ask about the background after I read back the switch.

**After** · In the same *Fit* section

> Owner: fit chat (transfer 1 complete). Publisher: count chat. Four bins from 110–114 GeV in `data/spectrum.csv` total 1,930 events (fit r2). Fit and background choice pending.

Count chat reads this back and logs `Transfer 1, fit r2 moved from count chat to fit chat (context/state.md#fit)` once. Fit chat opens the state file and checks the new owner and cleared pending line before it starts.

## Send a brief, return a result or report a change

> For [person or chat]. [What changed]. Check [evidence]. Please [reply or next step].

For a material assignment change, the publisher updates the existing task
section before notifying the affected owner. Record uncertain delivery as
pending. Use the task section to confirm who owns the work. Ordinary status
needs a simple reply.

For a cross-tool request, offer the copyable brief. The switch needs its own
authorized procedure and verified access by the recipient. Outside a context
root, offer that same brief and point to any existing authorized ownership
record. If there is none, leave reassignment pending and explain what's
missing. Use `workbench-setup` only if the user asks for project setup.
