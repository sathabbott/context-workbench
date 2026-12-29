<a id="tutorial-a-toy-analysis-across-several-sessions"></a>
<a id="tutorial--a-peak-fit-across-several-chats"></a>
<a id="tutorial-a-peak-fit-across-several-chats"></a>

# Optional exercise · Fit a peak across chats

Save a fit plan for a made-up mass spectrum. Close the chat and see if a new one can find the choice you left open. The replies below show what to look for.

[Read along without an account](#the-spectrum) · [Try it in a practice folder](#session-0-make-the-folder) · [Find your place](#find-your-place)

<a id="session-0-make-the-folder"></a>

## 1. Make a practice folder

Use Claude Code or Codex with Python 3.9.25 or later. In your terminal, choose a private location outside Git checkouts and any enclosing `context/`, `logs/` or `notes/` folders.

```bash
mkdir workbench-tutorial && cd workbench-tutorial
```

Check `pwd -P`. If the name is taken, [use another](#start-another-attempt).

- **Personal installation**
  - [Install and check your tool](../setup.md#1-install-once-per-account) if needed. Set up the practice folder below.
- **Project installation**
  - [Install and set up inside this folder](../getting-started.md#install-inside-one-project). If your agent can only run software inside the folder, [prepare Python first](#prepare-python-inside-the-project).

<a id="session-1-set-up-the-project"></a>

## 2. Make and protect the spectrum

Open a chat in the practice folder. Put terminal commands in your terminal and the quoted requests in chat. At a permission prompt, check the exact file or command and folder before approving.

[Set up the workspace and check the version](../getting-started.md#set-up-a-project) before making data. If you already ran `context-init`, use its saved output and follow steps 3–4. Follow the existing-work route if you have no proof of fresh setup or the upgrade target changed. Stop on a failed startup check.

<a id="the-spectrum-step"></a>

**If `data/spectrum.csv` already exists, skip the generator.** It would overwrite the file.

> **You** · Run the selected Workbench checkout’s [`tutorial/make-data.py`](make-data.py) with Python in this practice folder. For a project installation, run `python3 .agents/context-workbench/tutorial/make-data.py`.

<a id="the-spectrum"></a>

**Agent** · `wrote data/spectrum.csv: 80 bins, 21500 events`

Each *bin* is a 1 GeV mass interval. Its row gives both edges and the event count. Check the first three lines. If they differ or the file looks incomplete, keep it and [start another attempt](#start-another-attempt).

```text
mass_low,mass_high,count
100,101,711
101,102,691
```

[Open the spectrum at full size](spectrum.svg).

![Counts fall as mass increases, with a peak near 125 GeV. Four highlighted bins span 110 to 114 GeV.](spectrum.svg)

<a id="protect-the-input"></a>

> **You** · Add a rule to `AGENTS.md` that `data/spectrum.csv` is raw data and must never be modified.

Check the rule in `AGENTS.md`. Don’t rerun the generator. End the chat.

<a id="session-2-plan-the-analysis"></a>

## 3. Save the plan with one choice open

Open a new chat in the **same folder**. You have the CSV and its raw-data rule. The fit will estimate the peak over the *background*, the events underneath it. Leave the model for that background open.

### Ask for the plan

> **You** · Use workbench-plan to draft a fit of `data/spectrum.csv` using `.venv/bin/python`. I want the Gaussian mean and width (σ) with uncertainties and a plot. List the choices and your recommendations. Wait before running analysis or changing files.

<details>
<summary>What might the draft say?</summary>

**Agent** · I’d fit all 80 bins with a Gaussian for the peak and a falling exponential for the background. After you choose the model, I’ll fit the counts, check the curve and save the plot and parameters with uncertainties.

</details>

> **You** · I accept the other choices. Leave the background model open. Save the plan with me as the fit owner across chats. Stop before analysis.

**Agent** · I saved the plan and logged where it is. The background model is still open.

Use `context/README.md` to find the actual state file. Check that you own the fit, the background is the only open choice, the steps are unchecked and `logs/` points to the plan. If analysis started, [stop here](#if-your-agent-starts-the-fit-early). End the chat.

While the choice is open, [check the counts without fit packages](../getting-started.md#pick-up-a-checked-result-in-a-fresh-chat), [try a handoff](#hand-over-the-four-bin-check) or continue below.

<a id="session-3-decide-do-the-work-record"></a>

## 4. Pick up the decision in a new chat

Open a blank chat in the practice folder. Leave your choice out of the request.

> **You** · Where did we leave the peak fit? Show me the saved plan and what I still need to decide. Wait before running analysis or changing files.

**Agent** · The plan is saved. You still need to choose the background model.

Check the answer against the state file. If the reply misses the choice or the next step, point the chat to the fit section before proceeding.

<details>
<summary>Ask for a recommendation</summary>

> **You** · Which model would you use for the background, and why?

**Agent** · I’d start with a falling exponential. The counts decrease away from the peak.

</details>

> **You** · Use a falling exponential because that’s what the toy generator used. Record the choice and reason. Stop before fitting.

Check the choice in the state file or its linked decisions file. For this toy, you can check the model in the [generator](make-data.py).

<a id="optional-pause-before-the-fit"></a>
<a id="continue-the-plan-and-save"></a>
<a id="session-4-switch-tools-and-finish"></a>

## 5. Run and check the fit

You need NumPy, SciPy and Matplotlib to run the fit. If you can’t install them, stop here. You can return to the saved decision later.

<a id="in-your-terminal"></a>

<details>
<summary>Set up the packages in your terminal</summary>

Check `pwd -P` in the practice folder. Skip the first line if this folder already has its own `.venv`. Stop at the first error.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy matplotlib
.venv/bin/python -c 'import numpy, scipy, matplotlib'
```

The import check should exit 0 with no output. If `venv` is missing on Debian or Ubuntu, use a Python with the matching `python3-venv` package. On a shared host, check which Python installations it provides. If the agent needs a project-local Python, follow the [path check](#restore-the-paths) too.

</details>

You can stay in the decision chat, or ask it to save its stopping point in the state file and log. To practise picking up the saved decision, open a fresh chat in the same folder and repeat [the pickup request](#session-3-decide-do-the-work-record). Check that the model is now decided and the next step matches the plan. Switch tools only if setup passed in the other tool and it can use this folder’s `.venv`.

> **You** · Run the remaining steps in the saved plan using `.venv/bin/python`. Leave the CSV alone. If you need another choice, record it and wait. Save and link the results in the log. Leave the fit open for my checks.

<a id="check-the-fit"></a>

Check the script and plot for the exponential background and a fitted Gaussian. Find the mean, σ and their uncertainties in GeV. The generator used 125 GeV and 2.5 GeV. Your fit can differ. If a result is missing or looks wrong, ask the chat to check it and leave the fit open. Once you accept the results, ask the chat to mark the fit done and keep the links working.

<a id="session-5-check-and-tidy"></a>

<details>
<summary>Optional · Find your result after filing it in history</summary>

In a fresh chat in this folder, ask for a context check. Resolve failed or incomplete checks and consider advisories before moving the record.

> **You** · Move the finished fit from the state file into history. Keep the log links to the results working.

Look for the same record with `status: history` in the area’s `old/` folder, a link from state, index coverage and clean lint. Follow the moved links and reopen the plot from the log.

</details>

<a id="what-youve-seen"></a>
<a id="take-the-routine-to-your-own-project"></a>

[Use this with your own work](../use-it.md#what-to-ask) · [Get help](../help.md)

## Find your place

Follow `context/README.md` to your state file, if there is one.

| What’s on disk | Where to go |
|---|---|
| Setup incomplete | [Finish setup](#session-0-make-the-folder) without recreating the folder. [Check an install message](../getting-started.md#install-messages) before retrying. |
| Setup complete, no CSV | [Make the spectrum](#the-spectrum-step). |
| CSV present, no rule | [Protect the input](#protect-the-input). |
| Raw-data rule, no plan | [Draft the plan](#ask-for-the-plan). |
| Plan saved, background open | [Pick up the decision](#session-3-decide-do-the-work-record). |
| Background chosen, fit ahead | [Run or resume the fit](#session-4-switch-tools-and-finish). Answer any saved open question before continuing. |
| Results saved | [Check them](#check-the-fit). Reopen the fit if a check fails after it was marked done. |
| Pending count transfer or saved summary step | [Resume the transfer](#hand-over-the-four-bin-check) or [check the saved step](#prepare-one-step-to-run-while-youre-away). |

<a id="try-another-chat-or-a-step-while-youre-away"></a>
<a id="optional--before-session-3"></a>

## Optional · Before choosing the background

Use your saved plan before choosing the background. Already chose it? Keep your fit and [start another attempt](#start-another-attempt).

### Plan a second opinion

The plan is saved and the plot comes later.

> **You** · Who should check my fit plot once it’s saved, and where should I bring the findings? Sketch the assignments and wait.

Keep the assignments proposed. When the plot exists, try the [worked review](../chat-planning.md#example-with-a-fit-plot-and-independent-review).

### Hand over the four-bin check

Only the count check changes hands. You still own the fit and background choice.

**Transfer pending?** Keep the owner paused. Use the two named chats and the existing label. Resume at step 3, or step 4 if you have the recipient’s reply.

1. **Give a chat in the practice folder the count check.**

   > **You** · Count the events in `data/spectrum.csv` with `mass_low` of 110, 111, 112 and 113 GeV. Save the preliminary count in its own task section. Own that check for now and leave independent verification open. Leave the fit alone.

   **Agent** · 512 + 507 + 484 + 427 = 1,930 events. I saved the preliminary count.

2. **Pause the check.**

   > **You** · Help me hand over just the count check to another chat in this tool. Be the publisher.

   The *publisher* records the transfer. Check the pending line for the owner, intended recipient, scope, holds, stopping point, saved input and result version, and a fresh attempt label. Get the handoff note.

3. **Open the intended recipient chat in the same tool and folder.** Paste the note and ask for a read-only recount and acknowledgment. Check the total, pending line, label, version, scope, holds and next action against the saved section.
4. **Bring the reply back to the publisher and confirm which chat sent it.** Ask it to [verify and record the switch](../chat-planning.md#pick-up-where-you-left-off-or-transfer-the-assignment). If relevant evidence changed, keep the pause and get a fresh acknowledgment. Look for the new owner, completed label, cleared pending line and one log entry. The recipient must read back the recorded switch before finishing. While pending, only the publisher can record the switch or an authorized withdrawal.

### Prepare one step to run while you're away

You need the CSV, the open background choice and a [working `.venv` with plotting packages](#in-your-terminal). For a first run, both output paths must be unused.

**Already saved the step?** Read its record. Use its start sentence at step 3 only if it’s unstarted, unassigned, still ready and free of holds or transfers. If someone tried it or either output exists, check what finished first.

1. **Draft a bounded step.**

   > **You** · Use workbench-plan to draft one step using `.venv` to read `data/spectrum.csv`. Its only work files should be `spectrum-summary.txt` with the number of bins and total events, and `spectrum-bins.png` with counts by mass. Leave the background open. Stop before saving or running the step.

   Check the paths, checks and stopping point in the draft. The state file and outputs should still be untouched. If the CSV is missing, check the folder and restore the input before reassessing.

2. **Save it when ready.**

   > **You** · Save just that step and give me the start sentence.

   Find the step via the state file and check `Owner: unassigned`. The start sentence should name the file and heading, outputs, checks, who updates the record and where to stop. Keep it stopped until you’re ready.
3. **Send the start sentence to one fresh chat when you’re ready.** It must [check the assignment](../standard.md#start-a-planned-step) and stop before opening the CSV if the step is missing, unreadable, held, in transfer or already taken.

   Check 80 bins and 21,500 events in the summary. Compare the plot’s axes and bin heights with the CSV, including near the peak. Look for only the two work files, verified completion and the background still open.

## If your agent starts the fit early

Press Esc in the terminal or use the app’s stop button. Confirm it stopped. Look for fitted numbers, a script, a plot or a decision you didn’t make. If anything unexpected was saved or you can’t tell what finished, keep the folder and start another attempt. Otherwise [find your place](#find-your-place) and confirm the open choice before continuing.

## Start another attempt

Keep the old folder. Open a fresh terminal in its parent folder if you set project Python paths.

```bash
mkdir workbench-tutorial-2 && cd workbench-tutorial-2
```

If the name is taken, pick another. [Repeat setup](#session-0-make-the-folder) in the new folder, skipping `mkdir`. Use its own CSV and `.venv`.

<a id="optional-setup"></a>
<a id="prepare-python-inside-the-project"></a>

## Optional · Prepare Python inside the project

Use this if the agent can only run software inside the practice folder. In a terminal allowed to download Python, install [uv](https://docs.astral.sh/uv/guides/install-python/) first. Check `pwd -P`. Run one line at a time and stop on the first error. Keep `.workbench-tmp/` and `.venv/` out of Git.

```bash
project="$(pwd -P)"
export UV_PYTHON_INSTALL_DIR="$project/.workbench-tmp/python"
uv python install 3.13 --no-bin
base="$(uv python find --managed-python --system 3.13)"
"$base" -m venv "$project/.venv"
```

<a id="restore-the-paths"></a>

**Set the paths in this terminal.** In a new terminal, enter the same folder and set `project="$(pwd -P)"` again. Reuse the existing environment.

```bash
export PATH="$project/.venv/bin:$PATH"
export TMPDIR="$project/.workbench-tmp/tmp" MPLCONFIGDIR="$project/.workbench-tmp/mpl"
mkdir -p "$TMPDIR" "$MPLCONFIGDIR"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'from pathlib import Path; import sys; print(Path(sys.executable).resolve(), sys.base_prefix, sep="\n")'
```

Both paths should be inside the practice folder. Keep `.workbench-tmp/python` when cleaning temporary files. Start `claude` or `codex` from this terminal and ask it to repeat the Python check before running Workbench. If either path is outside the folder, [fix the session environment](../getting-started.md#python-and-login-shells) before continuing.

[Install inside the practice folder](../getting-started.md#install-inside-one-project) from the same terminal if needed. Expect `to do: Existing work:` with `.venv` already present. [Finish setup](#session-1-set-up-the-project) in a fresh chat from that terminal.

Once you’ve installed the fit packages, ask the fit chat to run this path check. Repeat it after switching tools or terminals.

```bash
.venv/bin/python -c 'import sys, numpy, scipy, matplotlib; print(sys.executable, sys.base_prefix, numpy.__file__, scipy.__file__, matplotlib.__file__, sep="\n")'
```

All five paths should be inside the folder. Check that the agent sees the two directory variables and `PYTHONDONTWRITEBYTECODE=1` from above. If a check fails, fix it before fitting.
