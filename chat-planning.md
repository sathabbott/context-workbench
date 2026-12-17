# Planning work across chats

Keep the work in one chat if one owner can do it, even if you have a
choice to make along the way. The *owner* of a task is the person or chat
responsible for seeing it through. Open a second chat for a separate
assignment, such as an independent review. Name the task’s context
root in the brief. This is the closest folder with the task's context
files and log. Keep private workspace records out of shared review
materials.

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

Check that you can identify both assignments in the plan.

- **◆ [impl] [coord] Update the peak-fit plot · return here**
  - Start when you approve the plan and ask for the change.
  - Keep the plan and log, including the reviewer's pickup and result.
  - Add the panel. Compare the fitted values with the saved result.
    Report the paths to the script, plot and comparison.
  - Fix any problems. Finish when the findings are resolved and you
    accept the checked plot.
- **[review] Check the peak-fit plot**
  - Start when all three files are ready to inspect. Ask the ◆ chat
    to record your pickup before opening them.
  - Check the bin alignment, axis labels, units and comparison with
    the earlier fit. Return findings with file references to the first chat.
  - Finish when the first chat has the findings and any requested recheck.

The labels in brackets are ours. Use them in chat titles if you like.
The ◆ marks the chat you’ll come back to, even if you can’t rename
chats in your tool. A proposed title, model or assignment stays proposed
until you confirm it.

### 2. Make the change and get a fresh pair of eyes

Ask the first chat to save the agreed plan and start when you’re ready.
You can ask for both at once. Once you have the three paths, open
the reviewer in the project folder where it can read those files.
Fill in the paths and heading in this *brief*, the reviewer’s assignment.

> Review the change to the peak-fit plot in the context root `<path>`.
> Follow startup checks, then read the saved assignment at `<path>` under
> `<heading>`. Check its owner and holds. Ask the ◆ chat to record
> your pickup before opening inputs. Ask me to relay the request if
> you cannot reach the ◆ chat. Leave the project files alone.
> Read the plot script at `<path>`,
> the plot at `<path>` and the comparison with the earlier fit at `<path>`.
> Check the bin alignment, axis labels and units, and that the fitted
> values agree with the saved result. Keep the project read-only. Give me
> your findings with file references so I can return them to
> ◆ [impl] [coord] Update the peak-fit plot · **return here**.

### 3. Bring the answer back

Return to **◆ [impl] [coord] Update the peak-fit plot** and paste the findings or
point to the saved report. The implementer handles fixes. If a fix needs a
recheck, take the updated files back to **[review] Check the peak-fit plot**
and bring its reply to the implementer. You make the final decision on
accepting the plot.

[Check whether you can close the chats](#close-each-assignment-after-its-handback).

## Choose roles and find your way back

Skip this section if your two chats are all you need. For larger plans,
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
  - Put **◆** at the start of
    the full title of one accountable chat and write **return here** beside
    it in the plan.
  - Use that same full title and label in the brief and the task's state
    section.
  - They work even in a tool without a sidebar or chat renaming.
  - Keep the chat open or note how to resume it before opening the next
    one.
- **Pass the work and the reply**
  - Point to the state file or an agreed revision.
  - If the chats can't message each other, paste the brief and bring the
    result back yourself.
  - Share only what the recipient may see.
  - If the project has no [context root](getting-started.md#set-up-a-project)
    (the folder that holds its context files), keep the plan and return
    instructions in chat and carry the relevant text yourself.

The role tags are Workbench labels. Type them into a title yourself if
the tool allows it.

| Role | What the chat does |
|---|---|
| `[plan]` | Scopes the work and proposes steps. |
| `[lead]` | Owns the outcome through blockers. |
| `[coord]` | Routes and checks agreed assignments. |
| `[impl]` | Delivers and verifies one piece. |
| `[review]` | Independently examines the work. |

### Pick up where you left off or transfer the assignment

- **Same owner, fresh session**
  - Save where things stand, then pick up
    from the saved files with [workbench-refresh](skills/workbench-refresh/SKILL.md).
- **Existing assignment, new owner**
  - Pause just the part that’s moving. [Try this with four bins](tutorial/README.md#hand-over-the-four-bin-check).

For a transfer, name one *publisher*, the person or chat responsible for
updating the task record.

1. The publisher records the pending transfer. The old owner stays named
   and pauses that part of the work.
2. The intended recipient checks the saved work and acknowledges this attempt.
3. The publisher verifies the evidence and records the switch.
4. The recipient reads back the switch before starting.

If the accountable assignment moves, move ◆ only after confirmed pickup
and with permission to rename. [Full handoff procedure](skills/workbench-handoff/SKILL.md)

## Close each assignment after its handback

An assignment ends when its stopping point is met. Keep its chat visible
while it owes a result or recheck, or while someone needs it to reach
unfinished work.

Before you archive a chat or suggest archiving it, check that the
recipient has the *handback* (the note returning the result) and can reach
the results and any work still needed, including uncommitted changes in a
worktree. If anything is missing, say what needs to be saved or
acknowledged and leave the chat visible. If your tool has no archive
action, you can stop using the chat once those checks pass.

## Choose a model and effort in your tool

[Models and efforts](models-and-efforts.md) has the suggested setting for
each [role](#choose-roles-and-find-your-way-back) in three presets, and
shows how to keep your own preset as a personal rule. A personal preset
wins over the guide's tables. Follow the project's access and privacy
rules, the user's choices and your organisation and provider settings.

1. **Check what your tool offers.** Choose the agreed model and effort
   when you open the chat. If a required setting is unavailable,
   pause the assignment for a decision. If a suggested setting is
   unavailable, choose one suited to the work and say why.
2. **Check what the session used.** Whoever starts the chat should
   check the model and effort where the tool shows them. Report what
   was requested and what you could verify. Say when the actual
   setting is unknown.

### If you need the model names

These model IDs go with the November 19, 2026 examples. We checked
the providers’ documentation on December 11, 2026. Your account may
offer different models. The [settings guide](models-and-efforts.md#2-set-it-in-your-tool)
walks you through the controls.

- **Codex**
  - Use the model and reasoning controls in the app or `/model` in the
    terminal. The examples use `gpt-6.2-astra`, `gpt-6.2-sol` and
    `gpt-6-luna`.
    [Codex model selection](https://learn.chatgpt.com/docs/models?surface=cli)
- **Claude Code**
  - Use the model and effort controls in your client. In the
    terminal, use `/model` and `/effort`. On Anthropic's service, the IDs are
    `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5` and
    `claude-haiku-5-5`.
    [Claude model IDs](https://platform.claude.com/docs/en/about-claude/models/overview) · [Claude Code model configuration](https://code.claude.com/docs/en/model-config)
