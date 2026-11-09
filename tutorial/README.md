# Tutorial: a toy analysis across several sessions

You'll analyse a made-up mass spectrum (find the peak's position and width)
with an AI coding agent, over several short sessions. The physics is a
pretext: the point is to see how the Workbench lets each new session, in
either tool, pick up exactly where the last one stopped.

**Before you start:** the Workbench is installed and `install --check`
prints nothing ([Getting started](../getting-started.md), sections 2 and
3). You need Python 3.11 or later.

**How each session works.** Start it in the tutorial folder (`claude` or
`codex`; the first time, the tool asks whether you trust the folder: say
yes). Type the words in **bold**; your agent's wording will differ, but the
outcome described should match. It will ask permission to run scripts:
allow the Workbench's and your analysis scripts. End each session with
`/quit`. If you stop partway, the session headings are your place to come
back to.

## Session 0: make the folder

In a terminal:

```bash
mkdir ~/workbench-tutorial
cd ~/workbench-tutorial
```

The folder is empty on purpose: the next session sets up its context first.

## Session 1: set up the project

*Goal: a workspace with context files, the data, and one rule.*

Start your agent in `~/workbench-tutorial`.

1. **Set up context files for this project. It's a private workspace for a
   toy peak-finding analysis.**

   The agent uses the `workbench-setup` skill. You should end up with
   `AGENTS.md`, `CLAUDE.md`, `context/README.md`, `logs/` and `notes/`, and
   the agent should tell you the lint found nothing.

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

End the session with `/quit`.

## Session 2: plan the analysis

*Goal: an agreed plan, written where the next session will find it.*

Start a new session in the same folder.

1. **Plan the analysis: find the position and width (the Gaussian sigma)
   of the peak in data/spectrum.csv, with uncertainties, and make a plot of
   the fit.**

   The agent uses the `workbench-plan` skill. It may ask a question or two,
   for example which Python packages to use. Then it shows you a draft: a
   goal, how you'll know it's done, and numbered steps.

2. **That looks right; record it.**

   Open `context/README.md`: it now lists a state file (for example
   `context/analysis/state.md`). That file has a section such as
   `## Current: fit the peak` with the steps, each marked `[ ]`.

**About Python packages:** for the fit and the plot the agent will want
`numpy`, `scipy` and `matplotlib`. Let it make a virtual environment in the
project folder (`python3 -m venv .venv`, then
`.venv/bin/pip install numpy scipy matplotlib`). If it suggests
`--break-system-packages`, say no. If it can't download packages (Codex's
default sandbox has no network), run those two commands yourself in a
terminal in the tutorial folder.

End the session.

## Session 3: decide, do the work, record

*Goal: a recorded decision, the first steps done, and a clean handover.*

Start a new session.

1. **Pick up where we left off.**

   Without being told, the agent should name the plan and its first step.
   This is the point of the Workbench: nothing from session 2 was said in
   this conversation.

2. **Which background model should we use for the fit, and why?**

   It should suggest something like a falling exponential.

3. **Use the falling exponential. Record that decision and the reason.**

   The decision appears in the state file (or a decisions file it points
   to), with the reason.

4. **Do the first two steps of the plan.**

   The agent writes and runs the analysis code. If it needs Python
   packages, see *About Python packages* in session 2. Steps that are done are
   marked `[x]` in the state file.

5. **Update the state file and the log before we stop.**

   *Placeholder:* when the Workbench's `workbench-refresh` skill exists, this
   step uses it. Check that the state file names the next step, and that
   `logs/` has an entry for today.

End the session.

## Session 4: switch tools and finish

*Goal: the result, reached by a different tool from the same files.*

If you have both tools, use the other one this time: if you used Claude
Code before, run `codex`, and the other way round. With only one tool, use
it again; the files work the same way.

1. **Pick up where we left off.**

   It should name the same next step the last session left.

2. **Finish the plan.**

   You should end with the fitted position (close to 125 GeV), the width
   (sigma close to 2.5 GeV) with uncertainties, and a plot. The state file
   marks the task done.

End the session.

## Session 5: check and tidy

*Goal: a tidy project whose context lints clean.*

Start a new session.

1. **Check this project's context files.**

   *Placeholder:* this will use the `workbench-check` skill. Until then the
   agent uses `context-files` (*Audit*) and reports what the lint says. A
   clean project prints nothing, or only advisories.

2. **Tidy the state file now that the fit is done.**

   *Placeholder:* this will use the `workbench-maintain` skill. Until then,
   expect the finished section to be relabelled (for example
   `## Done: fit the peak`) or moved out with the `context-files` skill's
   *Reorganise*, and the lint still clean.

3. **Where should a note about trying a different background model go?**

   The `workbench-help` skill answers: reasoning and comparisons go in a
   `reference` file in `context/`, a decision in the state file, and your
   own thoughts in `notes/`.

End the session.

## What you've seen

- Every session started without the last one's conversation and still
  knew the project, because you asked it to pick up and it read the index
  and the state file.
- Decisions and plans live in files, so both tools share them.
- The state file always says what is true now; the log says what happened.

## Start over

Delete the folder and begin again at session 0:

```bash
rm -rf ~/workbench-tutorial
```
