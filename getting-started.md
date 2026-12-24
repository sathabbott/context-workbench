# Getting started with Context Workbench

By the end of this guide you’ll be able to close a chat, open a new one
and check its answer to “Where did we leave off?” You’ll need a terminal
to set up the Workbench. You can read the [example](#pick-up-a-checked-result-in-a-fresh-chat)
without installing anything.

| Where are you starting? | Start here |
|---|---|
| I’ve never used a coding agent | [What the tools do](#1-what-the-tools-are-and-what-the-workbench-adds) |
| I’m ready to install | [Check what you need](#2-before-you-start) or [just give me the commands](README.md#what-you-need) |
| I cloned someone else’s project | [Join an existing project](#join-an-existing-project) |
| I have my own notes and instructions | [Plan the move](#migrate-an-existing-project) |
| I set this up last week. Now what? | [Pick up where I left off](#when-work-spans-sessions) |
| I’m stuck | [Find the message or symptom](#6-when-something-goes-wrong) |

## 1. What the tools are, and what the Workbench adds

**Claude Code** (from Anthropic) and **Codex** (from OpenAI) are AI
coding *agents*. In a terminal or desktop app, you tell one what you want
in plain language. It can read and edit your files and run commands,
asking permission according to your settings.

- **Pick either tool**
  - Use whichever you have access to. You can use both on the same
    project. Their default settings folders are `~/.claude` and `~/.codex`.
- **Before opening a folder**
  - Check that you trust it and may use its contents with that service.
    Unsure? [Use a practice folder](tutorial/README.md#session-0-make-the-folder).

A *session* or *chat* is one conversation with an agent. In a new chat
or another tool, how do you find yesterday’s decisions? Even one long
chat can lose details when the tool summarizes earlier messages.

**Workbench keeps that record in your project.** The agent maintains
plain *context files* you can open in any text editor.

- **What rules did I set?**
  - `AGENTS.md` says what’s private and what the agent may do.
    Claude Code reads it through `CLAUDE.md`. A *pointer* in `AGENTS.md`
    sends the agent to `WORKBENCH.md` for startup rules and the project’s version.
- **What’s next?**
  - Follow the index, `context/README.md`, to your task’s *state file*,
    for example `context/analysis/state.md`. It lists decisions,
    finished work and open questions.
- **What happened last time?**
  - Look in `logs/`. The newest entry is at the end.

Your *context root* is the project folder containing that Workbench index.
If the index is `my-analysis/context/README.md`, open `my-analysis`.

A *skill* gives the agent instructions for one job, such as saving a plan.
The `context-lint` script checks that the files are in order. We’ll call
that check *lint*. You can still get a perfectly formatted wrong answer.
That’s why we’ll check a result ourselves.

## 2. Before you start

Already see Workbench instructions? [Check what came with the project](#join-an-existing-project)
before choosing an installation. Working remotely?
[Check the machine where the agent runs](#set-up-the-workbench-on-a-remote-linux-host).

1. **Use macOS or Linux with Git.** Check that `git --version` prints a
   version and that you can access the Workbench repository on GitHub.
2. **Check for Python 3.9.25 or later.** Run this in your terminal.

   ```bash
   python3 --version
   ```

   For Codex, try a *login shell* too. It reads its own startup files.
   Step 4 tells you what the agent actually gets.

   ```bash
   "$SHELL" -lc 'python3 --version'
   ```

   Use a maintained Python for a new setup.
   [Python 3.9.25](https://www.python.org/downloads/release/python-3925/)
   works on older systems, but 3.9 no longer gets security fixes.
   Versions can differ. **Each must be at least 3.9.25.** On a Mac,
   `3.9.6` is older. [Fix a failed check](#python-and-login-shells) first.
3. **Set up one agent.**
   - Follow the instructions for [Claude Code](https://code.claude.com/docs/en/quickstart),
     [Codex in a terminal](https://learn.chatgpt.com/docs/codex/cli)
     or [Codex on the desktop](https://learn.chatgpt.com/docs/quickstart).
   - Choose a trusted folder. For practice, [make the tutorial folder first](tutorial/README.md#session-0-make-the-folder).
     In a terminal, change to it and run `claude` or `codex`. In an app,
     open that folder. Check the full path before trusting it.
   - Sign in and start each tool you’ll use once. The personal installer
     looks for its settings folder. A project install connects both tools.
4. **Check Python in each agent’s session.** If you need
   [Python inside the project](tutorial/README.md#prepare-python-inside-the-project),
   prepare it there first. Ask the agent to run `python3 --version` in that
   folder. [Fix a failure or a version below 3.9.25](#python-and-login-shells)
   before installing.

## 3. Install, step by step

The *checkout* is the copy of Workbench that supplies the scripts and skills.
Choose **one** installation by what the agent can access. With either you can
[keep project files private or share them in Git](#set-up-a-project).

- **The agent can use your home folder**
  - [Install once for your account](#step-1-clone-the-workbench).
    You choose which projects get context files.
- **You want setup confined to one folder**
  - [Install inside that project](#install-inside-one-project).
- **You’ve chosen a different location**
  - [Use your own checkout](#custom-setup-from-your-terminal), including
    one shared by several projects.

### Step 1. Clone the Workbench

Run this as one command, even if it wraps across several lines.

```bash
git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
```

- **Did the clone finish?**
  - `Cloning into …` tells you Git started. In Bash or Zsh, run `echo $?`
    immediately afterward for the *exit status*, the number Git returned.
    Stop on an error or a number other than 0. [Check the message](#install-messages)
    before using that folder.
  - [Check the copy you cloned](#choose-a-workbench-release). For a new project
    the trusted default branch is fine. Choose a specific release there if needed.
- **Later on**
  - Keep your own rules and skills in [your settings](make-it-yours.md),
    outside this folder.

### Step 2. Install the rules and skills

This changes your account settings for each tool the installer finds.
Projects with their own installation still use their own Workbench.

- **Claude Code**
  - The installer adds a marked pointer to `~/.claude/CLAUDE.md` and links
    skills under `~/.claude/skills/`. Both follow `CLAUDE_CONFIG_DIR` if set.
- **Codex**
  - The pointer goes in `~/.codex/AGENTS.md` or `AGENTS.md` under `CODEX_HOME`.
    Skill links still go in `~/.agents/skills/`.

Use absolute paths for either setting. Keep your own instructions outside
the marked blocks. [Using a different Codex size limit?](#install-messages)

Run this as one word, including the hyphen.

```bash
~/.agents/context-workbench/install
```

Look for a line for each change. If it skips a tool you use, start that
tool once and run install again. You can leave an unused tool skipped.
If installation stops, [check the message](#install-messages) before step 3.
A Codex `AGENTS.override.md` can stop setup for both tools.

<details>
<summary>Example output for a first installation with both tools and default folders</summary>

```
linked ~/.claude/skills/workbench-check
linked ~/.claude/skills/workbench-handoff
linked ~/.claude/skills/workbench-help
linked ~/.claude/skills/workbench-maintain
linked ~/.claude/skills/workbench-plan
linked ~/.claude/skills/workbench-refresh
linked ~/.claude/skills/workbench-roles
linked ~/.claude/skills/workbench-setup
linked ~/.agents/skills/workbench-check
linked ~/.agents/skills/workbench-handoff
linked ~/.agents/skills/workbench-help
linked ~/.agents/skills/workbench-maintain
linked ~/.agents/skills/workbench-plan
linked ~/.agents/skills/workbench-refresh
linked ~/.agents/skills/workbench-roles
linked ~/.agents/skills/workbench-setup
added the rules block in ~/.claude/CLAUDE.md
added the rules block in ~/.codex/AGENTS.md
```

With one tool, look for its changes and a `skipped` line for the other.
A repeat install lists changes or says `nothing to do: already installed`.

</details>

### Step 3. Check the installation

Run this on one line with a single space after `install`.

```bash
~/.agents/context-workbench/install --check
```

Did you get your prompt back with no message? In Bash or Zsh type
`echo $?` immediately after the check.

- **No output from the check and status 0**
  - The check passed for the tools the installer found. If step 2 skipped
    one you need, start it and [repeat installation](#step-2-install-the-rules-and-skills)
    and the check.
- **A message or another number**
  - [Find the installer message](#install-messages) before continuing.

### Step 4. Start a fresh local session

Open the trusted folder in your app or run `claude` or `codex` there
so the new rules load. [Choose a model and effort](models-and-efforts.md#1-find-your-starting-setting)
or [set preferences across projects](make-it-yours.md#choose-your-defaults).

<details>
<summary>Optional check that your agent can see the Workbench</summary>

> Do you have the Context Workbench rules loaded? Which Workbench skills
> can you use?

Look for `workbench-setup`, `workbench-plan` and `workbench-help`.
To ask for one by name, try `/workbench-help Where do my rough notes go?`
in Claude Code or `$workbench-help Where do my rough notes go?` in Codex.

A listed name tells you the tool recognizes the skill. If you have more
than one copy, [check which file it actually opened](#session-and-project-questions).

</details>

<a id="7-where-to-go-next"></a>

### Choose what to do next

- [Try the tutorial](tutorial/README.md#session-0-make-the-folder) for a practice run.
- [Set up your project](#set-up-a-project). Unsure where? Start in a plain folder outside Git.
- [Plan a move](#migrate-an-existing-project) if you have notes or instructions to keep.
- [Join a project](#join-an-existing-project) someone shared with you.
- [Pick up your work](#when-work-spans-sessions) if this copy already has a Workbench index, `context/README.md`.

[Look up the rules and file layout](standard.md). With a personal installation
you can also [keep cross-project decisions at home](#optional-home-context).
Skip this for project work.

## 4. Your first project

**Installation connects the tools. Setup creates the project’s index
and logs folder.** Either installation works with
[both kinds of context root](standard.md#layout).

### Join an existing project

Open `AGENTS.md` at the top of the trusted clone. Follow its pointer
to the startup instructions in `WORKBENCH.md`. Find the `Context root:`
line there. Use an older first line in `AGENTS.md` only if there’s
neither a pointer nor separate Workbench instructions. Look for
`context/README.md`. Only tracked files came with the clone.

1. **Read the `standard:` field first.**
   - **Missing or conflicting instructions or index?**
     - Stop and ask the owner. The index alone might be ordinary
       documentation. Never use an old first line to bypass a broken pointer.
   - **`.agents/context-workbench/standard.md`**
     - Use the project installation, even if you have a personal copy.
       A fresh clone lacks *placement*, the private record of the folder,
       Workbench checkout and parent rules. [Connect this clone](#install-inside-one-project)
       without creating a root. If already connected, check placement
       and read any named rules first.
   - **`~/.agents/context-workbench/standard.md`**
     - Use your personal installation. If absent, [check prerequisites](#2-before-you-start)
       and [install it](#step-1-clone-the-workbench).
   - **Selected copy confirmed absent?**
     - Ask for help installing it. Under the available rules, independent
       work can continue. Respect holds and known incompatibilities.
       A broken link or denied read doesn’t establish absence.

   <a id="compare-the-selected-installation"></a>
   **Compare the selected installation** before pickup. Confirm the trusted
   checkout has a regular `templates/WORKBENCH.md`. Stop if it’s missing.
   Follow startup checks, including ownership and holds. Have the agent run
   the selected installer by absolute path with `--version` alone. To check
   manually, run `./install --version` by itself in that checkout.
   [Compare both lines](versioning.md#2-check-your-project). Older minor?
   Stop work, keep the project record and [update with the owner](README.md#update).
   [Check the installation](README.md#check) in its original mode.
   Stop on failed checks.
2. **Check the saved work.** <a id="check-the-saved-work"></a>
   Open a fresh chat at the top of the clone. Use the branch or
   worktree that holds the work you need. Ask

   > What’s finished, what’s next and where are the decisions recorded?
   > Show me which files you used. Leave the files alone.

3. **Check the answer.** Follow `context/README.md` to your task’s state
   file. Nothing listed yet? Ask the owner where to start. If the agent
   missed a listed file, [check the folder and installation](#session-and-project-questions).

Continue with [the daily routine](#5-the-daily-routine). Skip new root setup.

### Set up a project

Already ran `context-init` successfully for this new root? Keep its output
and go to step 3. Otherwise, if you have notes, logs or instructions,
[start with an inventory](#migrate-an-existing-project).

1. **Choose where to keep the records.**
   - **Workspace context root for private work**
     - Unsure? Choose a plain folder outside Git, for example
       `mkdir ~/my-analysis`. If it exists, check what’s in it first.
     - You can keep repositories inside it or nest it in another workspace.
       Stay outside the enclosing workspace’s `context/`, `logs/` and
       `notes/`. Its rules and privacy limits still apply.
   - **Repository context root for work shared through Git**
     - Choose the top of a Git repository, where `.git` lives. To start
       one, check that the empty folder is outside any checkout before
       running `git init`. Everyone who can read the repository can read
       committed context. Keep private material outside it.
   - Keep raw data in approved storage. Only give the agent data you may
     use with its service.
   - Personal setup normally adds the full path to your private list,
     `~/.agents/context-workbench-roots.txt`. [Change the list or turn it off](#choose-a-private-list-of-known-roots)
     before setup if you prefer. Project registration defaults to off.
2. **Open that folder in a fresh chat.** Use the prompt for your choice.

   **Workspace context root**

   > Set up context files for this project. Use this folder as a workspace context root.

   **Repository context root**

   > Set up context files for this project. Use this Git repository as the context root so its context can be shared with collaborators who can read it.

   - Confirm the folder and kind of root. [Check paths and commands](#session-and-project-questions)
     before approving. If the agent finds substantial instructions or
     project records, [plan a migration](#migrate-an-existing-project).
   - Keep the successful `context-init` output, including `context root:`,
     `created:` and `to do:`. Check `known roots:` separately for registration.
3. **Fill in `AGENTS.md` with your agent.** Explain the project, rules and
   what’s private. Review *Workbench version* in `WORKBENCH.md`.
   Approve the first [version entry](versioning.md#2-check-your-project)
   separately from automatic updates after future patch checks.
   You can request proposals only. File limits and project review still apply.
4. **Check the result.**
   - Look for `AGENTS.md`, `WORKBENCH.md`, `CLAUDE.md`, `context/README.md`
     and `logs/`, plus `notes/` in a private workspace.
   - **Check the installation and lint the whole project**
     - Use `Fresh setup:` only if this root’s successful setup created
       both instruction files and the target still matches. Otherwise
       [check the upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do) first.
     - Ask the agent to [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).
       The installation check and lint should finish silently with exit 0.
   - **Check the end of line one in `WORKBENCH.md`**
     - After verification, for example, a clean `Checkout: v0.5.2` gives
       ` · verified v0.5.2`. Your version number may differ. Check that the recorded version matches the `Checkout` version you verified.
     - Still blank? A trial can’t verify a release. The installation owner
       may need to confirm the release in this checkout and the project owner
       must approve the first entry. Ask what’s missing.
       [Restart verification](skills/workbench-maintain/SKILL.md#verify-a-release) after a wait.

### Migrate an existing project

In a fresh chat agree which folders and records the agent may inspect.
Keep private notes closed. If you need a project installation, agree
on the plan before installing anything.

> Inventory this project’s existing notes, logs and agent instructions
> within the scope we agreed. Show me a migration plan for Context
> Workbench before changing any files.

- **Before moving anything**
  - Review where each record will go. Keep private material outside Git
    and current rules and permissions in `AGENTS.md`. Approve the moves
    and [registration choice](#choose-a-private-list-of-known-roots) first.
- **After the move**
  - Check moved links and the session log. Ask the agent to
    [finish the applicable upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do).
    Keep the old version until verification succeeds. Check `WORKBENCH.md`
    and ask about skipped registration separately.

## 5. The daily routine

Open the project folder you set up. For a private workspace, open the
workspace folder itself.

- **Does your project restrict which commands you can run?**
  - In your first message, give the full path to your working folder
    with any links resolved. Mention any shell restrictions. If you
    have to run Git through a project script, give its path too.
    The agent may need it just to find the right checkout.
  - Resuming a task? Before checking the version, the agent still needs
    to read the saved assignment and check who owns it and what’s on hold.
  - If a required check is denied, have the agent report what’s blocked
    and stop the work that depends on it. Don’t try another route.

### When work spans sessions

1. **Find out where things stand.** No saved task yet? Try “Show me one
   input I could check. Leave the files alone.” Otherwise ask in a fresh chat.

   > Tell me where things stand and what comes next. Wait for me before
   > starting work or changing files.

   Compare the reply with the state file listed in `context/README.md`.
   If the agent picked the wrong task, give it the task name.
2. **Record decisions as you go.** You can say “Record that decision.”
   Check the state or decisions file. If the agent skipped lint, ask it
   to run the check and fix problems its change caused. Review unrelated
   findings separately.
3. **Save before you stop.** Ask the chat doing the work.

   > Update the state file and the log before we stop.

   The `workbench-refresh` skill tells the agent what to save and how to
   give you a pickup prompt. Check that the state file names the next
   step or says the task is done. You can end a terminal chat with `/quit`.
4. **Pick up in the same project.** Open a fresh chat at the context root
   on the branch or in the worktree where you saved the task. Use the
   pickup prompt or ask “Where did we leave off on …?” with the task name.
   Check the answer before continuing. If another chat owns it or a
   transfer is pending, [check the handoff](standard.md#transfer-a-task).

#### Optional planning and work across chats

For a big piece of work, tell the agent what you’d like to accomplish.

> Use the workbench-plan skill. Show me a draft and wait for my reply.

Look for the draft in chat. Check the tool activity, state, log and
work files. The agent may skip saying it will wait. If it starts early,
ask it to stop and report what it ran or changed. Once you agree, ask
it to save the steps. Tell it explicitly when to begin.

| You want to… | Say… |
|---|---|
| Plan future roles | “How should I split this work?” |
| Transfer a task someone already owns | “Have another chat take over this task.” |
| Find a step you can run later | “Which part is ready to run while I'm away?” |
| Save a plan for later | “Prepare the count check to run while I’m away. Stop before starting.” |
| Start a saved step | “Start the count check in the saved plan.” |

- **You’re deciding what can run**
  - A readiness question leaves your files alone. You can ask the
    agent to save a step once you agree on it.
- **You want the plan saved**
  - Asking the agent to prepare work to run while you’re away
    **saves the plan** where safe. Even if nothing can run, look for
    what’s missing, who can help and which steps have to wait.
- **You’re ready to start**
  - Check the outputs, decisions and stopping point. For a step marked
    `Owner: unassigned`, send the start sentence to one chat in the
    project. That gives [just that step](standard.md#state-logs-and-tasks)
    your go-ahead. Answer any open question the step depends on.

[Practise these choices](tutorial/README.md#try-another-chat-or-a-step-while-youre-away)

### Pick up a checked result in a fresh chat

Say you’re about to fit a peak. You want to check how many events are in the
input. You still need a *background model* to estimate how many events
under the peak come from other processes. If you come back tomorrow, can you tell what you checked
and what’s still up to you?

**Optional practice.** [Session 1](tutorial/README.md#session-1-set-up-the-project)
creates and protects `data/spectrum.csv`, a table of counts.
[Just reading? See the data.](tutorial/README.md#the-spectrum)

- **Just want the column names?**
  - Once the [startup checks](#compare-the-selected-installation) pass
    and you’re allowed to inspect the file, run this read-only command
    **as one line** in the practice folder. It needs no temporary file
    or shell variable.

    ```bash
    head -n 1 data/spectrum.csv
    ```

  - Look for `mass_low,mass_high,count`. If the file is missing or the
    headings differ, check the folder and filename before going on.
    Leave the original file alone.

Try one question about that file.

| I want to… | Try asking… |
|---|---|
| Understand the file | “Why are there only 80 rows when we generated 21,500 events? Show me how you know.” |
| Check it myself | “Give me a command to add up the counts. I’ll run it.” |
| Try a small piece first | “Try just the four rows with lower edges (`mass_low`) from 110 through 113. Show me their counts and the sum, then stop.” |
| Leave something for tomorrow | “Save which input we checked, how we checked it and what I still need to decide.” |

If the answer is all you need, you can stop there.

For the full pickup, use the practice folder with the
[Session 2 plan](tutorial/README.md#session-2-plan-the-analysis) saved and
the background choice open. Already decided?
[Start another attempt](tutorial/README.md#start-another-attempt) for
Sessions 1 and 2. Keep your finished work.

1. **Check the input.** Ask

   > How many data rows are in `data/spectrum.csv`, and what’s the sum
   > of the `count` column? Leave the fit for later.

   Each row covers one mass interval (a *bin*). In a terminal in the
   practice folder, skip the header and add the third column yourself.

   ```bash
   awk -F, 'NR > 1 { events += $3 } END { print NR - 1, events }' data/spectrum.csv
   ```

   Look for `80 21500`. That’s 80 bins holding 21,500 events.
   If either number differs, **stop before saving**. Check the folder,
   filename and column headings with the agent. Keep the original file.

   Used another chat for the count? Ask it for a note with the file,
   method, result and open decision. Paste it into the chat responsible
   for the fit. Use that chat for step 2.

2. **Leave a record.** Ask

   > Record the CSV path, how we got the total and the result in the fit’s
   > state file. Leave the background model open.

   Follow `context/README.md` to the state file. Check the fit section
   for the filename, how you counted, both numbers and the open choice.

3. **Open a fresh chat in the same folder.** Leave the answer out of
   your question. That’s the fun part.

   > Which input did we check for the fit, where can I verify the total,
   > and what do I still need to decide?

   Check the answer against the CSV and the saved fit section. The
   agent should find the `count` column and leave the model choice to
   you. If it gives an old answer, point it to the fit section and
   ask it to check again.

The fit stays with its owner. Before choosing the background,
[try a second opinion](tutorial/README.md#plan-a-second-opinion) or
[hand over just the four-bin check](tutorial/README.md#hand-over-the-four-bin-check).
Otherwise [continue the fit](tutorial/README.md#session-3-decide-do-the-work-record).

### Who can pass on your decisions?

An identifiable chat can carry your words to another. That alone doesn’t
transfer the task. [Choose whether decisions must come directly from you](make-it-yours.md#who-can-carry-your-decision).

## 6. When something goes wrong

[Install messages](#install-messages) · [Python](#python-and-login-shells) · [Wrong project or skill](#session-and-project-questions) · [Home setup](#personal-home-setup-stopped)

### Install messages

- **The instructions would go over the budget**
  - If you changed Codex’s [size limit](scripts.md#whats-the-size-budget),
    pass `--budget-bytes N` with your limit in bytes on a writing install,
    upgrade preview, lint and audit. Leave it off `--check` and `--version`.
  - Before refreshing, ask `workbench-maintain` to [check each step](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade).
    In a project preview, `Refresh` determines whether the proposed
    instructions fit. Check the automatic instruction chain, separate
    `WORKBENCH.md` and any changing personal Codex file separately.
    Review moves together. Keep rules and permissions in place.
- **A project install or check failed**
  - Check the message, selected checkout and placement. For a partial
    write, compare with the approved plan and backups first.
  - **Rules or layout differ?**
    - Stop before retrying. [Joining](#join-an-existing-project)? Use a
      matching checkout. For an approved conversion [follow Update](README.md#update).
      Keep `--update-rules` off checks and previews.
  - **First install stopped before saving placement?**
    - [Repeat project installation](#install-inside-one-project) with the same
      checkout and `--standalone` or `--parent-rules` choice. Leave that choice
      off the check. Keep the approved `--within` options on both.
  - **Placement already saved?**
    - Set `project` to the physical project path. Once fixed, run
      `./install --project "$project"` then `./install --project "$project" --check`
      in the selected checkout. Keep the original `--within` options on both.
      Expect a silent check and status 0.
- **Git says the clone folder already exists**
  - Keep it intact. For personal setup use `src="$HOME/.agents/context-workbench"`.
    For a project use the `src` you chose. Check the physical location
    with the owner. Stop on a broken or unexpected link.
  - Check the top folder, trusted remote, [chosen commit](#choose-a-workbench-release)
    and local work. Stop at the first error or mismatch.

    ```bash
    git -C "$src" rev-parse --show-toplevel
    git -C "$src" remote get-url origin
    git -C "$src" rev-parse HEAD
    git -C "$src" status --porcelain --untracked-files=all
    git -C "$src" status --short --ignored
    ```

  - The first status check should be silent. Inspect ignored files in
    the second. [Save local work](README.md#recover-from-local-changes-in-the-installed-copy)
    before switching. For an older installation use [Update](README.md#update).
    For an unused matching copy resume your install step. Unsure who
    owns it? Ask before moving it.
- **Git can’t access the repository**
  - Check the address, network and any required account access. Retry
    the clone only when the destination is free.
- **`skipped Claude Code` or `skipped Codex`**
  - Start the missing tool once if you use it. Rerun install and check.
- **A personal `AGENTS.override.md` exists**
  - When the installer detects Codex, even an empty override stops setup
    for both tools. [Preserve your rules](make-it-yours.md) and review the
    file with its owner before moving it aside. Then [install](#step-2-install-the-rules-and-skills)
    and [check](#step-3-check-the-installation) again.
- **Unrecognized or edited personal block**
  - Stop and back up the whole file. [Identify the block and recover it](scripts.md#check-or-remove-a-personal-installation)
    before retrying.
- **A personal instruction file is a symbolic link**
  - Even a check can stop here. Confirm the link’s destination with its
    owner before changing anything.
- **Another personal setup error starting with `install:`**
  - Read the message. Changes printed before the stop took effect. Check
    them before retrying. If neither settings folder exists, start the
    tool you plan to use. For a skill name conflict, move or rename your
    own skill first. Once resolved, rerun the same install and check.
- **`nothing to do: already installed`**
  - No changes were needed. Check the installation.
- **`env: invalid option -- 'S'`**
  - On systems without `env -S`, put `python3 -IB` before the same
    script and arguments, for example `python3 -IB ~/.agents/context-workbench/install --check`.
    Keep project paths and scope for a project installation.
  - `context-audit` launches other scripts directly. If they fail, report
    the audit as unavailable and ask your site for a supported environment.

### Python and login shells

Run the [Python checks](#2-before-you-start) first.

- **The terminal check fails**
  - Install or select a newer Python. On a Mac, try python.org or Homebrew.
- **The terminal passes but the login shell or agent uses another Python**
  - Check `echo "$SHELL"` and where you set `PATH`. If setup lives only in
    `~/.zshrc` or `~/.bashrc`, check your login profile before editing.
    Zsh usually reads `~/.zprofile`. Bash reads the first available file
    among `~/.bash_profile`, `~/.bash_login` and `~/.profile`.
  - For site-managed Python or conda use the site’s startup instructions.
    Avoid initializing twice. For an app check the environment that launches it.

Repeat the checks in a new terminal. Ask a fresh agent session to run
`python3 --version` again. Still seeing an older version? Ask whoever
shared Workbench with you.

### Session and project questions

- **You're back after a break**
  - Open the folder and branch where you saved your work. [Ask where
    things stand](#when-work-spans-sessions) and compare the answer with
    the state file listed in `context/README.md`.
- **The agent doesn’t seem to know the project**
  - Check that it opened the folder and branch containing your work.
    Ask it to find `context/README.md` and follow the index to the
    state file for your task.
  - [Check your installation](README.md#check). In a project installation,
    run the check from the project folder with any original `--within` flags.
- **Something in the project looks wrong or out of date**
  - **Files and links** · “Use `workbench-check` to check this project’s context files.”
  - **Installation** · “Check the Workbench installation for this project too.”
  - **Decisions** · “Review the content of this project’s context files. Which instructions or decisions look out of date?”
  - Ask for a report first. Choose repairs after reading it.
- **The agent doesn't use the skill you expected**
  - **With a project installation**
    - A personal copy can have the same name. For example, Claude
      Code’s [slash command can select your personal skill](https://code.claude.com/docs/en/skills#resolve-skills-that-share-a-name)
      even in a project installation.
    - Ask for the project file by path. Check the file the tool
      actually opened.

      > Read `.agents/context-workbench/skills/workbench-plan/SKILL.md`
      > in this project. Use it to draft a plan. Show me the plan and wait.

    - If the tool refuses the read, stop that step and any steps
      that need it. Check which project setup the owner intended.
  - **With a personal installation**
    - Try `/workbench-plan Draft a plan to check the fit. Show me the draft and wait.`
      in Claude Code or
      `$workbench-plan Draft a plan to check the fit. Show me the draft and wait.`
      in Codex.
- **Your tool asks permission to run a script or read a file**
  - Check the exact command or path and what it will do. For example, a setup command
    should run your selected checkout's `bin/context-init` on the folder
    you chose. If the path or command is unclear, ask your agent to show it
    before approving. Approve the specific action you intend.
- **Claude Code asks "Allow external CLAUDE.md file imports?"**
  - If you see this when starting a session inside a repository in your workspace, check that the
    path shown is your workspace's `AGENTS.md` before you allow the import.
    For workspace work, start sessions in the workspace folder itself.
- **Codex ignores the rules**
  - A nonempty global `AGENTS.override.md` takes precedence over `AGENTS.md`.
    If Codex is detected, the personal installer stops even for an empty
    override. [Preserve your rules and check installation](#install-messages).
    For a project override, [review project rules](scripts.md#project-wiring)
    with the owner.
- **A Workbench script says `needs Python 3.9.25 or later`**
  - If you see this when your agent runs the script, compare the Python
    versions in the agent session and your terminal. Follow
    [Python and login shells](#python-and-login-shells).
- **Not sure where something belongs, or how something works?**
  - Ask “Where should this go?” or “How does the Workbench work?”
    The `workbench-help` skill answers from the standard.
- **Still stuck?**
  - Ask whoever shared the Workbench with you. If you have access,
    you can also [open an issue](CONTRIBUTING.md).
    Use a small example with made-up paths. Leave private data and
    project details out of public issues.

### Personal home setup stopped

You can open `~/.agents/context-workbench/getting-started.md` directly
even when discovery fails. Preserve the files. Never create an empty
index to hide a missing one.

- **Setup stopped before activation**
  - A pristine `context/README.md.new` with the expected home instructions
    in order can indicate incomplete setup. The staged index alone is
    ambiguous. Don’t rerun ordinary setup to repair it.
  - Only the original checked setup or your confirmation of the exact
    retained files permits completion. Check every remaining write against
    [the publication order](scripts.md#home-checks). If uncertain, preserve
    and review the files before starting over.
- **Active, verification pending**
  - A valid `context/README.md` activates home. Keep it and restart
    verification. Without fresh setup evidence for this target, complete
    the applicable upgrade checklist first. Missing `verified` alone proves nothing.
- **Damaged or ambiguous**
  - Stop for missing instructions, an invalid marker, competing indexes
    or a lost active index, even before first verification. Restore from
    a confirmed copy with the owner. Preserve edits and restrictions.
    Recheck discovery, bounded lint, affected placements and client startup.
- **Retiring home**
  - Before reverting to older tools, review restrictions, preserve records
    privately and remove only approved additions and matching registration.
    Recheck children. Uninstalling alone leaves the context root in place.

## Other ways to install

### Choose a Workbench release

- **Check the copy you just cloned**
  - Open a terminal in the Workbench folder. Check that
    `git rev-parse --show-toplevel` names that folder and
    `git remote get-url origin` names the trusted repository. Read the
    full *commit ID* (the exact revision) with `git rev-parse HEAD`.
    For v0.5 or later confirm `templates/WORKBENCH.md` is a regular file.
    Stop on any failure or unexpected result.
  - For a new project you can use the trusted default branch, `main`.
    Return to your install step. A commit past a release can support
    ordinary work but can’t verify a release.
- **You need a particular release**
  - Use the release agreed with the project owner. A *tag* names it.
    Get the tag and full commit ID from the maintainer. If the installation
    owner confirms the release in this checkout and the commit matches,
    return to the install step. Stop on a conflict.
  - To check the announcement yourself, follow just
    [Verify the release on main](tester-migration.md#verify-the-release-on-main).
    Keep that terminal open. Continue only after `Verified` with the
    expected tag and commit. Already at that commit? Return to setup.
  - To select it in a **new, unused clone** with Git 2.23 or later,
    [check for local work](README.md#update) first. Stop on changes.
    Run `git switch --detach --no-overwrite-ignore "$commit"`. Stop on
    failure. Confirm `git rev-parse HEAD` matches, repeat the clean status
    and template checks. This pins the copy at one commit. Agree on
    any later switch with the owner.
- **Already in use or a check failed?**
  - Preserve the copy and [check with the owner](#install-messages).
    Don’t switch an existing installation here.

Return to the original terminal and folder. Keep the paths and scope
you set there. Before recording a release, check `Checkout` with
`./install --version` by itself in the selected Workbench checkout.

### Install inside one project

This keeps setup inside one project and connects both tools. The
installer adds rules to `WORKBENCH.md`, a pointer to `AGENTS.md` and
an `@AGENTS.md` import in `CLAUDE.md`. It links skills under
`.agents/skills/` and `.claude/skills/`. In Git it can also edit
`.gitignore`. Review the proposed changes and the result. Keep the
Workbench checkout, skill links and private settings out of commits.

- **Joining a project with a Workbench index?**
  - [Read the instructions first](#join-an-existing-project). Agree on
    a matching release. Use steps 1–4 only. Don’t convert instructions
    or run `context-init` here.
- **Starting a new root?**
  - [Choose a private folder or shared repository](#set-up-a-project).
    For a new repository run `git init` at the chosen top level before
    setup. Follow all six steps.
- **Already installed here?**
  - [Check that installation](README.md#check). To change versions
    [use Update](README.md#update).

Workbench procedures start with project skills only. If a personal skill
has the same name, [check which copy loaded](#session-and-project-questions).

1. **Start in the project’s terminal.**
   - **Tutorial or new private workspace**
     - In a fresh plain folder, run `git rev-parse --show-toplevel`.
       Expect “not a git repository”. If you get a path, choose a folder
       outside that checkout. For other failures, stop and check Git access.
   - **Git project**
     - Start at the top of the checkout. A *linked worktree* is another
       working folder for the same repository. In a permitted terminal,
       `git rev-parse --absolute-git-dir` and
       `git rev-parse --path-format=absolute --git-common-dir` identify
       its own Git directory and the shared one.
       [Check access to both](scripts.md#project-wiring). Stop if a
       command fails or a needed directory is outside your access.
     - Repeat only approved extra `--within DIR` options on project install,
       check and each context script, even in a new shell. For scripts
       keep `--within "$project"` too. Run `--version` alone.
   - **Existing notes or instructions**
     - [Agree on a migration](#migrate-an-existing-project) before writing.
       Keep any existing Workbench root.
   - **Remote session**
     - [Check access on that machine](#set-up-the-workbench-on-a-remote-linux-host) first.
2. **Choose the parent rules.** Workbench saves *placement* for this copy,
   including the physical project path, checkout and choice of parent rules.
   Look in `WORKBENCH.md` in a plain folder or the ignored
   `.agents/context-workbench-local.md` in Git.
   - Use `--standalone` only when no enclosing workspace rules apply.
   - Otherwise use `--parent-rules "relative/path/to/rules.md"` instead.
     Supply the current rules in a nonempty regular file inside this
     project. A copied pointer, symbolic link or path containing `..`
     won’t work. Keep private copies ignored and untracked. Unsure? Ask the owner.
3. **Get Workbench.** Set both paths in the project folder.

   ```bash
   project="$(pwd -P)"
   src="$project/.agents/context-workbench"
   ```

   If the destination is occupied, [check the source or link](#install-messages)
   and any saved placement with the owner. Stop on a mismatch.
   Only for a free destination, run

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git "$src"
   ```

   **Stop if the clone fails.** [Check the copy](#choose-a-workbench-release)
   in `"$src"` before running its installer. Use the agreed release for
   an existing project. Return to the project terminal with `project` and
   `src` still set.
4. **Install and check.** Apply step 2’s choice, any extra scope and
   [your Codex size limit](#install-messages).
   - **Joining a shared root**
     - Keep the shared instructions. Stop if setup wants to change them.
       A fresh clone without saved placement can’t preview a conversion.
       Use a matching checkout or ask the owner to [preview the update](README.md#update)
       in an established installation. Don’t add `--update-rules` here.
   - **Adding Workbench for the first time**
     - Will setup change the pair when either file is tracked, replace
       managed rules or convert an inline block? Review `AGENTS.md` and
       `WORKBENCH.md` together with the owner. Only for an approved change,
       add `--update-rules` to install. Leave it off the check.

   ```bash
   "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   The installer lists changes. The check should finish silently with
   exit 0. [Stop on failure](#install-messages). **Joining?**
   [Compare the selected installation](#compare-the-selected-installation)
   before reading saved work. Skip steps 5–6.
5. **Create files only for a new root.** For a migration wait until the
   agreed step. Registration is off unless you selected a list. Keep the
   same scope and your custom limit on lint.

   ```bash
   "$src/bin/context-init" --within "$project" "$project" &&
     "$src/bin/context-lint" --within "$project" "$project"
   ```

   Keep the successful setup output. `created:` can include starter
   files the installer left for `context-init` to fill in. Read every
   `to do:` and the separate registration result. Expect silent lint
   and exit 0. On failure stop and preserve the files. If the plan needs
   manual edits, finish the approved edits and lint again before verification.

   - **`Fresh setup:`**
     - Paste `context root:`, `created:` and `to do: Fresh setup:` from
       this run into the chat in step 6.
   - **`Existing work:`, missing output or a changed upgrade target**
     - Even a `.venv` folder counts as earlier work. Keep it. In step 6
       [check outstanding upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do)
       with the owner. Reuse steps you can confirm. Do this if neither
       label appears too.
6. **Open a fresh chat in this folder.** For the tutorial,
   [start Session 1](tutorial/README.md#session-1-set-up-the-project).
   Otherwise [follow steps 3 and 4 of Set up a project](#set-up-a-project)
   to finish `AGENTS.md`, decide on the first version entry and future
   patches, and verify the whole project.

   For a separate check of just `AGENTS.md` in the project folder,
   repeat any approved extra `--within` options and custom lint budget.

   ```bash
   .agents/context-workbench/bin/context-lint --within "$(pwd -P)" "$(pwd -P)/AGENTS.md"
   ```

   Expect no output and exit 0. On managed Linux, a plain folder may show
   an empty, read-only `.git`. File lint can still pass. Run the installer
   check in the terminal where you set up the project so it can verify
   Git tracking and ignores.

[Choose a private list of roots](#choose-a-private-list-of-known-roots) · [Allow your own skills](#personal-skills-in-a-project) · [Start using the project](#5-the-daily-routine)

### Set up the Workbench on a remote Linux host

The agent can have different access from your shell on the same machine.

#### 1. Check which machine and Python your agent uses

In the remote terminal, open a trusted folder and
[start your agent there](#2-before-you-start).
Run these commands in the terminal and ask the agent to run them too.

```sh
hostname -s
pwd -P
command -v python3
python3 --version
```

- **Compare host and folder**
  - A symbolic link can make the physical path differ from what you
    typed. Wrong host or physical path? Stop and reconnect before setup.
- **Check Python in both places**
  - Both need `python3` at 3.9.25 or later. For an older version use
    your site’s environment. If the site gives you a directory containing
    `python3`, replace the example path below before starting the client.

    ```sh
    export PATH="/path/to/your/site/python/bin:$PATH"
    python3 --version
    ```

  - For an editor or app, use the environment that starts the client.
    Repeat the check in a fresh session. Limited to this folder?
    [Prepare Python inside the project](tutorial/README.md#prepare-python-inside-the-project).

#### 2. Choose a checkout the agent can use

[Joining a project?](#join-an-existing-project) Follow its installation
choice. Don’t probe another copy. For an installed project, check placement
and parent rules first. For a new setup, give the agent only the full path
of a trusted checkout it may use.

Ask it to read `skills/workbench-check/SKILL.md` there and run
`bin/context-lint --help` with its usual permissions. Help and exit 0
show that the script starts with that Python. The installation and
project still need checking.

| What the session can use | Setup |
|---|---|
| Your personal checkout and skills | [Check your installation](README.md#check) or [install it](#step-1-clone-the-workbench). |
| A specific checkout outside the project | [Use that copy](#custom-setup-from-your-terminal). Check access and setup in each project. |
| Only software inside the project | [Install inside it](#install-inside-one-project). Test the script from the agent session. |

A refusal stops the affected step. For a new setup choose a permitted
location. Test it in a fresh session. A successful terminal check tells
you only what the terminal can do.

#### 3. Check the installation from a fresh session

Need project files? [Set up the project](#set-up-a-project) first.

- **Rules and skills**
  - Ask which rules are active and which file provides `workbench-check`.
    Confirm the chosen checkout. If the skill is missing, check the open
    folder and permission to read that file.
- **Project files**
  - Ask the agent to find the root and run lint. Check that the folder
    contains the intended `context/README.md`. Expect silent success and exit 0.
- **Installation**
  - [Run the installation check](README.md#check). If the agent can’t check
    Git tracking and ignores, run that same check in the permitted remote
    terminal. Report it separately from lint. [Project wiring](scripts.md#project-wiring)
- **Several projects**
  - An audit using a list needs an enabled private list. In Git, its
    protection must be checkable. If unavailable, audit a named project
    from a permitted session instead. For a project installation, run
    this in the project folder with approved extra `--within` options
    and any custom budget.

    ```bash
    ./.agents/context-workbench/bin/context-audit --within "$(pwd -P)" "$(pwd -P)"
    ```

    This skips the list. If checking placement needs Git, use the remote
    terminal. To [check the list itself](#choose-a-private-list-of-known-roots)
    omit only the final folder argument. Keep the scope.

### Custom setup from your terminal

Already installed and checked? Keep `src` and `project` and go to step 3.
For existing notes, [agree on a migration](#migrate-an-existing-project)
first. For a shared project [check its installation choice](#join-an-existing-project).

1. **Confirm the project and checkout.** In the project folder, set
   `project="$(pwd -P)"` and `src` to your chosen checkout’s absolute path.
   For example, only for a copy in `tools/Workbench copy` use
   `src="$project/tools/Workbench copy"`.
   - In Git, ignore that copy before setup, for example in a regular
     clone’s private `.git/info/exclude`. [Check your chosen release](#choose-a-workbench-release).
   - [Follow the same parent rules and scope choices](#install-inside-one-project).
     Replace `--standalone` when parent rules apply. Keep approved extra
     `--within` options on both installer calls and all context scripts.
     Check access in every project using a shared copy. With project-only
     access, keep the checkout inside the project.
2. **Install and check.** Apply the [rules review and budget](#install-inside-one-project)
   before writing. For an existing shared root stop if setup would change
   instructions. Use a matching checkout or the owner’s upgrade route.

   ```bash
   "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   Expect the check to finish silently with exit 0. Stop at any error.
3. **Create files only for a new root.** Existing root?
   [Compare the selected installation](#compare-the-selected-installation)
   and stop here. For a migration wait for the agreed step. Use the
   installed link so any saved list belongs to this project, even with
   extra scope.

   ```bash
   "$project/.agents/context-workbench/bin/context-init" --within "$project" "$project"
   ```

   Stop on failure. Read each `to do:`. Complete `AGENTS.md` with the
   project purpose, rules and privacy limits. Keep existing instructions
   and `@AGENTS.md` in `CLAUDE.md`. Keep `context root:`, `created:` and
   `to do: Fresh setup:`. If any are missing, [check upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do).
4. **Verify the result.** Keep approved extra scope on both commands
   and any custom budget on lint only.

   ```bash
   "$src/install" --project "$project" --check &&
     "$project/.agents/context-workbench/bin/context-lint" --within "$project" "$project"
   ```

   Expect no output and exit 0 from both. Stop on failure. Ask a fresh
   chat which project rules it loaded and which setup skill it opened.
   Expect your checkout’s `skills/workbench-setup/SKILL.md`. Give it the
   successful setup output and [review the first version decision](#set-up-a-project).

#### A personal installation at another path

- **New installation**
  - Clone at your chosen location. Set `src` to its absolute path.
    [Check the copy and release](#choose-a-workbench-release). Inspect
    `~/.agents/context-workbench`. A broken link still occupies the name.
    Only if it’s free, run

    ```bash
    mkdir -p "$HOME/.agents" &&
      ln -s "$src" "$HOME/.agents/context-workbench"
    ```

  - Run `"$src/install"` and then `"$src/install" --check`. Stop on failure.
    Expect no output and status 0 from the check. Keep the link so the
    personal instructions resolve. The default private list stays in `~/.agents/`.
- **Moving an installation**
  - Confirm who uses this copy and where the links point. Stop if the
    move would break another project’s installation. [Check for local work](README.md#recover-from-local-changes-in-the-installed-copy).
    After an agreed move, confirm `~/.agents/context-workbench` points to the
    new copy. Keep the list and any custom choice. Rerun the same install and check.

#### A new clone, worktree or move

- **New clone or worktree**
  - [Join the project](#join-an-existing-project) in its recorded mode.
    Keep `Context root: .` in Git.
- **Moved plain folder**
  - Confirm the physical path and correct only the path on line one of
    `WORKBENCH.md` with the owner. Keep `standard:` and the version field.
    For an inline layout, [check the move procedure](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
    before editing.
- **Project installation**
  - [Reconfirm placement and parent rules](#install-inside-one-project)
    for every new copy, move or change of enclosing workspace. Pause
    Workbench until confirmed. [Check project wiring](scripts.md#project-wiring).

Recheck the installation and lint the root. If registered, update your
private list in a permitted session.

## Optional settings

### Optional home context

With a **personal installation**, you can make your home folder
(`~/`) a *workspace context root*. It can keep a decision that applies
across projects, such as how you label plots. A project still owns
its figures, decisions and logs. **Skip this if you only need project
records.** Installation alone sets up the tools without creating a home context root.

1. **Decide whether the extra responsibility is worth it.**
   - A damaged home can pause work in nested projects and in folders
     without their own context root. Claude Code may ask about importing
     home instructions. Opening all of home can give a client access to
     unrelated files. Prefer a narrowly scoped session. Workbench limits
     its checks, not the client's own access.
2. **Check the proposed paths with your agent.**
   - Ask whether a dotfile manager or external Git directory controls
     them. Stop for Git, syncing or sharing of home or those paths,
     symlinks, existing files, conflicting homes or uncertain access.
     An unrelated synced folder elsewhere is fine. Review parent rules,
     any project installation placements and the [local tools that can
     reach home](scripts.md#home-checks). Never search home.
3. **Review the exact changes before approving.**
   - Ask for the personal home procedure in `workbench-setup`. It adds
     `~/WORKBENCH.md`, `~/AGENTS.md`, `~/CLAUDE.md`, `~/context/`,
     `~/logs/` and `~/notes/`. Global client preferences and permissions
     stay where they are. No existing material is imported.
   - Avoid concurrent edits and new client sessions until activation finishes.
     Verify the installation and the context root separately.
   - Keep the `context root:` and `Fresh setup:` lines. Approve the first
     version separately.
     Reopen each client you use. Decide whether to register home only
     after verification. [If setup stops](#personal-home-setup-stopped)

### Choose a private list of known roots

A list lets an *audit* check several projects at once. Personal setup
normally registers roots in `~/.agents/context-workbench-roots.txt`.
Project registration defaults to off. Saving a different path neither
moves entries nor fills the list.

Use a regular private file outside `~/notes/` with no other hard links.
A symbolic link anywhere in the path prevents registration and audit
even if you skip home setup. In Git, keep the list ignored and untracked.
In project mode the list and folders must be within approved scope.

In the Workbench checkout, choose a command. For a project installation
set `project` to the physical project path. Add `--project "$project"`
and any original `--within` options to each installer command.

| What to do | Command |
|---|---|
| See the current choice | `./install --show-roots-file` |
| Save a list path | `./install --roots-file "/absolute/path/to/roots.txt"` |
| Turn the list off | `./install --roots-file none` |
| Restore the default | `./install --reset-roots-file` |

A custom personal checkout can suggest a private file beside it.

1. **Check entries privately.** Keep existing entries. With the owner’s
   approval for the list and path, put one physical path per line from
   `pwd -P` in each root. A literal `~/` won’t work. Never edit around
   a denied registration.
2. **Audit without naming folders.** Include your custom lint budget.
   - Personal · `~/.agents/context-workbench/bin/context-audit`
   - Project · `"$project/.agents/context-workbench/bin/context-audit" --within "$project"`
     with approved extra scope. Use this installed path even for a custom
     source. With several `--within` paths a direct call from the source
     can’t identify the saved list.
3. **Compare with your list.** Check `All-roots coverage`, unavailable
   checks and blocked entries. Two entries may reach the same root.
   Complete coverage can still include findings. [Read the exit codes](scripts.md#context-audit-folder).
   List unavailable? [Name only folders you can check](#3-check-the-installation-from-a-fresh-session)
   and report the gap.

[How the list of known roots works](scripts.md#the-list-of-known-roots)

### Personal skills in a project

Skip this if you want project skills only. After wiring the project, you can ask
`workbench-setup` to show, replace or clear your list, or run the same installer yourself.
Use the `src` and `project` from setup in the same terminal. In a new
terminal, start at the project folder and set `project="$(pwd -P)"` and
`src="$project/.agents/context-workbench"`. Repeat the original `--within`
options if you used any.

- **View your directories**
  - `"$src/install" --project "$project" --show-personal-skills`
  - `[]` means project skills only for now. With `personal skill settings unavailable`,
    the saved choice couldn’t be checked, even with exit 0. Keep settings
    intact. Report the gap privately. A denial stops personal lookup.
- **Replace your list with one directory**
  - Choose the actual folder containing skill folders. In the
    [linked skill example](make-it-yours.md#using-your-skills-in-a-project-installation)
    that’s the full path to `my-tools`, containing `usage-check/`.
    Select only directories you want searched. Workbench won’t follow
    a link from `.agents/skills/` outside your selection.
  - `"$src/install" --project "$project" --personal-skill-dir "/absolute/path/to/my-skills"`
  - To choose several directories, repeat `--personal-skill-dir` in one
    command. The installer saves the paths without opening them.
- **Switch back to project skills only**
  - `"$src/install" --project "$project" --no-personal-skills`

The choice belongs to your account in this project.

During a Workbench procedure, this choice applies even if you name a personal
skill or extra guidance file in chat. The client can still advertise skills at
startup. When you opt in, personal lookup stays in your selected directories.
A sandbox refusal ends personal lookup for that session. The agent tells you
what it couldn't check. A step that needs the unavailable skill and any steps
that depend on it stay blocked. Independent project checks continue. Keep
personal paths in private settings or chat.

### Set up another agent

The installer configures Claude Code and Codex. We’ve tested both.
In an earlier Kilo CLI trial the rules and skills loaded and the saved
files matched the tutorial checks through Session 2. This was a check
of the files. Sessions 3–5 remain unverified for Kilo.

1. **Find where the agent loads rules and skills.** Look in its setup guide,
   or ask the agent which startup instruction file and skill directories it
   uses for this account and project.
2. **Use the installation the project selects.**
   - **Personal** · Keep the [personal path](#a-personal-installation-at-another-path).
     Check project instructions first. Only when personal rules apply
     should the tool read `~/.agents/context-workbench/templates/WORKBENCH.md`
     and use personal skills.
   - **Project** · Follow the project’s `AGENTS.md` and `WORKBENCH.md`.
     Keep placement, scope and skill rules. Don’t register this copy
     across your account.
   - Follow the tool’s instructions. If it can’t respect these limits,
     stop before opening project data.
3. **Check from a fresh session.** Open it in the project you want to work
   on. Ask it to use `workbench-help`, show which skill file it read and
   find the project’s context root. If you normally start in a child folder,
   open the check there. Compare the reported paths with the checkout and the
   folder that holds your project’s `context/README.md`.
   Confirm the selected checkout, permissions and version before relying on it.
