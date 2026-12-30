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

To withdraw a transfer, recover its notice or confirm delivery, follow
[Withdraw a transfer or recover its notice](exceptions.md#withdraw-a-transfer-or-recover-its-notice).

## Check a request

Before sending an assignment, reminder, relay or recheck, match it to
the current task in the agreed copy and the latest applicable decision.
Without a root use the agreed handback. Check the duty, recipient,
revision, exact follow-up, holds and permission to share. One read can
cover a batch while those facts stay unchanged. A simple reply to the
current requester needs no extra lookup.

- **Sender** · Route by request facts alone, without opening the work.
  Checking a result needs its own assignment, such as a coordinator’s
  handback check. Inspect or change a queue only with permission.
- **Recipient** · Independently check the same facts and your access
  before opening inputs or acting, even on queued work.

Skip stale requests. Never ask a chat to act on an
[ended assignment](../workbench-roles/SKILL.md#end-an-assignment).
A wake, old brief or new duty in that chat cannot revive it. Report
unresolved routes. Hold unclear requests and ask the user once.
Don’t guess a replacement,
broadcast, repeat an uncertain send or start a reply loop.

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
With a personal installation, use
`~/.agents/context-workbench/chat-planning.md`. With a
[project installation](../workbench-setup/SKILL.md#personal-and-project-installations),
use the project’s copy and pass `--within <project folder>` to each
context script.
For an interrupted switch or a running job, see [what to check before continuing](exceptions.md).

## Hand over a fit

Here the fit chat takes over the **whole fit**. The person running the
analysis still chooses the background. To transfer just part of a task,
see [Hand over sample B](../../tutorial/README.md#hand-over-sample-b).
**Before** · In `context/state.md` under *Fit*

> Owner: count chat. Publisher: count chat. Four bins from 110–114 GeV in `data/spectrum.csv` total 1,930 events (fit r2). Fit and background choice pending. After the switch, check the fit range and ask the user to choose the background.
>
> Handoff pending (transfer 1, fit r2) · Count chat stopped on the fit. Proposed owner: fit chat.

**Paste in the fit chat**

> Take over the toy spectrum fit after the switch. Read *Fit* (fit r2) in `context/state.md` and check the saved four-bin count against `data/spectrum.csv`. Count chat is the owner and publisher. The fit and background choice are pending. No interrupted actions. Stay read-only and acknowledge this attempt. Wait until you’ve read back the recorded switch before checking the fit range and asking me to choose a background.

**Example only. Bring back the fit chat’s actual reply and confirm which chat sent it.**

> Handoff pending (transfer 1, fit r2) · Count chat stopped on the fit. Proposed owner: fit chat. I checked the four bins and found 1,930 events. The fit and background choice are pending. I'll check the fit range and ask about the background after I read back the switch.

Count chat verifies the recipient and rechecks the evidence and routes in
[step 3](#pause-confirm-switch) before recording the switch.

**After** · In the same *Fit* section

> Owner: fit chat (transfer 1 complete). Publisher: count chat. Four bins from 110–114 GeV in `data/spectrum.csv` total 1,930 events (fit r2). Fit and background choice pending. After the switch, check the fit range and ask the user to choose the background.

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
