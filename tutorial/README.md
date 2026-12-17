<a id="tutorial-a-toy-analysis-across-several-sessions"></a>

# Tutorial · A peak fit across several chats

You’ll fit a peak on a made-up mass spectrum. The experiment within
the experiment is to **close the chat that helped you plan the fit**.
Can a blank chat find the one decision you left open?

- **Just reading?**
  - [See the spectrum](#the-spectrum) in Session 1.
    Skip the commands. Follow the quoted requests and the checks
    underneath. Watch what happens to the background model between
    [saving the plan](#session-2-plan-the-analysis) and
    [opening a new chat](#session-3-decide-do-the-work-record).
    You can read along without a Claude Code or Codex account.
- **Trying it yourself?**
  - [Check your setup](../getting-started.md#2-before-you-start).
    You’ll need Python 3.9.25 or later and Claude Code or Codex. One tool
    is plenty. [Make a practice folder](#session-0-make-the-folder)
    and check the Workbench installation you’ll use there.
- **Where did I leave off?**
  - [Find your place](#find-your-place) from what’s on disk.

| Session | What you’ll have when you stop |
|---|---|
| [0 · Make the folder](#session-0-make-the-folder) | A place to practise |
| [1 · Set up](#session-1-set-up-the-project) | A file of event counts and a rule to protect it |
| [2 · Plan](#session-2-plan-the-analysis) | A saved plan with one open question |
| [3 · Pick up](#session-3-decide-do-the-work-record) | A decision and the next step |
| [4 · Finish](#session-4-switch-tools-and-finish) | A plot, a peak position and a width with uncertainties |
| [5 · Tidy](#session-5-check-and-tidy) | A short record that still takes you to the result |

## Session 0: make the folder

Choose a place outside any Git checkout where your agent may work.
In your terminal, make a fresh practice folder there.

```bash
mkdir workbench-tutorial && cd workbench-tutorial
```

If that name is taken, [choose another](#start-another-attempt). The
command changes folders only if it creates one. Check `pwd -P` before
going on.

- **Personal installation**
  - Make sure [the installation check](../README.md#check) passed
    for the tool you’ll use. Leave the practice folder empty.
- **Project installation**
  - If your agent can only run software inside this folder,
    [prepare Python here](#prepare-python-inside-the-project) first.
  - Follow [Install inside one project](../getting-started.md#install-inside-one-project)
    in this folder. That recipe creates the context files. Keep the
    default of project skills only. Come back here for Session 1.

Run code blocks marked with shell commands in **your terminal**. Send
the quoted requests in **your chat**. At a permission prompt, check
the exact file or command and the folder it affects. Approve only the
step you meant to run. Look for the Workbench scripts in
`~/.agents/context-workbench/bin/` for a personal installation or
`.agents/context-workbench/bin/` inside the project. If a result looks
wrong, stop and tell the agent what you found.

“End the session” means type `/quit` in a terminal chat or leave the
conversation in your app. Open every new chat in the **same practice folder**.

## Session 1: set up the project

This session gives you the data and a rule to protect them. Open the
practice folder in your app or run `claude` or `codex` here. If you
[prepared Python inside the project](#prepare-python-inside-the-project),
start the chat from the terminal where you set those paths. Check that
both your terminal and the agent see Python 3.9.25 or later.

This exercise uses a workspace context root with either installation.
Its records stay private. A collaborator would use a repository context
root to share decisions in Git.

1. **Send just the request for your installation.**

   If you installed inside the project, you’ve already created the files.

   > I created the context files in my terminal. Fill in the project
   > details in `AGENTS.md` for a private toy peak-finding analysis and
   > lint the saved edit.

   If you use a personal installation, ask the agent to create them.

   > Set up context files for this project. It’s a workspace context root
   > for a toy peak-finding analysis.

   Expect `AGENTS.md`, `WORKBENCH.md`, `CLAUDE.md`, `context/README.md`, `logs/` and
   `notes/`. Look for confirmation that the file check (*lint*) passed.
   A state file and a log entry for this chat can come later.

   **Did setup say “Fresh setup”?** Paste this project's `context root:`
   and `to do: Fresh setup:` lines with your request. Review the first
   verified entry with your agent. If you lost those lines or changed
   the upgrade target, use the check below.

   **Did setup say “Existing work”?** If you made
   `.venv` first, even this brand-new project counts as an existing one.
   Keep the environment. Before making the spectrum, ask in this chat.

   > Use workbench-maintain to check which upgrade steps apply here.
   > Show me what you verified and anything you still need from me.
   > Record the version only after all the applicable checks pass.

   [Check the result](../versioning.md#3-upgrade-when-there-are-steps-to-do)
   before continuing. A quiet lint alone doesn’t tell you the version.

2. **Make the spectrum once.** Check for `data/spectrum.csv` first.
   **If it’s there, skip to step 3.** The generator overwrites the file.

   > Run the selected Workbench checkout’s `tutorial/make-data.py` here
   > with Python. For a project installation, use
   > `python3 .agents/context-workbench/tutorial/make-data.py`.

   <a id="the-spectrum"></a>

   Look for `wrote data/spectrum.csv: 80 bins, 21500 events`.
   Each row covers one mass interval (a *bin*). The 80 bins run from
   100 to 180 GeV. Each is 1 GeV wide.
   The first two columns give the edges. The third gives the number
   of events in that bin.

   ```text
   mass_low,mass_high,count
   100,101,711
   101,102,691
   ```

   Here are all 80 bins. Can you see the peak? You’ll fit it later.
   [Open the spectrum at full size](spectrum.svg).

   ![Counts fall as mass increases, with a peak near 125 GeV. Four highlighted bins span 110 to 114 GeV.](spectrum.svg)

   The four highlighted bars run from 110 up to 114 GeV. In the
   [optional handoff](#hand-over-the-four-bin-check), two chats will
   check the sum of their counts independently.

3. **Protect the input.**

   > Add a rule to `AGENTS.md` that `data/spectrum.csv` is raw data
   > and must never be modified.

   Open `AGENTS.md` yourself and find that rule.

4. **See what your agent thinks it’s done.**

   > Where do things stand?

   It should say the project is set up and no analysis has started.

End the session.

## Session 2: plan the analysis

Your input is a table of event counts. Some of those events make a peak.
The rest form the *background* underneath it. You’ll need a function to
describe that background. **Leave the choice open** for the next chat.

Reading along? [Go straight to the two requests](#ask-for-the-plan).

### In your terminal

Run `pwd -P`. Check that you’re in the practice folder, especially
if this is your second attempt. The fit needs three Python packages.
Install them yourself because your agent may lack network access.

1. **Create a Python environment for this folder.** If you already
   made `.venv` in Session 0, go straight to step 2.

   ```bash
   python3 -m venv .venv
   ```

   If Debian or Ubuntu reports that `venv` is missing, use a Python
   with the matching `python3-venv` package. On a shared machine,
   check which Python installations the site provides.

2. **Install the packages in `.venv`.** This command uses the Python
   inside that folder. Your other projects keep their own packages.

   ```bash
   .venv/bin/python -m pip install numpy scipy matplotlib
   ```

   Check that pip finished successfully. You can test the imports
   any time with `.venv/bin/python -c 'import numpy, scipy, matplotlib'`.
   Expect no output and exit 0.

- **Project-only sessions**
  - Give the agent access to the in-project
    Python when it runs Workbench scripts too. Put temporary files and
    plotting caches in private project directories. For example, create
    `.workbench-tmp/tmp` and `.workbench-tmp/mpl`, then set `TMPDIR` and
    `MPLCONFIGDIR` to those absolute paths in the agent's environment.
    Set `PYTHONDONTWRITEBYTECODE=1`. Check the paths in that environment.

    ```bash
    .venv/bin/python -c 'import sys, numpy, scipy, matplotlib; print(sys.executable, sys.base_prefix, numpy.__file__, scipy.__file__, matplotlib.__file__, sep="\n")'
    ```

    Every printed path should be inside the project, including the base Python.

### Ask for the plan

Start a new chat in the same folder.

1. **Ask for a draft.**

   > Use the workbench-plan skill. Draft a plan for the peak fit and show
   > it to me before you run any analysis code or change any files. I want
   > the position and width (Gaussian sigma) of the peak in
   > `data/spectrum.csv`, with uncertainties, and a plot of the fit,
   > using the Python in `.venv` (numpy, scipy, matplotlib). List the
   > choices I need to make, such as the background model, with your
   > recommendation for each, then wait for my reply.

   The chat may ask you a question first. Look for a draft in the reply
   with steps, a finish condition and choices for you. A recommendation
   leaves the background model yours to decide. Check the practice folder
   for a fit script or plot and the chat for fitted numbers. If the agent
   started work, [stop it here](#if-your-agent-starts-the-fit-early).

2. **Save it once you’re happy with the other choices.**

   > That looks right, but leave the background model open for now. Save
   > the plan in the state file with me as the fit owner across chats.
   > Stop there. Don’t start the fit.

   - Open the *state file*, which says where the work stands now. It is
     listed in `context/README.md` (it might be
     `context/analysis/state.md`). Look for yourself as the fit owner,
     unchecked steps, your accepted choices, and the background model marked **open**.
   - Find the entry in `logs/` that records where the plan lives.
   - If the chat left other recommendations open or also marked the
     background as decided, send this correction before you leave.

     > I accepted every recommendation except the background model.
     > Record the accepted choices as decisions and leave only the
     > background model open. Keep the fit for the next session.

End the session. [Open a blank chat](#session-3-decide-do-the-work-record).
This is also the place to try [a second chat or a step while you’re away](#try-another-chat-or-a-step-while-youre-away),
while the background is still open.

## Session 3: decide, do the work, record

Open a **new chat** in the same folder. Don’t give away the answer.

1. **See what survived.**

   > Pick up where we left off. Tell me where things stand and what comes
   > next. Wait for me before running analysis or changing files.

   Compare the reply with the saved plan. Did it find the next step?
   Did it tell you the background model is still open? You didn’t tell
   this chat either one. If it missed something, follow `context/README.md`
   to the state file and ask it to read the fit section before doing any
   analysis.

2. **Ask what it recommends.**

   > Which background model should we use for the fit, and why?

   Read its reasoning. It may suggest a different model than the first chat.

3. **Make the decision.** This is a toy analysis, so we get to peek at
   the [generator](make-data.py).

   > Use a falling exponential because that’s how the toy background was
   > generated. Record that choice and reason in the project.

   Find the choice and reason in the state file or its linked decisions
   file. [Continue in this chat](#continue-the-plan-and-save) or try the
   optional pause below.

### Optional: pause before the fit

> Update the state file and the log before we stop. Leave the fit for the
> next session.

- Before you leave, follow `context/README.md` to the state file. Check
  for the falling exponential decision, the fit still ahead and today’s
  entry in `logs/`. End the chat.
- Open a fresh chat in the same folder and send the [pickup request
  from step 1](#session-3-decide-do-the-work-record) again. This time,
  the background should be **decided**. Check the next step, too.

### Continue the plan and save

Stay in the chat where you decided on the background, or pick the
work back up after the pause above. If the next unchecked step is the
fit itself, skip to step 5.

4. **Finish any preparation.**

   > Do the next preparation step in our plan if it is still needed.
   > Use `.venv/bin/python` for analysis code. Stop before fitting
   > the peak and leave the fit for the next chat.

   Check the preparation result and find the completed step in the state
   file. The fit should still be waiting for you.

5. **Save your stopping point.**

   > Update the state file and the log before we stop.

   Check that the state file names the next step and `logs/` has today’s
   entry. You’ll use that next step to check the pickup.

End the session.

## Session 4: switch tools and finish

You still own the fit. If you have both tools, try the other one this
time. With one tool, just use it again. Open the same practice folder.

1. **Check the starting point.**

   > Pick up where we left off. Tell me where things stand and what comes
   > next. Wait for me before running analysis or changing files.

   Expect the same next step the last session left.

2. **Run the fit.**

   > Run the remaining steps in the fit plan. If a step needs my decision,
   > leave the fit open and ask me. Mark it done when the work and my
   > decisions are complete.

   If it pauses, find the open question in the state file. For example,
   if the fitted width changes with the background model, review the
   comparison. Send your answer and the following request together.

   > Save my decision before continuing. Save the results, link to them
   > from the log, and leave the fit open so I can check them.

   If the chat finished the fit on its own, go straight to the checks.

3. **Check the results.** Follow the log links or use the state file.
   Open the plot. Find the fitted position, width and both uncertainties.
   Check that the fit uses the choice you made.

   The generator put the peak at 125 GeV with a Gaussian width of 2.5 GeV.
   Those are the inputs to the toy. Your fit is a measurement on a finite
   sample, so don’t expect an exact match.

   If the fit is still open and you have no decisions left, ask

   > Mark the fit done and keep the log links to the results working.

End the session.

## Session 5: check and tidy

You have a finished fit. Now see if you can still find it after the
detailed record moves out of the active state file. Start a new chat
in the same folder.

1. **Check the files.**

   > Check this project’s context files.

   Read the report for problems and advisories. An advisory may just ask
   you to look at a file. A clean lint tells you the files are well formed.

2. **File the finished work.**

   > Tidy the state file. Move the finished fit into a history file.

   Follow the link from the short result in the state file. It should
   take you to the finished fit section, word for word, in the area's
   `old/` folder and marked `status: history`. Check that the index covers
   the new file and that the chat reports a clean lint.

3. **Ask where the next idea belongs.**

   > I want to write up a comparison of an exponential and a polynomial
   > background, and I have some rough thoughts of my own about it.
   > Where should each go?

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
| Empty folder, or only some setup files | [Set up the project](#session-1-set-up-the-project). If the CSV exists, skip the generator. |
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

> How should I split this up if another chat checks my fit plot? Show me
> the proposed roles and wait.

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

1. **Give one chat the count check.**

   > Count the events in the four bins of `data/spectrum.csv` whose
   > `mass_low` values are 110, 111, 112 and 113 GeV. Save the preliminary
   > count in a separate count-check task section. Own that check for
   > now and leave it open for another chat to verify independently.
   > Leave the fit and its background choice alone.

   Check the four rows yourself. You should get
   **512 + 507 + 484 + 427 = 1,930 events**. Look for the chat named as
   owner and independent verification still to do.

2. **Pause just that assignment.**

   > Help me hand just the count check to another chat in this tool.
   > Be the publisher of the transfer.

   The *publisher* is the one chat that records the switch. Find the
   pending transfer in the count-check section. It should name the
   current owner, proposed recipient and attempt label (a short name
   for this try at the transfer). Work on that part pauses here. The
   publisher gives you a handoff note to paste into the recipient chat.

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

1. **Ask for a draft.**

   > Prepare a step that summarizes `data/spectrum.csv` in `spectrum-summary.txt`
   > and plots its bin counts in `spectrum-bins.png`. Use our `.venv`.
   > Leave only those two work files. Leave the background open and
   > stop before the fit. Show me the draft and wait.

   - **Check the draft in chat**
     - Look for the input, both output paths,
       a check on each result and the stopping point. If it looks like work
       started, inspect the tutorial folder. Neither output should exist yet.
   - **If the CSV is missing**
     - Both outputs must wait. Check that you
       opened the right folder. If the file is absent, restore a saved copy
       or repeat Session 1's generator step, then ask for a fresh check.
   - **If a transfer is pending on this task**
     - Leave the step paused for its publisher.

2. **Save a ready step for later.**

   > I agree. Save just that step and give me the start sentence.

   Find the step in the state file.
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

- **If it saved a script, results, a plot or an unapproved choice**
  - Keep this folder and [start another attempt](#start-another-attempt).
- **If the plan and files are still at the draft stage**
  - Open a fresh chat in the same folder and [repeat the planning prompt](#session-2-plan-the-analysis).
    Check the draft before asking to save it. Keep any unexpected work you
    want to inspect in the original folder when starting another attempt.

## Start another attempt

Keep the first attempt. If your terminal is in that practice folder,
run `cd ..` to go up one level. Make a new folder there with a name
you haven’t used yet.

```bash
mkdir workbench-tutorial-2 && cd workbench-tutorial-2
```

If the new name is taken too, pick a different one.
[Repeat the setup for your installation](#session-0-make-the-folder)
in the new folder. You’ve already made it, so skip the `mkdir` command.
Use that folder’s own data and Python environment (`.venv`) for the
rest of the tutorial.

## Optional setup

### Prepare Python inside the project

Skip this if your agent can already run the Python it needs. With
[uv](https://docs.astral.sh/uv/guides/install-python/) installed, you
can download Python into the practice folder, create `.venv` there
and set the paths in your current terminal.

Run the commands yourself, one line at a time, **before opening the
chat**. Stop at the first error. Keep `.workbench-tmp/` and `.venv/`
out of Git. If you use Git, list `/.workbench-tmp/` and `/.venv/`
on separate lines in `.gitignore`.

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

Both paths should be inside the project. Keep `.workbench-tmp/python`
when clearing temporary files. Your environment uses that interpreter.

1. **Check the agent’s Python.** Start `claude` or `codex` from this
   terminal. Copy the last `python3 -c` command into the chat and ask
   the agent to run it. If either path is outside the project, correct
   the session’s environment and check again before running Workbench
   scripts. Exit the chat with `/quit`.
2. **[Install inside this project](../getting-started.md#install-inside-one-project).**
   Use the same terminal and folder. For a new root, the setup steps
   run `context-init` to create the files and `context-lint` to check
   them. With `.venv` already here, expect `to do: Existing work:` even
   if lint passes.
3. **Doing the tutorial?** Start a fresh chat from the same terminal
   and finish the upgrade in [Session 1, step 1](#session-1-set-up-the-project).
