---
status: active
topic: plan work across chats and give findings a clear path back
as-of: 2026-11-17 · America/Chicago · model names and effort controls checked
read-when: when planning roles, independent review or a future handoff
superseded-by: —
---

# Planning work across chats

Keep the work in one chat if one owner can do it. A step can have a
decision or two possible outcomes and still belong to the same owner.
Open a second chat when you need a separate assignment, such as an
independent review.

Ask `workbench-plan` to show which chat starts first, what each chat needs,
and where each result goes. Agree to the plan before it is saved. Give a
separate instruction to start the work, or authorize both in one request.
Each suggested title, model and assignment stays proposed until confirmed.

## Choose roles and find your way back

Use only the roles you need. Put **◆** at the start of the full title of
one accountable chat and write **return here** beside the title in the
plan. This is where you bring findings and questions. The title and those
words still work when your tool has no sidebar or chat renaming. Use the
same label in the brief and the task's state section. Keep that session
open or note how to resume it before you open the next one.

Give each chat one assignment with a start condition, a result to return,
a recipient, and a stopping point. Name who fixes findings, who checks the
fix, and who makes the final decision. Use the state file or an agreed
revision to pass shared work. You can paste the brief and bring back the
result yourself when messaging between chats is unavailable. Share only
what the recipient may see. Without a context root, keep the plan and
return instructions in chat and carry the relevant text yourself.

Use [workbench-handoff](skills/workbench-handoff/SKILL.md) when an existing
assignment changes owners. If the accountable assignment itself moves,
move ◆ after confirmed pickup and with authority to rename. When you stop
and resume with the same owner, use
[workbench-refresh](skills/workbench-refresh/SKILL.md).

## Choose a model and effort in your tool

Read the column for the tool you use. These are suggested starting points
for a chat with that assignment. Follow your project's access and privacy
rules, the user's choices, and your organisation and provider settings.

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

Check what your client offers. If a setting is missing, pick an available
model suited to the same kind of work at a supported effort, and state the
choice and reason. If the task requires a particular unavailable setting,
pause that assignment for a decision. Report the requested setting and
what you verified the session used. Say when the effective setting is
unknown. Recheck the table when a client changes its models or controls.

## Example with a fit plot and independent review

Say you want to add a panel below your peak-fit plot showing the observed
count minus the fitted count in each bin. You have already chosen the
background model and saved the fit. Two chats are enough.

| Start when | Suggested title | Assignment and result | Stop when |
|---|---|---|---|
| You approve the plan and ask for the change | `◆ [impl] Update the peak-fit plot` · **return here** | Add the panel and compare the fitted values with the earlier result. Give you the script, plot and check so you can pass them to the reviewer. | The review findings are resolved and you accept the checked plot. |
| You have the saved script, plot and check | `[review] Check the peak-fit plot` | Independently check the bin alignment, the axis labels and units, and the comparison with the earlier fit. Return findings with file references to `◆ [impl] Update the peak-fit plot`. | Findings and any assigned recheck have reached the implementer. |

Once you agree to the plan, ask **◆ [impl] Update the peak-fit plot** to
start the plot change and give you the paths to the script, plot and check.
Open the reviewer in the checkout that has those files. Paste this, filling
in the paths from the implementer's reply.

> Review the change to the peak-fit plot. Read the plot script at `<path>`,
> the plot at `<path>` and the comparison with the earlier fit at `<path>`.
> Check the bin alignment, axis labels and units, and that the fitted
> values agree with the saved result. Keep the project read-only. Give me
> your findings with file references so I can return them to
> ◆ [impl] Update the peak-fit plot.

Return to **◆ [impl] Update the peak-fit plot** and paste the findings or
point to the saved report. The implementer handles fixes. If a fix needs a
recheck, take the updated files back to **[review] Check the peak-fit plot**
and bring its reply to the implementer. You make the final decision on
accepting the plot.

## Close each assignment after its handback

An assignment ends when its stopping point is met. Keep its chat visible
while it owes a result or recheck, or while someone needs it to reach
unfinished work. Before proposing archive, check that the recipient has
the handback and can reach the results and any work still needed, including
uncommitted changes in a worktree. If anything is missing, say what needs
to be saved or acknowledged and leave the chat visible. If your tool has
no archive action, you can stop using the chat once those checks pass.
