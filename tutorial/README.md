# Tutorial: a toy analysis across several sessions

You'll analyse a made-up mass spectrum (find the peak's position and width)
with an AI coding agent, over several short sessions. The physics is a
pretext: the point is to see how the Workbench lets each new session, in
either tool, pick up exactly where the last one stopped.

**Before you start:** the Workbench is installed and `install --check`
prints nothing ([Getting started](../getting-started.md), sections 2 and
3). You need Python 3.11 or later; the agent may also want `numpy`,
`scipy` and `matplotlib` for the fit and plot, which it will ask about.

Each session below says what to type (in **bold**) and what you should see.
Your agent's wording will differ; what matters is the outcome described.
If you stop partway, the session headings are your place to come back to.

## Session 0: make the project

In a terminal:

```bash
mkdir ~/workbench-tutorial
cd ~/workbench-tutorial
python3 ~/.agents/context-workbench/tutorial/make-data.py
```

You should see `wrote data/spectrum.csv: 80 bins, 21500 events`. The file
has one row per 1 GeV bin from 100 to 180 GeV: `mass_low`, `mass_high`,
`count`. Treat it as raw data you must never change.

## Session 1: set up context files

Start your agent in `~/workbench-tutorial` (`claude` or `codex`).

1. **Set up context files for this project. It's a private workspace for a
   toy peak-finding analysis.**

   The agent uses the `workbench-setup` skill. You should end up with
   `AGENTS.md`, `CLAUDE.md`, `context/README.md`, `logs/` and `notes/`, and
   the agent should tell you the lint found nothing.

2. **Add a rule to AGENTS.md: data/spectrum.csv is raw data and must never
   be modified.**

   Open `AGENTS.md` yourself and find the rule. Rules live there, because
   it's the file every session reads first.

3. **Where do things stand?**

   It should say the project is set up and no work has started yet.

End the session.

## Session 2: plan the analysis

Start a new session in the same folder.

1. **Plan the analysis: find the position and width of the peak in
   data/spectrum.csv, with uncertainties, and make a plot of the fit.**

   The agent uses the `workbench-plan` skill. It may ask a question or two
   (for example, which fit model or which Python packages to use). Answer
   them, then read its draft: a goal, how you'll know it's done, and
   numbered steps.

2. **That looks right; record it.**

   Open `context/` and find the state file the agent wrote (for example
   `context/analysis/state.md`). It has a section such as
   `## Current: fit the peak` with the steps, each marked `[ ]`.

End the session.

## Session 3: do the work, record decisions

Start a new session.

1. **Pick up where we left off.**

   Without being told, the agent should name the plan and its first step.
   This is the point of the Workbench: nothing from session 2 was said in
   this conversation.

2. **Do the first two steps.**

   The agent writes and runs the analysis code. Along the way it, or you,
   will choose a model for the background (a falling exponential is a good
   choice). Then say:

3. **Record why we chose that background model.**

   The decision appears in the state file (or a decisions file it points
   to), with the reason. Steps that are done are marked `[x]`.

*Placeholder:* when the Workbench's `workbench-refresh` skill exists, this
session ends with it. Until then, finish with:

4. **Update the state file and the log before we stop.**

   Check that the state file names the next step, and that `logs/` has an
   entry for today.

## Session 4: switch tools and finish

If you have both tools, use the other one this time. If you used Claude
Code before, run `codex`, and the other way round.

1. **Pick up where we left off.**

   The other tool reads the same files and should name the same next step.

2. **Finish the plan.**

   You should end with the fitted position (close to 125 GeV), the width
   (close to 2.5 GeV) with uncertainties, and a plot. The state file marks
   the task done.

## Session 5: check the project's context

1. **Check this project's context files.**

   *Placeholder:* this will use the `workbench-check` skill. Until then the
   agent uses `context-files` (*Audit*) and reports what the lint says. A
   clean project prints nothing, or only advisories.

2. **Where should a note about trying a different background model go?**

   The `workbench-help` skill answers: reasoning and comparisons go in a
   `reference` file in `context/`, a decision in the state file, and your
   own thoughts in `notes/`.

## What you've seen

- Every session started from nothing and still knew the project, because
  the agent read `AGENTS.md`, `context/README.md` and the state file first.
- Decisions and plans live in files, so both tools share them.
- The state file always says what is true now; the log says what happened.

## Start over

Delete the folder and begin again at session 0:

```bash
rm -rf ~/workbench-tutorial
```
