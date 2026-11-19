# Tutorial: a toy analysis across several sessions

You'll analyse a made-up mass spectrum (find the peak's position and width)
with an AI coding agent, over several short sessions. The physics is a
pretext: the point is to see how the Workbench lets each new session, in
either tool, pick up exactly where the last one stopped.

**Before you start:** the Workbench is installed and `install --check`
prints nothing ([Getting started](../getting-started.md), sections 2 and
3). You need Python 3.11 or later.

## Session 0: make the folder

In a terminal:

```bash
mkdir ~/workbench-tutorial && cd ~/workbench-tutorial
```

The folder is empty on purpose: the next session sets up its context first.
If the folder already exists, see [Start another attempt](#start-another-attempt)
to make a fresh one and keep the old one.

**How each session works.** Open your agent in the tutorial folder. In a
terminal, run `claude` or `codex`. In an app, select the folder when you
open a chat. If it asks whether you trust the folder you just made, say
yes.

Run the code blocks in your **terminal**. Send the **bold prompts** in
your **agent chat**. Your agent's wording will differ, but the outcome
described should match. If it asks for permission to use the Workbench's
scripts and files (in `~/.agents/context-workbench`), allow it. Allow
analysis scripts when you've asked the agent to run the analysis.
To end a terminal chat, type `/quit`. In an app, leave the chat and
start a new one. Return to the same tutorial folder each time.

## Session 1: set up the project

*Goal: a workspace with context files, the data, and one rule.*

Start your agent in the tutorial folder. In chat:

1. **Set up context files for this project. It's a private workspace for a
   toy peak-finding analysis.**

   The agent uses the `workbench-setup` skill. You should end up with
   `AGENTS.md`, `CLAUDE.md`, `context/README.md`, `logs/` and `notes/`
   (perhaps also a first state file under `context/` and a log), and the
   agent should tell you the lint found nothing.

2. **Run python3 ~/.agents/context-workbench/tutorial/make-data.py here.**

   You should see `wrote data/spectrum.csv: 80 bins, 21500 events`. The
   file has one row per 1 GeV bin from 100 to 180 GeV: `mass_low`,
   `mass_high`, `count`.

3. **Add a rule to AGENTS.md: data/spectrum.csv is raw data and must never
   be modified.**

   Open `AGENTS.md` yourself and find the rule. Rules live there, because
   it's the file every session reads first.

4. **Where do things stand?**

   It should say the project is set up and no analysis has started.

End the session.

## Session 2: plan the analysis

*Goal: an agreed plan, written where the next session will find it.*

First, set up Python for the analysis yourself, in a terminal (not in the
agent):

```bash
cd ~/workbench-tutorial &&
  python3 -m venv .venv &&
  .venv/bin/pip install numpy scipy matplotlib
```

This makes a separate Python environment in the folder `.venv`, holding
the packages the fit needs; pip ends by listing what it installed
(`Successfully installed …`). You do this rather than the agent because an
agent's sandbox often can't download packages (Codex's can't, by default).
On Debian or Ubuntu, if `python3 -m venv` says it needs the `python3-venv`
package, install that package first.

Then start a new session in the same folder. In chat:

1. **Use the workbench-plan skill. Draft a plan for the peak fit and show it to me before you run any
   analysis code or change any files. I want the position and width
   (Gaussian sigma) of the peak in data/spectrum.csv, with uncertainties,
   and a plot of the fit, using the Python in .venv (numpy, scipy,
   matplotlib). List the choices I need to make, such as the background
   model, with your recommendation for each, then wait for my reply.**

   The agent may ask a question before it drafts. Look for the goal,
   steps, how you'll know the fit is finished, and choices for you. Your agent may recommend a background
   model. You still get to choose it. At this point there should be no
   fitted numbers or plot. If you see either, follow
   [If your agent starts the fit early](#if-your-agent-starts-the-fit-early).

2. **That looks right, but leave the background model open for now. Record
   the plan in the state file, then stop. Don't start the fit.**

   Agreeing to the draft accepts its recommendations, except what you
   leave open or change. Open the state file (`context/README.md` lists
   it, for example `context/analysis/state.md`). Look for unchecked steps,
   the choices you agreed to, and the background model listed as open.
   Check `logs/` for the entry recording the plan. If a detail is missing,
   ask the agent to record it before you close the chat. If it kept other
   choices open or listed a choice as both decided and open, send this in chat.

   **I accepted every recommendation except the background model. Record
   the accepted choices as decisions and leave only the background model
   open. Keep the fit for the next session.**

### Try another chat or a step while you're away

These are optional. You can skip straight to [Session 3](#session-3-decide-do-the-work-record)
with the background model still open.

- **Plan a second opinion.** Ask “How should I split this up if another
  chat checks my fit plot?” Look for the chat that owns the fit, the one
  that checks it, and where you bring the findings back.
  [See the two-chat example](../chat-planning.md#example-with-a-fit-plot-and-independent-review).
- **Try a handoff.** Give one chat a small task separate from the fit:
  “Count the events in the four bins from 110 to 114 GeV. Save the count
  and leave its independent check for another chat.” Those four bins
  total 1,930 events. If you later choose a different fit range, check the
  count over the bins in that range.
  Ask “Help me hand the count check to another chat.” Use the [four-bin handoff example](../skills/workbench-handoff/SKILL.md#hand-over-a-fit)
  to see how the two chats confirm a transfer. The example moves a fit.
  For this exercise, name just the count check as the task to transfer.
  Your fit still waits for Session 3.
- **Get one step ready to run while you're away.** Send “Prepare a step
  that summarizes the spectrum and plots its bin counts. Use the CSV and
  Python from this project. Leave the background open and stop before the
  fit. Show me the plan and wait.” Check that the plan names the input,
  two new output paths, and where the agent will stop. If the CSV is
  missing, restore it and ask the agent to recheck. Once the step is ready,
  send “I agree. Save just that step and give me the start sentence.”
  Check the state file for the saved step and its stopping point.

For the last option, open a new chat in this project and send the start
sentence when you want it to run. It should point to the saved task
heading, name the two output files and say how to check them before
marking the step complete. Open the two new files, compare
the summary against the CSV, and check that the background choice is still
open in the state file. Session 3 is where you choose that model.

### If your agent starts the fit early

Press Esc in the terminal or use the stop button in the app. If it already saved
fit results, a plot, or a background choice you hadn't made, keep this
folder and [start another attempt](#start-another-attempt). If it hasn't
saved those, start a fresh chat in the same folder. Send the planning
prompt again and wait for the draft before approving any work. Check
the draft as in step 1 of [Session 2](#session-2-plan-the-analysis),
then continue with step 2.

End the session.

## Session 3: decide, do the work, record

*Goal: a recorded decision, the first steps done, and a clean handover.*

Start a new session in the same folder. In chat:

1. **Pick up where we left off. Tell me where things stand and what comes
   next. Wait for me before running analysis or changing files.**

   Without being told, the agent should name the plan, its first step,
   and the open question about the background model.
   This is the point of the Workbench: nothing from session 2 was said in
   this conversation.

2. **Which background model should we use for the fit, and why?**

   Read its reasoning. It may suggest a different model. For this
   exercise, choose the falling exponential used to generate the toy data.

3. **Use the falling exponential. Record that decision and the reason.**

   The decision appears in the state file (or a decisions file it points
   to), with the reason.

### Optional: pause before the fit

If you want to try stopping in the middle, send this in chat now, before
doing the next two steps:

**Update the state file and the log before we stop. Leave the fit for the
next session.**

- Before you leave, open `context/README.md` and follow its link to the
  state file. Check that it records or links to the falling exponential
  decision and that the fit is still ahead. Look in `logs/` for today's
  entry, then end the chat.
- When you're ready, open a fresh chat in the **same folder** and send
  this prompt.

  **Pick up where we left off. Tell me where things stand and what comes
  next. Wait for me before running analysis or changing files.**

  Compare the reply with the saved state. It should name the falling
  exponential and the next step toward the fit. Keep this chat open to
  [continue the plan](#continue-the-plan-and-save).

### Continue the plan and save

If you skipped the pause, stay in the chat where you chose the background.

4. **Do the next two steps of the plan.**

   The agent does them: where a step needs code, it writes the code and
   runs it with `.venv/bin/python`. Steps that are done are marked `[x]` in
   the state file.

5. **Update the state file and the log before we stop.**

   The agent uses the `workbench-refresh` skill. Check that the state file
   names the next step, and that `logs/` has an entry for today. The agent
   ends by telling you what to say in the next session.

End the session.

## Session 4: switch tools and finish

*Goal: the result, reached by a different tool from the same files.*

If you have both tools, use the other one this time: if you used Claude
Code before, run `codex`, and the other way round. With only one tool, use
it again; the files work the same way. Open the same tutorial folder and
send these prompts in chat:

1. **Pick up where we left off. Tell me where things stand and what comes
   next. Wait for me before running analysis or changing files.**

   It should name the same next step the last session left.

2. **Finish the plan.**

   You should end with the fitted position (close to 125 GeV), the width
   (sigma close to 2.5 GeV) with uncertainties, and a plot. The state file
   marks the task done (for example `## Done: fit the peak (2026-11-12)`).

End the session.

## Session 5: check and tidy

*Goal: a tidy project whose context lints clean.*

Start a new session in the same folder. In chat:

1. **Check this project's context files.**

   The agent uses the `workbench-check` skill and reports in plain words
   what needs attention. A tidy project has no problems, and perhaps a few
   advisories.

2. **Tidy the state file: move the finished fit into a history file.**

   The agent uses the `workbench-maintain` skill. The finished section
   moves, word for word, to a new file in the area's `old/` folder (for
   example `context/analysis/old/`) marked `status: history`, and the
   index (`context/README.md`) covers it. The state file keeps a short
   summary of the result with a link to that file, and the lint stays
   clean.

3. **I want to write up a comparison of an exponential and a polynomial
   background, and I have some rough thoughts of my own about it. Where
   should each go?**

   The agent answers, usually with the `workbench-help` skill: the
   comparison and its reasoning go in a file of their own in `context/`
   marked `status: reference` and listed in `context/README.md`; your
   rough thoughts go in `notes/`, which stays private. If the comparison
   leads to a decision, that goes in the state file.

End the session.

## What you've seen

- Every session started without the last one's conversation and still
  knew the project, because you asked it to pick up and it read the index
  and the state file.
- Decisions and plans live in files, so both tools share them.
- The state file always says what is true now; the log says what happened.

## Start another attempt

Keep your first folder with its data and notes. In a terminal, make a new
folder with a name you haven't used yet:

```bash
mkdir ~/workbench-tutorial-2 && cd ~/workbench-tutorial-2
```

If that name is taken too, pick a different one. Go to
[Session 1](#session-1-set-up-the-project) and use your new folder for the
rest of the tutorial. In Session 2, replace `~/workbench-tutorial` in the
`cd` command with the path to your new folder.
