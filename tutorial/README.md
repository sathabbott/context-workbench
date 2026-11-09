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
outcome described should match. It may ask permission to run scripts and
to read files outside the folder: allow it for the Workbench's own scripts
and files (in `~/.agents/context-workbench`) and for your analysis scripts.
End each session with `/quit`. If you stop partway, the session headings
are your place to come back to.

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

End the session with `/quit`.

## Session 2: plan the analysis

*Goal: an agreed plan, written where the next session will find it.*

First, set up Python for the analysis yourself, in a terminal (not in the
agent):

```bash
cd ~/workbench-tutorial
python3 -m venv .venv
.venv/bin/pip install numpy scipy matplotlib
```

This makes a separate Python environment in the folder `.venv`, holding
the packages the fit needs; pip ends by listing what it installed
(`Successfully installed …`). You do this rather than the agent because an
agent's sandbox often can't download packages (Codex's can't, by default).
On Debian or Ubuntu, if `python3 -m venv` says it needs the `python3-venv`
package, install that package first.

Then start a new session in the same folder.

1. **Plan the analysis: find the position and width (the Gaussian sigma)
   of the peak in data/spectrum.csv, with uncertainties, and make a plot of
   the fit. Use the Python in .venv, which has numpy, scipy and
   matplotlib.**

   The agent uses the `workbench-plan` skill. It may ask a question or two
   first. Then it shows you a draft: a goal, how you'll know it's done,
   numbered steps, and any open questions with its recommendation for
   each. It doesn't write anything yet.

2. **That looks right, but leave the background model open for now;
   record it.**

   Agreeing to the draft accepts its recommendations, except what you
   leave open or change. Open the state file (`context/README.md` lists
   it, for example `context/analysis/state.md`): it now has a section
   such as `## Current: fit the peak` with the steps, each marked `[ ]`,
   the choices you agreed recorded as decisions, and the background model
   listed as an open question.

End the session.

## Session 3: decide, do the work, record

*Goal: a recorded decision, the first steps done, and a clean handover.*

Start a new session.

1. **Pick up where we left off.**

   Without being told, the agent should name the plan, its first step,
   and the open question about the background model.
   This is the point of the Workbench: nothing from session 2 was said in
   this conversation.

2. **Which background model should we use for the fit, and why?**

   It should suggest something like a falling exponential.

3. **Use the falling exponential. Record that decision and the reason.**

   The decision appears in the state file (or a decisions file it points
   to), with the reason.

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
it again; the files work the same way.

1. **Pick up where we left off.**

   It should name the same next step the last session left.

2. **Finish the plan.**

   You should end with the fitted position (close to 125 GeV), the width
   (sigma close to 2.5 GeV) with uncertainties, and a plot. The state file
   marks the task done (for example `## Done: fit the peak (2026-11-12)`).

End the session.

## Session 5: check and tidy

*Goal: a tidy project whose context lints clean.*

Start a new session.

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

## Start over

Delete the folder and begin again at session 0:

```bash
rm -rf ~/workbench-tutorial
```
