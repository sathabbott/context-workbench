# Planning work across chats

Keep the work in one chat if one owner can do it, even if you have a
choice to make along the way. The *owner* of a task is the person or chat
responsible for seeing it through. Open a second chat for a separate
assignment, such as an independent review. In the assignment, name the
task’s *context root*, the nearest enclosing folder with a Workbench
`context/README.md`. [No context root yet?](#choose-roles-and-find-your-way-back)
Keep private workspace records out of shared review materials.

| What do you need? | Where to start |
|---|---|
| A fresh look at my result | [Try a two-chat review](#example-with-a-fit-plot-and-independent-review) |
| The same work after a break | [Save your place](getting-started.md#when-work-spans-sessions) |
| A different owner for an existing task | [Transfer the assignment](#pick-up-where-you-left-off-or-transfer-the-assignment) |
| Settings for each role | [Choose a model and effort](#choose-a-model-and-effort-in-your-tool) |

## Example with a fit plot and independent review

Say you’ve saved a peak fit. You’d like a panel below the plot showing
the *residual* in each bin, the observed count minus the fitted count.
One chat changes the plot. Another checks it. Adding the panel shouldn’t
change your fit.

### 1. Ask for a plan

> Use workbench-plan to plan the residual panel and an independent
> check. Show me which chat does what, where I bring the findings and
> when each chat can stop. Wait for my reply.

Look for both assignments. The ◆ marks where to return. Our optional
title tags say who makes the change (`[impl]`), coordinates it (`[coord]`)
and checks it independently (`[review]`). You can use the plan even if
you can’t rename chats. Titles, settings and assignments are proposals
until you confirm them.

- **◆ [impl] [coord] Update the peak-fit plot · return here**
  - Start when you approve the plan and ask for the change.
  - Keep the plan and log, including the reviewer's pickup and result.
  - Add the panel. Save a comparison showing the original and new
    fitted values, and each bin’s observed count, fitted count and plotted
    residual. Keep the original fit for the reviewer. Report the paths to
    the script, plot and comparison.
  - Fix any problems. Finish when the findings are resolved and you
    accept the checked plot.
- **[review] Check the peak-fit plot**
  - When I ask you to review the saved files, ask the ◆ chat to record
    your pickup before opening them.
  - Check the subtraction, bin alignment, labels, units and fitted values
    against the saved fit. Return your findings with file references for
    the first chat.
  - Finish when the first chat has the findings and any requested recheck.

### 2. Make the change and get a fresh pair of eyes

Ask the first chat to save the agreed plan. When you’re ready, ask it
to make the change and fill in this *brief*, the assignment for the
reviewer. You can ask for both steps at once. Keep private paths in a
private chat. Open a fresh chat in the project folder that holds the
saved work. Check every placeholder before sending the brief.

> Review the peak-fit plot in `<context root>`. Follow the project’s
> startup checks and use `workbench-roles` for independent review. Find
> the review step in `<assignment file>` under `<task heading>`. Stop
> before opening inputs if the step is missing, held, being transferred
> or owned by someone else.
>
> Before opening inputs, ask ◆ [impl] [coord] Update the peak-fit plot
> to record your pickup. If you can’t contact that chat directly, ask me
> to relay the request. Keep the review read-only. The implementation
> stays with its owner.
>
> Check `<plot script>`, `<new plot>` and `<comparison>` against
> `<saved fit>`. Check the bins, labels and units. Verify observed minus
> fitted in each bin and check that the fitted values haven’t changed.
> If evidence is missing, tell me what you couldn’t check.
>
> Give me your verdict and findings with file references, then stop
> unless I ask for a recheck. I’ll take your reply to
> ◆ [impl] [coord] Update the peak-fit plot · **return here**.

### 3. Bring the answer back

Return to **◆ [impl] [coord] Update the peak-fit plot** and paste the findings or
point to the saved report. The implementer handles fixes. If a fix needs a
recheck, take the updated files back to **[review] Check the peak-fit plot**
and bring its reply to the implementer. You make the final decision on
accepting the plot.

[Check whether you can close the chats](#close-each-assignment-after-its-handback).

## Choose roles and find your way back

If the project has no context root, keep the plan and return instructions
in chat and carry the relevant text yourself. Or
[set up a project](getting-started.md#set-up-a-project).

Skip the role table if your two chats are all you need. For larger plans,
start with the results you need and work back to the assignments.

- **Give each chat a clear assignment**
  - Use only the roles you need. One chat can lead and coordinate.
    Keep independent review separate. Role tags in titles are optional.
  - Give each chat a brief that says when to start,
    what it needs, what to return, who receives the result and when to
    stop.
  - Name who fixes findings, who checks the fix and who makes the final
    decision.
- **Mark where findings and questions go**
  - Mark the accountable chat’s title with **◆** and **return here**
    in the plan and brief. If there’s a task record, use the same label
    there. If the title is private, use a shareable label throughout and
    keep the actual title in your private notes. The label works even
    if the tool can’t rename chats.
  - Keep the chat open or note how to resume it before opening the next
    one.
- **Pass the work and the reply**
  - Point to the state file or an agreed revision.
  - If the chats can't message each other, paste the brief and bring the
    result back yourself.
  - Share only what the recipient may see.
| Role | What the chat does |
|---|---|
| `[plan]` | Scopes the work and proposes steps. |
| `[lead]` | Owns the outcome through blockers. |
| `[coord]` | Routes and checks agreed assignments. |
| `[impl]` | Delivers and verifies one piece. |
| `[review]` | Independently examines the work. |

## Pick up where you left off or transfer the assignment

- **Same owner, fresh session**
  - Save where things stand, then pick up
    from the saved files with [workbench-refresh](skills/workbench-refresh/SKILL.md).
- **Want a second opinion?**
  - [Assign a review](#example-with-a-fit-plot-and-independent-review).
    Keep the original owner.
- **Existing assignment, new owner**
  - Pause just the part that’s moving.
    [Hand over only the four-bin check](tutorial/README.md#hand-over-the-four-bin-check)
    or see [how the whole fit changes hands](skills/workbench-handoff/SKILL.md#hand-over-a-fit).

For a transfer, name one *publisher*, the person or chat responsible for
updating the task record. If there’s no agreed ownership record, leave
the transfer pending.

1. The publisher records the pending transfer with a fresh label and the
   saved version. The old owner stays named and pauses that part of the work.
2. The intended recipient checks the saved result against its source without
   changing anything. They reply with the pending line, scope, holds and next action.
3. The publisher confirms who replied and checks that the evidence still
   matches. If it changed, keep the pause and get a new acknowledgment.
   Otherwise record the new owner and completed label and clear the
   pending line in one edit.
4. The recipient reads the switch in the task file before starting.
   Keep any other holds.

Move ◆ only if responsibility for the whole assignment moves, and only
after the switch. Keep it in place for a partial transfer. Rename a chat
only with permission. [Full handoff procedure](skills/workbench-handoff/SKILL.md#pause-confirm-switch)

## Close each assignment after its handback

An assignment ends when its stopping point is met. Keep its chat visible
while it owes a result or recheck, or while someone needs it to reach
unfinished work.

Before you archive a chat or suggest archiving it, check that the
recipient has the *handback* (the note returning the result) and can reach
the results and any work still needed, including uncommitted changes in a
worktree. If anything is missing, say what needs to be saved or
acknowledged and leave the chat visible. An agent needs permission to
archive a chat. If your tool has no archive action, you can stop using
the chat once those checks pass.

## Choose a model and effort in your tool

See [settings by role](models-and-efforts.md#optional-settings-when-you-split-the-work)
and [your own preset](models-and-efforts.md#optional-your-own-preset).
A personal preset takes precedence over the guide. Respect the user’s
choices, project access and privacy rules, and what your organisation
and provider allow.

1. **Check what your tool offers.** Choose the agreed model and effort
   when you open the chat. If a required setting is unavailable,
   pause the assignment for a decision. If a suggested setting is
   unavailable, choose one suited to the work and say why.
2. **Check what the session used.** Whoever starts the chat should
   check the model and effort where the tool shows them. Report what
   was requested and what you could verify. Say when the actual
   setting is unknown.

### If you need the model names

Check [the controls in your tool](models-and-efforts.md#2-set-it-in-your-tool).
If a command needs a model ID, look up the exact name your provider
offers for your account.
