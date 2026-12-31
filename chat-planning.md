# Planning work across chats

Keep one chat when one *owner* can finish the task. Open a fresh chat
for a separate assignment such as independent review. The *context
root* is the nearest enclosing folder with a Workbench
`context/README.md`. [Set up a project](setup.md) if you need one.

## Example with a fit plot and independent review

You have a saved peak fit. You want a panel showing each *residual*
(observed count minus fitted count). The first chat changes the plot.
A fresh chat checks it against the saved fit.

### 1. Ask for a plan

> **You** · Use workbench-plan to plan the residual panel and a separate
> review. Show who does what, where findings go and when each chat
> stops. Wait for my reply.

**Agent** · I propose two assignments. Bring findings back to this chat.

<details>
<summary>What should the plan assign?</summary>

- **◆ [impl] [coord] Update the peak-fit plot · return here**
  - Start when asked. Save the plan. Name the reviewer when assigning
    the check and record the result.
  - Add the panel. Keep the original fit. Save the old and new fitted
    values and the observed, fitted and plotted residual values by bin.
    Report the script, plot and comparison paths.
  - Fix findings and stop when you accept the checked plot.
- **[review] Check the peak-fit plot**
  - Check the saved step and holds when asked. Start if assigned to
    you. If unassigned, ask ◆ once to record you and proceed. A tiny
    independent check can report pickup with its result.
  - Check the plot and comparison against the saved fit. Stop when
    the ◆ chat receives the findings.

</details>

The model settings, titles and assignments are proposals until you approve them.

### 2. Make the change and get a fresh pair of eyes

Ask the first chat to save the agreed plan and make the change. Once
you have the files, have it fill in the review *brief* (the assignment).
Check the placeholders and what you may share. Open a fresh chat in
the project folder containing the saved work.

> **You** · Review the residual panel in `<context root>`. Follow project
> startup and use `workbench-roles` for review. Find the step in
> `<assignment file>` under `<task heading>`. Stop before opening inputs
> if the step is missing, held, disputed, in transfer or owned by someone else.
>
> **◆ [impl] [coord] Update the peak-fit plot · return here**
>
> Keep the review read-only. If assigned to you, start now. If unassigned,
> ask ◆ once to record you and start without waiting. For a tiny independent
> check, you can report pickup with the result.
>
> Check `<script>`, `<plot>` and `<comparison>` against `<saved fit>`.
> Verify observed minus fitted by bin, bin alignment, labels, units and
> unchanged fitted values. Return a verdict, findings with file references
> and any missing evidence for the ◆ chat. Stop when it receives them.

### 3. Bring the answer back

Take the findings to the ◆ chat for fixes. That ends this review.
If you want a second check, assign it for the revised plot. You decide
whether to accept the plot.
[Check when you can close the chats](#close-each-assignment-after-its-handback).

## Choose roles and find your way back

Skip the table if the two-chat review covers your work. Without a
context root, keep the plan in chat and carry the relevant text yourself.

- **Give each chat a brief**
  - Name its start condition, inputs, output, recipient and stopping
    point. Name who fixes findings, who checks fixes and who decides.
    You can combine leading and coordinating. Keep review independent.
- **Mark the accountable chat**
  - Use **◆** and **return here** in the plan, brief and task record.
    These labels also work when your tool can’t rename chats. Rename
    only with permission. Use a shareable label for a private title.
- **Make the work reachable**
  - Note how to resume the chat. Point to the state file or agreed
    revision. Relay replies yourself if needed. Keep private records
    out of shared review materials.

Use these optional Workbench tags for chat titles.

| Role | Duty |
|---|---|
| `[plan]` | Set the scope and propose steps. |
| `[lead]` | Own the outcome through blockers. |
| `[coord]` | Route and check agreed assignments. |
| `[impl]` | Deliver and verify one piece. |
| `[review]` | Check the work independently. |

## Pick up where you left off or transfer the assignment

- **Same owner**
  - [Save and resume](skills/workbench-refresh/SKILL.md) with
    `workbench-refresh`. See [everyday use](use-it.md).
- **A second opinion**
  - [Assign a review](#example-with-a-fit-plot-and-independent-review).
    The original owner keeps the task.
- **A new owner**
  - Pause the part that’s moving. [Try it with sample B](tutorial/README.md#hand-over-sample-b)
    or [hand over the whole fit](skills/workbench-handoff/SKILL.md#hand-over-a-fit).

Name a *publisher* to update the task record. With no agreed ownership
record, leave the transfer pending.

1. The publisher records a [`Hold`](standard.md#current-work) with the
   pending transfer, fresh label, saved version, recipient, scope and stop.
   The old owner stays named and pauses that part.
2. Name the source and exact read-only check. The recipient returns
   what they checked, the pending line, scope, holds and next action.
3. The publisher verifies who replied and that the evidence still
   matches. If it changed, keep the pause and get a new acknowledgment.
   Otherwise record the new owner and completed label and clear the
   pending line in one edit.
4. The recipient reads the recorded switch before starting. Other
   holds still apply.

Move ◆ after the switch only if the whole assignment moved.
[Full handoff procedure](skills/workbench-handoff/SKILL.md#pause-confirm-switch)

## Close each assignment after its handback

A *handback* returns the result to its recipient. The writer records
who received it and who’s next, or “none”. A promised recheck stays
open until it’s done or you release it.

**Another project** · A reviewer promised to check your revised plot.
You’ve decided to leave it out of your talk.

> **You** · End the plot review. Cancel the recheck. Keep the talk on hold.

**Agent** · I updated the task and log. No further plot checks.
The talk still needs your approval.

Check the saved task. If the update didn’t stick, other chats may still
send requests. Archive only after all duties end and recipients can
reach the results, including unsaved work. An agent needs your permission
to archive a chat.

## Choose a model and effort in your tool

Use [settings by role](models-and-efforts.md#optional-settings-when-you-split-the-work)
or [your own preset](models-and-efforts.md#optional-your-own-preset),
which takes precedence. Follow project, organization and provider rules.

1. Choose the agreed model and effort at startup. If a required
   setting is unavailable, pause for a decision. For a suggestion,
   choose a suitable available setting and explain why.
2. Report the requested settings and what the session actually used.
   Say when you couldn’t verify a setting.

### If you need the model names

Check [your tool’s controls](models-and-efforts.md#2-set-it-in-your-tool).
For a command that takes a model ID, look up the exact ID for your account.

[Find help](help.md)
