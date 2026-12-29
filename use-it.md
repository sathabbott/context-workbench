<a id="use-your-own-work"></a>

# Use it day to day

Follow one small task from the first question to the finished slide, then
use the same prompts on your own work.

[Try the example](#before-you-start) · [Just show me what to ask](#what-to-ask) · [My agent is blocked](#if-the-agent-is-blocked)

## Before you start

You have a talk on Friday. On Monday you made Figure 3. On Tuesday someone
fixed the way you count events. Can you still show it?

The names and numbers are made up. The files are real, so you can check
every answer.

1. Open a terminal in your [practice folder](setup.md). To read along
   without installing anything, open the files on GitHub instead.
2. Copy the example into it. For a project installation, copy from
   `.agents/context-workbench/example`. Already have a `friday-talk`
   folder? Keep it, copy to a new name and use that name below.

   ```bash
   cp -R ~/.agents/context-workbench/example friday-talk
   ```

   `No such file or directory`? With a project installation, use the
   `.agents/context-workbench/example` path from this step. Otherwise your
   copy of Workbench is older than this example. Make a `friday-talk`
   folder, open each file below, choose **Download raw file** and move it
   into the folder.

| File | What’s in it |
|---|---|
| [`events.csv`](example/events.csv) | One row per recorded event in samples A and B. Some events appear twice. |
| [`run.log`](example/run.log) | What ran on Monday and Tuesday. |
| [`slides.md`](example/slides.md) | Slide 4. Figure 3 is the small table on it. |

Your agent will word things differently. Compare the facts and the files.

<a id="1-check-a-plot"></a>

## 1. Ask before you change anything

Open a new chat in the practice folder.

> **You** · Look in `friday-talk`. Can I show Figure 3 on Friday? Tell me
> what you checked. Leave the files alone.

**Agent** · Not as it is. `run.log` says Figure 3 was made on Monday,
before the counting fix. The caption says repeated events were removed,
but these numbers still include them. I can update the slide with new
counts for both samples.

**Check it** · Open `run.log`. Tuesday’s test covered sample A only and
made no figure. Your agent may already give you new counts. You’ll check
those in the next step.

<a id="2-same-chat--check-one-sample"></a>

## 2. Change the plan

The agent is ready to redo everything. You know something it doesn’t.
Your colleague Mia hasn’t decided whether to keep sample B.

> **You** · Not yet. Mia is still deciding whether we keep sample B.
> What can we finish without that?

**Agent** · Sample A. I can count it both ways and save the result.
B and the slide can wait.

> **You** · Just sample A for now. Save its old and new counts in
> `friday-talk/counts.csv`. Leave B and the slide alone.

**Agent** · A goes from 42 to 39. Three events were in the file twice.

**Check it** · Count sample A yourself.

```bash
awk -F, '$1 == "A" { rows++; if (!seen[$2]++) events++ } END { print rows, events }' friday-talk/events.csv
```

Expect `42 39`. Then open `counts.csv` and look for A only. If B is there
or the slide changed, ask the agent to show you what it did and undo it.

## 3. Save before you stop

> **You** · Save where we are before I stop. Figure 3 stays out of the
> talk until Mia decides about B.

**Agent** · I saved the counts, the hold and the next step in the state
file, and added an entry under `logs/`.

**Check it** · The *state file* says where the work stands. Yours may be
`context/state.md` or in a folder for the talk, so follow the link in
`context/README.md`. Look for three things.

- Sample A is done, with a link to `counts.csv`.
- Figure 3 is on hold.
- The next step is waiting for Mia.

Anything missing? Ask the agent to add it.

The state file covers this task. For something every chat should know, ask
for a rule.

> **You** · Add a rule to `AGENTS.md` that `friday-talk/events.csv` is raw
> data and must never be changed.

Check the rule in `AGENTS.md`. Then close the chat.

<a id="3-new-chat--same-folder-and-branch"></a>

## 4. Pick up tomorrow

Open a **new chat in the same folder**. Don’t explain the task again.

> **You** · Where did we leave off on Friday’s talk?

**Agent** · Sample A is counted, 42 before the fix and 39 after.
Figure 3 is on hold until Mia decides about sample B.

If the reply misses the hold or the counts, ask which file it read and
point it to the state file.

## 5. Finish it

> **You** · Mia says keep B. Count it the same way and add it to
> `counts.csv`. Then update the numbers on slide 4. Show me what changed.

**Agent** · B goes from 57 to 51. Slide 4 now says 39 and 51. The caption
is correct now, so I left it alone. Figure 3 can go back in the talk.

**Check it** · Run the command from step 2 with `"B"` in place of `"A"`.
Expect `57 51`. Compare both numbers with the slide.

> **You** · Looks right. Mark this done and save.

That’s the everyday routine. You asked, checked, changed the plan, stopped and
came back without repeating yourself.

<a id="optional-review"></a>

## What to ask

Use your own words. If you know which *skill* you want, you can name it.
Skills are instructions your agent loads for a particular job.

| You want to… | Try asking… | Skill |
|---|---|---|
| Get a quick answer | “What is this folder for? Does anything still use it? Leave it alone.” | None needed |
| Pick up where you stopped | “Where did we leave off on the talk?” | `workbench-refresh` |
| Save your place | “Save where we are before I stop.” | `workbench-refresh` |
| See a plan first | “Show me a plan and wait.” | `workbench-plan` |
| Get a second opinion | “You’re the independent reviewer. Does `counts.csv` support slide 4? Leave the files alone.” | `workbench-roles` |
| Give a task to another chat | “Help me hand just the sample B count to another chat.” | `workbench-handoff` |
| Find where something goes | “Where do my rough notes go?” | `workbench-help` |
| Check the project files | “Check this project’s context files. Leave them as they are.” | `workbench-check` |
| Tidy up finished work | “Move the finished talk into history.” | `workbench-maintain` |
| Start another project | “Set up this folder with Workbench.” | `workbench-setup` |

If the answer is all you need, you can stop there. Most questions don’t
need a plan, a reviewer or a second chat.

## If the agent is blocked

- **It isn’t allowed to run a command or open a file**
  - Stop the work that needs it. Fix the access or [get help](help.md).
    Don’t have the agent look for a way around it.
- **You already know about a restriction**
  - Say so in your first message. Run `pwd -P` in the project folder and
    paste the result. If you have to run Git through a script, give its
    path too.

[Plan a review](chat-planning.md) · [Practice across chats](tutorial/README.md) · [Find help](help.md)
