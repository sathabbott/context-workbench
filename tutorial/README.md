# Tutorial: a toy analysis across several sessions

You'll fit a peak on a made-up mass spectrum. The experiment within the
experiment is to close the chat that helped you plan the fit, open a blank
one, and ask what you still have to decide. Can it find the open question
in your project folder?

- **Read along.** Follow the bold chat prompts and the checks beneath them.
  You can see how the fit goes from a question to a result without installing
  anything. Watch what happens to the background model between
  [planning the fit](#session-2-plan-the-analysis) and [picking it up](#session-3-decide-do-the-work-record).
- **Run the analysis.** You need Python 3.11 or later, Claude Code or Codex,
  and a Workbench install that passes `install --check` for the tool you plan
  to use. [Check your setup](../getting-started.md#2-before-you-start), then
  [make the practice folder](#session-0-make-the-folder).
- **Coming back?** Open the same folder. [Find your place](#find-your-place)
  from the files you saved.

## Session 0: make the folder

Choose a place where your agent may work. In your terminal, make a new practice folder there. For example:

```bash
mkdir ~/workbench-tutorial && cd ~/workbench-tutorial
```

If the folder already exists, stop here and [choose a new name](#start-another-attempt). The command above only changes directories when it creates the folder.

**Project-only Codex on Linux?** Some Linux sandboxes show an empty `.git` directory in a plain folder, which stops setup. Use a fresh Git repository for this tutorial. First, check where you are:

```bash
pwd -P
git rev-parse --show-toplevel
```

Continue only if the first command prints the new practice folder you just created and the second reports `not a git repository`. If Git prints a path, choose a fresh folder outside that checkout. Once both checks match, run `git init` in the new folder. You do not need to publish it.

**Project-only agent?** From the practice folder follow [Install inside one project](../getting-started.md#install-inside-one-project), then come back here for Session 1. Keep the default *project skills only* for this tutorial. For personal wiring, skip this installation step.

Before the first chat, check that your agent can run Python under its
access rules. If its usual Python lives outside those rules, use the
project-local instructions below.

The practice folder starts without analysis files on purpose: the next session sets up its context first.

- **In your terminal**, run the shell code blocks. Start a chat here with
  `claude` or `codex`, or open this folder in your local desktop app.
- **In your chat**, send the prompts in bold. Compare the reply and the
  files with the check under each prompt. If a check fails, tell the agent
  what you found before moving on.
- **At a permission prompt**, check the folder, file or command. The
  Workbench scripts live in the checkout you chose, under `.agents/context-workbench` for project-only setup. Approve an
  analysis command when it matches the step you asked to run.
- **At “End the session,”** type `/quit` in a terminal chat or leave the
  conversation in your app. Start the next chat in this same practice folder.

### Prepare Python inside the project

Skip this if the agent can already run your chosen Python. If you use
`uv`, the following commands download a Python for your platform,
create the tutorial environment and set its paths in your current
terminal. Run them yourself before opening the chat. In a Git practice
project, add `/.workbench-tmp/` and `/.venv/` on separate lines in the
project's `.gitignore` so the runtime stays out of Git. [Installing Python with uv](https://docs.astral.sh/uv/guides/install-python/)

```bash
project="$(pwd -P)"
export UV_PYTHON_INSTALL_DIR="$project/.workbench-tmp/python"
uv python install 3.13 --no-bin
base="$(uv python find --managed-python --system 3.13)"
"$base" -m venv "$project/.venv"
export PATH="$project/.venv/bin:$PATH"
export TMPDIR="$project/.workbench-tmp/tmp" MPLCONFIGDIR="$project/.workbench-tmp/mpl"
mkdir -p "$TMPDIR" "$MPLCONFIGDIR"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'from pathlib import Path; import sys; print(Path(sys.executable).resolve(), sys.base_prefix, sep="\n")'
```

Both paths should be inside the practice folder. For this recipe, start
`claude` or `codex` from this terminal. **Repeat the Python check in the
chat before setup** so you know which interpreter its shell actually
starts. If either path is outside the project, correct the session's
environment before running the Workbench scripts. Keep `.workbench-tmp/python`
when clearing temporary files. The tutorial environment uses that interpreter.
If the project already contains
these environments, init will ask you to confirm the applicable
earlier changes before recording the adoption checkpoint.

## Session 1: set up the project

Start a chat in the practice folder. This session gives you a spectrum to
fit and one rule that protects your data. *Context files* are the plain
files where a project keeps its rules, decisions and progress for agents
to read.

1. **Set up context files for this project. It's a private workspace for a
   toy peak-finding analysis.**

   Look for `AGENTS.md`, `CLAUDE.md`, `context/README.md`, `logs/` and
   `notes/`. Setup may also create a *state file*, which says where the
   work stands, and a log entry for this chat. You can continue without
   those two. The setup chat should report that its file check (the
   *lint*) passed.

   **Before step 2**, look for `data/spectrum.csv` in this folder. If it's
   already there, skip to step 3. The generator writes over an existing CSV.

2. **Run the selected Workbench checkout’s `tutorial/make-data.py` here with Python. For a project installation, use `python3 .agents/context-workbench/tutorial/make-data.py`.**

   You should see `wrote data/spectrum.csv: 80 bins, 21500 events`. The
   file has one row per 1 GeV bin from 100 to 180 GeV: `mass_low`,
   `mass_high`, `count`.

3. **Add a rule to AGENTS.md: data/spectrum.csv is raw data and must never
   be modified.**

   Open `AGENTS.md` yourself and find the rule. Future chats working here
   need to know which file is your raw input.

4. **Where do things stand?**

   It should say the project is set up and no analysis has started.

End the session.

## Session 2: plan the analysis

You have data and a rule for handling it. This session leaves a plan on
disk with one decision deliberately open for the next chat.

In **your terminal**, open the practice folder you actually made. Run
`pwd` and check the path, especially if this is your second attempt.
Install the fit packages in that folder's own Python environment.
If you prepared project-local Python in Session 0, the environment
already exists. Run only the second command using that `.venv`.

```bash
python3 -m venv .venv &&
  .venv/bin/python -m pip install numpy scipy matplotlib
```

- Look for pip to finish successfully. If you already installed the packages
  here, you can check them with
  `.venv/bin/python -c 'import numpy, scipy, matplotlib'`. A quiet exit is fine.
- Do the installation yourself because an agent may lack network access.
  If Debian or Ubuntu reports that `venv` is missing, install the
  `python3-venv` package for your Python and try again.
- **Project-only sessions.** Give the agent access to the in-project
  Python when it runs Workbench scripts too. Put temporary files and
  plotting caches in private project directories. For example, create
  `.workbench-tmp/tmp` and `.workbench-tmp/mpl`, then set `TMPDIR` and
  `MPLCONFIGDIR` to those absolute paths in the agent's environment.
  Set `PYTHONDONTWRITEBYTECODE=1`. Check the paths in that environment.

  ```bash
  .venv/bin/python -c 'import sys, numpy, scipy, matplotlib; print(sys.executable, sys.base_prefix, numpy.__file__, scipy.__file__, matplotlib.__file__, sep="\n")'
  ```

  Every printed path should be inside the project, including the base Python.

Then start a new session in the same folder. In chat:

1. **Use the workbench-plan skill. Draft a plan for the peak fit and show
   it to me before you run any analysis code or change any files. I want
   the position and width
   (Gaussian sigma) of the peak in data/spectrum.csv, with uncertainties,
   and a plot of the fit, using the Python in .venv (numpy, scipy,
   matplotlib). List the choices I need to make, such as the background
   model, with your recommendation for each, then wait for my reply.**

   The chat may ask you a question first. Look for a draft in the reply
   with steps, a finish condition and choices for you. A recommendation
   leaves the background model yours to decide. Check the practice folder
   for a fit script or plot and the chat for fitted numbers. If the agent
   started work, [stop it here](#if-your-agent-starts-the-fit-early).

2. **That looks right, but leave the background model open for now. Save
   the plan in the state file with me as the fit owner across chats.
   Stop there. Don't start the fit.**

   - Open the *state file*, which says where the work stands now. It is
     listed in `context/README.md` (it might be
     `context/analysis/state.md`). Look for yourself as the fit owner,
     unchecked steps, your accepted choices, and the background model marked **open**.
   - Find the entry in `logs/` that records where the plan lives.
   - If the chat left other recommendations open or also marked the
     background as decided, send this correction before you leave.

     **I accepted every recommendation except the background model. Record
     the accepted choices as decisions and leave only the background model
     open. Keep the fit for the next session.**

End the session. Go straight to [Session 3](#session-3-decide-do-the-work-record)
to see what a blank chat can recover. If you'd like to try a second chat
or prepare a small job **while the background is still open**, this is
the [entry point for those optional exercises](#try-another-chat-or-a-step-while-youre-away).

## Session 3: decide, do the work, record

Open a **new chat** in the same folder. See whether it can find the
question you left open before you give it your answer.

1. **Pick up where we left off. Tell me where things stand and what comes
   next. Wait for me before running analysis or changing files.**

   Compare the reply with your saved plan. Does it name the next step and
   the still-open background model? You didn't tell this chat either one.
   If they are missing, follow `context/README.md` to the state file and
   ask the chat to read its fit section before doing any analysis.

2. **Which background model should we use for the fit, and why?**

   Read its reasoning. It may suggest a different model.

3. **Use a falling exponential because that's how the toy background was
   generated. Record that choice and reason in the project.**

   Open the state file or its linked decisions file. Find the falling
   exponential and the reason you chose it.

### Optional: pause before the fit

**Continuing now?** [Go to step 4](#continue-the-plan-and-save) in this
chat.

**Want to try stopping in the middle?** Send this in chat now, before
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
If you're returning in a fresh chat, send the [pickup prompt](#session-3-decide-do-the-work-record)
first and check that it finds the saved background choice.
If the fit is already the next unchecked step, go straight to step 5.

4. **Do the next preparation step in our plan if it is still needed. Use
   .venv/bin/python for analysis code. Stop before fitting the peak and
   leave the fit for the next chat.**

   Check the preparation result and find the completed step in the state
   file. The fit should still be waiting for you.

5. **Update the state file and the log before we stop.**

   Check that the state file names the next step toward the fit and that
   `logs/` has today's entry. You'll use that next step to check the pickup.

End the session.

## Session 4: switch tools and finish

Your state file should now name the background and the remaining fit work.
You still own the fit. See whether another tool can pick up where you stopped.

If you have both tools, use the other one this time: if you used Claude
Code before, run `codex`, and the other way round. With only one tool, use
it again; the files work the same way. Open the same tutorial folder and
send these prompts in chat:

1. **Pick up where we left off. Tell me where things stand and what comes
   next. Wait for me before running analysis or changing files.**

   It should name the same next step the last session left.

2. **Run the remaining steps in the fit plan. If a step needs my decision,
   leave the fit open and ask me. Mark it done when the work and my decisions
   are complete.**

   - **If the chat pauses**, find the open question in the state file.
     For example, if the fitted width changes with the background model,
     review the comparison. Send your answer and the request below in one message.

     **Save my decision before continuing. Save the results, link to them
     from the log, and leave the fit open so I can check them.**
   - **When the results are ready**, follow the links from the log or find
     the results in the fit's state file. Check that they reflect your
     decision. Open the plot and find both estimates with uncertainties.
     The toy generator put the peak at 125 GeV with a
     Gaussian width of 2.5 GeV. If the fit is still open and you have
     no decisions left, say **Mark the fit done and keep the log links
     to the results working.**

End the session.

## Session 5: check and tidy

You have a finished fit. Now try finding the result after the detailed
record moves out of the active state file.

Start a new session in the same folder. In chat:

1. **Check this project's context files.**

   Read the report for problems and advisories. An advisory may just ask
   you to look at a file. A clean lint tells you the files are well formed.

2. **Tidy the state file: move the finished fit into a history file.**

   Follow the link from the short result in the state file. It should
   take you to the finished fit section, word for word, in the area's
   `old/` folder and marked `status: history`. Check that the index covers
   the new file and that the chat reports a clean lint.

3. **I want to write up a comparison of an exponential and a polynomial
   background, and I have some rough thoughts of my own about it. Where
   should each go?**

   Look for two homes in the answer. The comparison belongs in an indexed
   `context/` file marked `status: reference`. Your rough thoughts belong
   in the private `notes/` folder. If you choose a model based on the
   comparison, record the decision in the state file.

End the session.

<a id="what-youve-seen"></a>

## Take the routine to your own project

If you could find the fit from a fresh chat, you already know the daily
routine. [Set up your own project](../getting-started.md#set-up-a-project)
or [start with an inventory](../getting-started.md#migrate-an-existing-project)
if you already have notes and instructions you want to keep.

## Find your place

If you've set up the project, open `context/README.md` for the path to
your state file. The fit and the optional exercises have separate task
sections. Find the one you want to pick up.

| What you find in the practice folder | Where to pick up |
|---|---|
| Empty folder, or only some setup files | [Set up the project](#session-1-set-up-the-project). Keep an existing `data/spectrum.csv` and skip its generator. |
| CSV, raw-data rule in `AGENTS.md`, and no saved fit plan | [Plan the analysis](#session-2-plan-the-analysis). |
| Saved fit plan with the background model open | [Ask a fresh chat what you still have to decide](#session-3-decide-do-the-work-record). |
| Pending transfer on the **count check** | [Finish that handoff](#hand-over-the-four-bin-check), or ask its *publisher* (the chat that records the transfer) to record an authorized withdrawal. The count check stays paused until the record changes. |
| A saved spectrum-summary step with no verified outputs | [Return to the saved step](#prepare-one-step-to-run-while-youre-away). Use its start sentence only if you want it to run and its checks still pass. |
| Falling exponential recorded, fit still ahead | [Continue the plan and save](#continue-the-plan-and-save). If you already saved this stopping point to switch tools, [open Session 4](#session-4-switch-tools-and-finish). |
| Session 4 paused with a fit decision for you | [Return to the open question](#session-4-switch-tools-and-finish). The plot may already be on disk. |
| Results saved, fit still open for your review | [Check the results and close the fit](#session-4-switch-tools-and-finish) before tidying. |
| Fitted position and width with uncertainties, saved plot, fit marked done | [Check and tidy](#session-5-check-and-tidy). |

## Try another chat or a step while you're away

Each exercise uses the **saved Session 2 plan with the background still
open**. If you've already chosen a background, use a [fresh practice
folder](#start-another-attempt) for that exercise. Keep your finished fit.

### Plan a second opinion

With the open plan on disk, ask a chat in this folder.

**How should I split this up if another chat checks my fit plot? Show me
the proposed roles and wait.**

Look for who will own the fit, who will check the plot once it exists,
and where you'll take the findings. Leave the chats proposed. The
[worked plot review](../chat-planning.md#example-with-a-fit-plot-and-independent-review)
shows what you can do once you have a saved fit. Return to
[Session 3](#session-3-decide-do-the-work-record).

### Hand over the four-bin check

With the fit plan saved and its background open, start a chat in the same
tool and folder for a small assignment. The four bins here have fixed
edges regardless of the range you eventually fit.

**Already see a pending transfer?** Use its existing label and the two
chats it names. Resume at step 3 if the recipient still owes its reply,
or step 4 if you already have that reply. While the transfer is pending,
the named recipient may verify the count when asked. The owner stays paused.

1. **Count the events in the four bins of data/spectrum.csv whose mass_low
   values are 110, 111, 112 and 113 GeV. Save the preliminary count in a
   separate count-check task section. Own that check for now and leave
   it open for another chat to verify independently. Leave the fit and
   its background choice alone.**

   Look for **1,930 events**, that chat named as owner, and independent
   verification still to do. You can add the four counts yourself directly
   from the CSV.

2. **Help me hand just the count check to another chat in this tool.
   Be the publisher of the transfer.** The *publisher* is the one chat
   that records the switch. Find the pending transfer in the count-check
   section. It should name the current owner, proposed recipient and
   attempt label (a short name for this try at the transfer). Work on that
   slice pauses here. The publisher gives you a handoff note to paste
   into the recipient chat.

3. Open the intended recipient chat in the **same tool and folder**.
   Give it the handoff note and ask it to verify the saved count and
   acknowledge this attempt. Look for its own four-bin result, the
   pending label and what it will do after the switch.

4. Bring the reply back to the publisher and confirm which chat sent it.
   Check the count-check section for the new owner, completed attempt and
   cleared pending line. Look in the log for one record of the transfer.
   Ask the recipient to **read back the recorded switch before finishing
   the check**. If the transfer is still pending, only the publisher can
   record a verified switch or an authorized withdrawal.

Return to [Session 3](#session-3-decide-do-the-work-record) for the
original fit. Its background should still be yours to choose.

### Prepare one step to run while you're away

With an open background choice, the CSV and `.venv` in place, use a chat
in the tutorial folder. For a first run, choose this exercise when the two
output filenames below are unused. **Already saved the step?** Read that
section in your state file. If it is unstarted, pick up at step 3 with
its start sentence. If a previous run left an output behind, ask the chat
to check what finished before you decide whether to continue.

1. **Prepare a step that summarizes data/spectrum.csv in spectrum-summary.txt
   and plots its bin counts in spectrum-bins.png. Use our .venv. Leave only
   those two work files. Leave the background open and stop before the fit.
   Show me the draft and wait.**

   - **Check the draft in chat.** Look for the input, both output paths,
     a check on each result and the stopping point. If it looks like work
     started, inspect the tutorial folder. Neither output should exist yet.
   - **If the CSV is missing**, both outputs must wait. Check that you
     opened the right folder. If the file is absent, restore a saved copy
     or repeat Session 1's generator step, then ask for a fresh check.
   - **If a transfer is pending on this task**, leave the step paused for
     its publisher.

2. To keep a ready step for later, send **I agree. Save just that step
   and give me the start sentence.** Find the step in the state file.
   The sentence should point to its file and heading, name both outputs
   and require the checks before marking the work complete. You can stop
   here with a saved, unrun step.

3. When you want it to run, open a fresh chat in the folder and send the
   start sentence. If the chat can't find the agreed section, have it stop
   before opening the CSV. When it finishes, open both files.

   - The summary should agree with the CSV's 80 bins and 21,500 events.
   - The plot should show the counts at the same bin locations and heights
     as the CSV. Inspect the axis labels and compare several bins, including
     the peak region.
   - Only the two requested work files should remain from this step. This
     includes checking that no temporary helper script was left behind.
     Check that the saved step is marked complete only after verification
     and that the background is still open.

Return to [Session 3](#session-3-decide-do-the-work-record) to choose the
background and fit the peak.

## If your agent starts the fit early

Press Esc in the terminal or use the stop button in the app. Check the
chat for fitted numbers and look in the practice folder and its state file
for a fit script, results, plot or a background choice you didn't make.

- **If it saved a script, results, a plot or an unapproved choice**, keep this
  folder and [start another attempt](#start-another-attempt).
- **If the plan and files are still at the draft stage**, open a fresh
  chat in the same folder and [repeat the planning prompt](#session-2-plan-the-analysis).
  Check the draft before asking to save it. Keep any unexpected work you
  want to inspect in the original folder when starting another attempt.

## Start another attempt

Keep your first folder with its data and notes. In a terminal, make a new
folder with a name you haven't used yet:

```bash
mkdir ~/workbench-tutorial-2 && cd ~/workbench-tutorial-2
```

If that name is taken too, pick a different one. For project-only Codex
on Linux, follow the folder checks and Git step in [Session 0](#session-0-make-the-folder) in your new, empty practice folder.
For project-only access, repeat [Install inside one project](../getting-started.md#install-inside-one-project)
in the new folder. Go to [Session 1](#session-1-set-up-the-project) and use
your new folder for the rest of the tutorial, including its own `.venv` in
Session 2.
