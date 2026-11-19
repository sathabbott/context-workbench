---
status: active
topic: plan work across chats and give findings a clear path back
as-of: 2026-11-18 · America/Chicago · chat planning and handback guide revised
read-when: when planning roles, independent review or a future handoff
superseded-by: —
---

# Planning work across chats

Keep the work in one chat if one owner can do it, even if you have a
choice to make along the way. Open a second chat for a separate
assignment, such as an independent review.

Ask your agent to draft the plan with `workbench-plan`. Each suggested
title, model and assignment stays proposed until you confirm it. Tell
the agent when to save the agreed plan and when to start the work. You
can give both instructions in one request.

See how a reviewer returns findings in the [fit plot example](#example-with-a-fit-plot-and-independent-review).
Look up [model and effort suggestions](#choose-a-model-and-effort-in-your-tool)
when you're choosing settings for an assignment.

## Choose roles and find your way back

- **Give each chat one assignment.** Use only the roles you need. You
  can label them in the titles with tags like `[impl]` for the implementer
  and `[review]` for the independent reviewer. Give each chat a *brief*,
  a short assignment that says when to start, what it needs, what to
  return, who receives the result and when to stop. Name who fixes
  findings, who checks the fix and who makes the final decision.
- **Mark where findings and questions go.** Put **◆** at the start of
  the full title of one accountable chat and write **return here** beside
  it in the plan. Use that same full title and label in the brief and
  the task's state section. They work even in a tool without a sidebar
  or chat renaming. Keep the chat open or note how to resume it before
  opening the next one.
- **Pass the work and the reply.** Point to the state file or an agreed
  revision. If the chats can't message each other, paste the brief and
  bring the result back yourself. Share only what the recipient may see.
  If there is no context root, keep the plan and return instructions in
  chat and carry the relevant text yourself.

### Pick up where you left off or transfer the assignment

- **Same owner, fresh session.** Save where things stand, then pick up
  from the saved files with [workbench-refresh](skills/workbench-refresh/SKILL.md).
- **Existing assignment, new owner.** Pause the part that's moving.
  The recipient checks the saved work. The *publisher*, the person or
  chat responsible for updating the task record, verifies the
  acknowledgment and records the switch. The new owner reads back the
  switch before working. If the accountable assignment itself moves,
  move ◆ after confirmed pickup and with authority to rename. Follow
  the full procedure in [workbench-handoff](skills/workbench-handoff/SKILL.md).

## Example with a fit plot and independent review

Say you've chosen a background model and saved the peak fit. Now you want
a panel below the plot with the *residual* in each bin (the observed count
minus the fitted count). One chat updates the plot and another checks it.

| Start when | Suggested title | Assignment and result | Stop when |
|---|---|---|---|
| You approve the plan and ask for the change | `◆ [impl] Update the peak-fit plot` · **return here** | Add the panel and compare the fitted values with the earlier result. Give you the script, plot and check so you can pass them to the reviewer. | The review findings are resolved and you accept the checked plot. |
| You have the saved script, plot and check | `[review] Check the peak-fit plot` | Independently check the bin alignment, the axis labels and units, and the comparison with the earlier fit. Return findings with file references to `◆ [impl] Update the peak-fit plot`. | Findings and any assigned recheck have reached the implementer. |

Once you agree to the plan, ask **◆ [impl] Update the peak-fit plot** to
start the plot change and give you the paths to the script, plot and check.
Open the reviewer in the project folder where it can read those files.
Paste this, filling in the paths from the implementer's reply.

> Review the change to the peak-fit plot. Read the plot script at `<path>`,
> the plot at `<path>` and the comparison with the earlier fit at `<path>`.
> Check the bin alignment, axis labels and units, and that the fitted
> values agree with the saved result. Keep the project read-only. Give me
> your findings with file references so I can return them to
> ◆ [impl] Update the peak-fit plot · **return here**.

Return to **◆ [impl] Update the peak-fit plot** and paste the findings or
point to the saved report. The implementer handles fixes. If a fix needs a
recheck, take the updated files back to **[review] Check the peak-fit plot**
and bring its reply to the implementer. You make the final decision on
accepting the plot.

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

Use these suggestions if you need help picking a setting for the role.
Follow the project's access and privacy rules, the user's choices and
your organisation and provider settings.

Model names and effort controls checked on November 17, 2026 (America/Chicago).

| Role | Codex | Claude Code | Why |
|---|---|---|---|
| `[plan]` scopes the work and proposes steps | GPT-6.2 Sol / Medium | Sonnet 5.5 / `medium` | Combines goals, limits and checks into one usable draft. |
| `[lead]` owns the outcome through blockers | GPT-6.2 Sol / High | Opus 5.5 / `high` | Resolves conflicting evidence and keeps work moving across dependencies. |
| `[coord]` routes and checks agreed assignments | GPT-6 Luna / High | Haiku 5.5 / `low` | Compares bounded status updates with agreed owners, deliverables and next steps. |
| `[impl]` delivers and verifies one piece | GPT-6.2 Sol / Medium | Sonnet 5.5 / `medium` | Handles a scoped change and the checks that go with it. |
| `[review]` independently examines the work | GPT-6.2 Sol / High | Opus 5.5 / `high` | Checks assumptions and looks for missed cases against the requirements. |

- **Codex.** Use the model and reasoning controls in the app or `/model`
  in the interactive CLI. The model IDs are `gpt-6.2-sol` and `gpt-6-luna`.
  [Codex model selection](https://learn.chatgpt.com/docs/models?surface=cli)
- **Claude Code.** Use the model and effort controls in your client. In the
  terminal, use `/model` and `/effort`. On Anthropic's service, the IDs are
  `claude-sonnet-5-5`, `claude-opus-5-5` and `claude-haiku-5-5`.
  [Claude Code model configuration](https://code.claude.com/docs/en/model-config)

1. **Check what your client offers.** Whoever sets up the session picks
   the agreed model and effort in the client. If a suggested setting is
   missing, pick an available model suited to the work at a supported
   effort. State what you picked and why. If the task requires the
   unavailable setting, pause that assignment for a decision.
2. **Check what the session used.** Whoever launches the session checks
   the actual model and effort where the client shows them. Report the
   requested setting and what you verified. Say when the effective
   setting is unknown.

Recheck the table when a client changes its models or controls.
