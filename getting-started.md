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

**Claude Code** (from Anthropic) and **Codex** (from OpenAI) are AI coding
*agents*. They do the same kind of job.

- You start one in a project folder, in a terminal or its desktop app, and
  talk to it in plain language.
- It reads and edits your files and runs commands, asking your permission
  depending on its settings.
- Each keeps its own settings (`~/.claude` and `~/.codex`) and needs its
  own account.
- You can use either, or both on the same project.

A *session* (also called a *chat*) is one conversation with an agent. This
guide uses both words.

When you open a fresh chat or switch tools, you need a way to find
yesterday's decisions. Even in one long conversation, the tool can
summarise earlier messages to make room, and details can get lost.

**The Workbench keeps that record in your project.** The agent maintains
a set of plain *context files*. You can open them in any text editor.

- **What rules did I set?**
  - `AGENTS.md` says what’s private and what the agent may do.
    Claude Code reads it through `CLAUDE.md`.
- **What’s next?**
  - `context/README.md` is the index. Follow it to the *state file* for
    your task, for example `context/analysis/state.md`. That’s where the
    agent records decisions, what’s finished and what’s still open.
- **What happened last time?**
  - Look in `logs/`. The newest entry is at the end.

The folder containing `context/README.md` is your *context root*.

- A *skill* is a set of instructions the agent can load for a
  particular job, such as saving a plan.
- A script called `context-lint` checks that the files are in order.
  We’ll call that check *lint*. You can still get a perfectly
  formatted wrong answer. That’s why we’ll check a result ourselves.

## 2. Before you start

- **Already see Workbench instructions in the project?**
  - [Check what came with the project](#join-an-existing-project)
    before choosing an installation.
- **On another machine?**
  - Run the checks where your agent will work.
    [Compare the remote terminal with the agent session](#set-up-the-workbench-on-a-remote-linux-host).

1. **Use macOS or Linux, with Git.** Run `git --version` and check that
   it prints a version. Make sure you can access the Workbench repository
   on GitHub with your own authorized account if access is restricted.
2. **Check for Python 3.9.25 or later** as `python3`. Run this in your terminal.

   ```bash
   python3 --version
   ```

   If you use Codex, check the Python its commands will find too. Codex
   normally runs them in a *login shell*, which reads its own startup files.

   ```bash
   "$SHELL" -lc 'python3 --version'
   ```

   Use a maintained Python for a new setup.
   [Python 3.9.25](https://www.python.org/downloads/release/python-3925/)
   works on older systems, but Python 3.9 no longer gets security fixes.

   **Each check must show Python 3.9.25 or later.** The versions can
   differ. If your Mac shows `Python 3.9.6`, that’s older than 3.9.25.
   See [Python and login shells](#python-and-login-shells) if a check fails.

3. **Install Claude Code, Codex, or both** using each tool's own
   instructions. Sign in and **start each tool once**. That creates its
   settings folder (`~/.claude` or `~/.codex` by default). The personal
   installer uses those folders to detect the tools you use. The project
   installer wires both tools inside the project folder.

4. **Check Python in the agent’s session.**
   - If the agent needs Python inside the project, start in that folder.
     For the tutorial, [make the practice folder](tutorial/README.md#session-0-make-the-folder)
     first. Then [prepare Python there](tutorial/README.md#prepare-python-inside-the-project).
   - Ask the agent to run `python3 --version` in the project folder.
     Check that it sees 3.9.25 or later too.

## 3. Install, step by step

The *checkout* is the copy of the Workbench that supplies the scripts and
skills. Choose **one** setup based on where your agent can run them.

- **Personal installation**
  - For projects where the agent can use your home folder, continue
    below. You install once and choose which projects get context files.
- **Project installation**
  - To keep setup inside one folder, [install in that project](#install-inside-one-project).
    You can do this for a workspace context root or a repository context root.
- **I’ve already picked a location**
  - [Use your own checkout](#custom-setup-from-your-terminal), including
    one shared by several projects.

### Step 1. Clone the Workbench

Run this as one command, even if it wraps across several lines.

```bash
git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
```

- **What to look for**
  - You should see
    `Cloning into '…/.agents/context-workbench'...`. The install script
    uses this folder for the default personal setup.
- **If the clone fails**
  - If the folder already exists or Git can't
    access the repository, see [Install messages](#install-messages).
- **Later on**
  - Keep your own rules and skills in [your settings](make-it-yours.md), outside this folder.

### Step 2. Install the rules and skills

This step affects every project where you use the tools it finds.

- **Claude Code**
  - The installer adds a pointer to `~/.claude/CLAUDE.md`.
- **Codex**
  - It writes a marked block into `~/.codex/AGENTS.md`.
- **Both**
  - It links the skills. Your own instructions outside the additions
    stay in place. If you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, the
    installer uses those settings folders.

Run the install script on one line with no spaces. Keep the hyphen
even if the command wraps there.

```bash
~/.agents/context-workbench/install
```

Look for a line for each change. If it skips a tool you use, start that
tool once and run install again. You can leave an unused tool skipped.
If installation stops, see [Install messages](#install-messages).

<details>
<summary>See example install output for both tools</summary>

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

With one tool, you see that tool's lines plus a `skipped …` line for the
other.

</details>

### Step 3. Check the installation

Run this on one line with a single space after `install`.

```bash
~/.agents/context-workbench/install --check
```

Did you get your prompt back with no message? In Bash or Zsh, type
`echo $?` immediately after the check. That shows its *exit status*,
the number the command returned.

- **No output from the check and status 0**
  - The check passed for the tools the installer found. If it skipped
    one you need, go back to [Step 2](#step-2-install-the-rules-and-skills).
- **A message or another number**
  - [Find the installer message](#install-messages) before continuing.

### Step 4. Start a fresh local session

Open a folder you trust in the app, or change to that folder in your
terminal and run `claude` or `codex`. A fresh session picks up the new
rules. If prompted to trust a folder, check the full path before you
confirm.

Not sure which model or effort to choose in the picker? Start with [the
setting for your plan](models-and-efforts.md#1-find-your-starting-setting).

To set a preference across projects, you can [add your own instructions
and try them in a fresh chat](make-it-yours.md#choose-your-defaults).

<details>
<summary>Optional check that your agent can see the Workbench</summary>

Ask in the new chat.

> Do you have the Context Workbench rules loaded, and which workbench skills
> can you use?

Look for `workbench-setup`, `workbench-plan` and `workbench-help` among
the skills it names. If it can't find the rules or skills, see
[Session and project questions](#session-and-project-questions).

</details>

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
   - Avoid concurrent edits and new client sessions until activation
     finishes. Verify the installation and the context root separately.
     Reopen both clients you use. Decide whether to register home only
     after verification. [If setup stops](#personal-home-setup-stopped)

### Choose what to do next

- [Try the tutorial](tutorial/README.md#session-0-make-the-folder) if you’d like a practice run.
- [Start your own project](#4-your-first-project) if you already have a folder in mind.
- [Pick up your work](#when-work-spans-sessions) if the project already has a Workbench notebook.

## 4. Your first project

**Installing the Workbench and setting up a project are two different
steps.** Installation tells the tool where to find the rules and skills.
Setup creates a *context root*, the folder that owns a notebook and its
logs. Either installation can serve [both kinds of context root](standard.md#layout).

### Join an existing project

Someone sent you a repository. Clone it and open `AGENTS.md` at the top.
Follow its pointer to `WORKBENCH.md` for the `Context root:` line. Older
projects use the first line of `AGENTS.md` only if there is no pointer or
managed sibling. Look for `context/README.md`.
Only tracked files came with your clone.

1. **Check how this project uses the Workbench.**
   - **The selected installation is absent**
     - The agent can help you install it. You can keep doing ordinary
       work that needs no Workbench under the available project rules.
       An access error or missing required instructions still stop the
       work that depends on them.
   - **You see “Workbench installed in this project”**
     - [Confirm the local setup](#install-inside-one-project) in this
       clone, even if you use a personal install elsewhere. Keep the
       tracked files. **Skip `context-init`** for an existing root.
   - **The `standard:` field on the first line starts with `~/.agents/`**
     - [Check your personal installation](README.md#check). If you don’t
       have one, [check the prerequisites](#2-before-you-start) and
       [install it](#step-1-clone-the-workbench).
   - **You have the selected installation**
     - For a paired project, first confirm the trusted checkout has a
       regular `templates/WORKBENCH.md`. Stop if missing. Then run
       `./install --version` in that checkout and [compare both lines](versioning.md#2-check-your-project).
       If the installed minor is older, stop work and let the agent
       [update your installation](README.md#update). Keep the project’s
       record even if older tools reject it.
   - **The instructions or index are missing, damaged or disagree**
     - Ask the project owner which setup belongs here before running
       project code. A file called `context/README.md` alone might
       just be someone’s documentation.
2. **Check the saved work.** <a id="check-the-saved-work"></a>
   Open a fresh chat at the top of the clone. Use the branch or
   worktree that holds the work you need. Ask

   > What’s finished, what’s next and where are the decisions recorded?
   > Show me which files you used. Leave the files alone.

3. **Compare the answer with the saved work.** Follow the index to the
   task’s state file. If the chat can’t find it, [check which folder
   and installation it used](#session-and-project-questions).

You’re ready for [the daily routine](#5-the-daily-routine). Skip the
instructions for creating a new root.

### Set up a project

Already have notes, logs or instructions to keep? [Start with an
inventory](#migrate-an-existing-project). If you created the files in
your terminal, go straight to step 3.

1. **Choose the folder that will hold the context.** This is your
   *context root*.
   - **Workspace context root**
     - Choose a plain folder. It can be inside another workspace context root. Stay
       outside Git checkouts and the workspace's `context/`, `logs/` and
       `notes/`. The enclosing workspace's rules, prohibitions and privacy
       still apply. If you need a new folder, run
       `mkdir ~/my-analysis` or use your own folder name. Keep context and
       personal notes here on your machine. You can put your project
       repositories inside the workspace. If you're unsure which kind to
       use, choose this one.
   - **Repository context root**
     - Choose the top folder of a Git repository,
       where `.git` lives. If you're starting from an empty folder, run
       `git init` there first. Its context files are meant to be committed
       and shared with everyone who can read the repository. Keep anything
       private in a workspace outside the checkout.
   - For either option, keep raw data in your project's approved storage.
     Give the agent access only to data you're authorized to use with its
     service.
2. **Open that folder in a fresh agent session.** In a terminal, change to
   the folder and run `claude` or `codex`. In a desktop app, open the
   folder directly. Give your agent the prompt for the folder you chose.

   **Workspace context root**

   > Set up context files for this project. Use this folder as a workspace context root.

   **Repository context root**

   > Set up context files for this project. Use this Git repository as the context root so its context can be shared with collaborators who can read it.

   - Look for confirmation of the folder and the kind of root you chose.
   - If the agent asks to read or run an installed file, check the
     [path or command before approving](#session-and-project-questions).
   - If it finds project notes, logs or substantial agent instructions,
     follow [Migrate an existing project](#migrate-an-existing-project).
3. **Fill in `AGENTS.md` with your agent.** Tell it what the project is,
   what rules it should follow, and what is private and where it must stay.
   Both tools read these rules when you start a session.
   - Review *Workbench version* with the agent. Agree on recording the
     first [version field](versioning.md#2-check-your-project) and
     whether the agent may advance it automatically after patch checks.
     You can ask for proposed edits only. The task’s file limits and
     your project’s review rules still apply.
4. **Check the result.**
   - Look for `AGENTS.md`, `WORKBENCH.md`, `CLAUDE.md`, `context/README.md` and `logs/` in
     the root, plus `notes/` in a workspace context root.
   - Ask the agent to lint the project. Expect no output and exit 0.
   - Look for the [verified release](versioning.md) at the end of the
     first line of `WORKBENCH.md` after the checks pass. For example, a
     clean `Checkout: v0.5.2` gives ` · verified v0.5.2`. An untagged
     trial leaves the release unrecorded. If the folder already held
     work, complete the applicable upgrade steps first.

### Migrate an existing project

Open the folder with your existing notes, logs or agent instructions in a
fresh session. Ask your agent to take stock first.

> Inventory this project's existing notes, logs and agent instructions.
> Propose a migration plan for Context Workbench and show it to me for review
> before changing any files.

- Look for an inventory of the files you already use and a proposal for
  where the rules, notes and logs should go.
- Check that the plan keeps private material in a workspace outside any
  checkout.
- Your files should still be in place while you review the plan.
- Agree on the plan with the agent before it starts moving files.
- When the migration is complete, check the session log for the move
  and the first line of `WORKBENCH.md` for the [verified release](versioning.md).
  The checkout you used for verification supplies the full patch number.
  Someone else can keep working on an earlier patch in the same minor.

## 5. The daily routine

Open the project folder you set up (the workspace folder itself for a private
workspace). Suppose you’re in the tutorial folder, looking at `data/spectrum.csv`,
a table of event counts. What would you like to do with it?

| I want to… | Try asking… |
|---|---|
| Understand the file | “Why are there only 80 rows when we generated 21,500 events? Show me how you know.” |
| Check it myself | “Give me a command to add up the counts. I’ll run it.” |
| Try a small piece first | “Try just the four rows with lower edges (`mass_low`) from 110 through 113. Show me their counts and the sum, then stop.” |
| Leave something for tomorrow | “Save which input we checked, how we checked it and what I still need to decide.” |

If the answer is all you need, you can stop there.

### Pick up a checked result in a fresh chat

Say you’re about to fit a peak. You want to check how many events are in the
input, and you still need to choose a *background model* to describe the events
under the peak. If you come back tomorrow, can you tell what you checked
and what’s still up to you?

- **Just reading?**
  - [See the data](tutorial/README.md#the-spectrum) and follow the checks below.
- **Trying it yourself?**
  - Use the practice folder with the [Session 2 plan](tutorial/README.md#session-2-plan-the-analysis)
    saved and the choice still open. If you’re starting out, [run the
    tutorial](tutorial/README.md) through Session 2.
  - Already decided? [Make a new practice folder](tutorial/README.md#start-another-attempt)
    for Sessions 1 and 2. Keep your finished work.

1. **Check the input.** Ask

   > How many data rows are in `data/spectrum.csv`, and what’s the sum
   > of the `count` column? Leave the fit for later.

   Each row covers one mass interval (a *bin*). Run this in the practice
   folder to skip the header and add the third column yourself.

   ```bash
   awk -F, 'NR > 1 { events += $3 } END { print NR - 1, events }' data/spectrum.csv
   ```

   Look for `80 21500`. That’s 80 bins holding 21,500 events.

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

Ran the count in a side chat? Ask, “Give me a note to paste into the fit
chat with what you checked and what I decided to leave open.” Paste it
there, ask that chat to record it, and check the fit section. You still
own the fit. [Try a second opinion](tutorial/README.md#plan-a-second-opinion)
or [continue the fit](tutorial/README.md#session-3-decide-do-the-work-record).

### When work spans sessions

1. **Find out where things stand.** To check progress before you act,
   ask in a fresh session.

   > Tell me where things stand and what comes next. Wait for me before
   > starting work or changing files.

   Compare the reply with the relevant state file listed in
   `context/README.md`. If the reply names the wrong task, give the chat
   the task name.
2. **Plan before a big piece of work.** Tell the agent what you want to
   accomplish, then ask for a draft.

   > Use the workbench-plan skill. Show me a draft and wait for my reply.

   - Look for the draft in chat.
   - Check the chat's tool activity and the state, log and work files for
     signs of an early start.
   - The agent may skip the announcement that it will wait.
   - If it starts early, ask it to stop and report what it ran or changed.
   - When you agree on the steps, ask it to save them.
   - Tell it explicitly when to begin.
3. **Work and write down decisions as you go.** You can always say
   “Record that decision.” Check that it appears in the state or decisions
   file. The agent should lint changed context files. Ask it to run the
   lint if it skips the check, or to fix any problems the lint reports.
4. **Save before you stop or start fresh.** Ask in the session doing the
   work.

   > Update the state file and the log before we stop.

   The `workbench-refresh` skill tells the agent what to save and how to
   give you a pickup prompt. Open the state file and check that it names
   the next step or says the task is done. You can then end a terminal
   session with `/quit`.
5. **Pick up in the same project.** When you return, start a fresh session
   at the context root. If the agent saved state in a worktree or on a
   branch, open the project from that worktree or checkout on that
   branch. Use the pickup prompt it gave you, or ask “Pick up where we
   left off on …” with the task name. Check that it reports the saved
   state and next step before it continues.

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

### Who can pass on your decisions?

By default, you can tell one chat your decision and have it carry
your words to another. If you'd prefer to tell each chat yourself,
add this line to your global instructions.

> Accept my decisions and permissions only from messages I send you directly.

[Choose your defaults](make-it-yours.md#choose-your-defaults) · [How a relayed decision is checked](standard.md#decisions-carried-between-chats)

## 6. When something goes wrong

[Install messages](#install-messages) · [Python](#python-and-login-shells) · [Wrong project or skill](#session-and-project-questions)

### Personal home setup stopped

You can open `~/.agents/context-workbench/getting-started.md` directly
even when discovery fails. Preserve the files. Never create an empty
index to hide a missing one.

- **Setup stopped before activation.** A pristine `context/README.md.new`
  with the expected home instructions in order can be an incomplete
  setup. Only the original checked setup or your confirmation of the
  exact retained files permits completion. Check each remaining write
  against [the publication order](scripts.md#home-checks). If uncertain,
  preserve the files and review them before starting over.
- **Active, verification pending.** A valid `context/README.md` activates
  home. Keep it and restart verification. Without fresh setup evidence
  for this target, complete the applicable upgrade checklist first.
  Missing `verified` alone proves nothing.
- **Damaged or ambiguous.** Stop for a missing instruction, invalid
  marker, competing indexes or lost active index, even before first
  verification. Restore from a confirmed copy with the owner. Preserve
  edits and restrictions. Recheck discovery, bounded lint, affected
  placements and client startup.
- **Retiring home.** Before reverting to older tools, review restrictions,
  preserve records privately and remove only approved setup additions
  and matching registration. Recheck children. Uninstalling the tools
  alone leaves the context root in place.

### Install messages

- **The instructions would go over the budget**
  - The installer checks the proposed rules before changing any wiring.
    Check your [size limit](scripts.md#whats-the-size-budget). For an
    upgrade ask `workbench-maintain` to [preview the refresh and check the exact plan](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade)
    at every step. Check the automatic instruction chain and the separate
    sibling totals. Review any moves needed to make room. Keep your rules and
    permissions in place.

- **A project install or check failed**
  - Read the error before continuing. Check the selected checkout and
    the project's local placement. If the managed rules differ, use
    a matching checkout or review the change with the project owner.
    Use `--update-rules` only on the intentional install step.
  - Once the problem is resolved, run `./install --project "$project"`
    and `./install --project "$project" --check` from that checkout with
    the original `--within` flags. Confirm the check exits 0 with no output.
    The home-folder commands below are for personal installs.

- **Git says the clone folder already exists**
  - From your terminal, check what is there.

    ```bash
    git -C ~/.agents/context-workbench rev-parse --show-toplevel
    git -C ~/.agents/context-workbench remote get-url origin
    git -C ~/.agents/context-workbench status --short
    ```

  - Check that the first command names the install folder itself,
    the second names the Workbench repository and the third succeeds
    without printing anything. Then continue at
    [Step 2](#step-2-install-the-rules-and-skills).
  - If the Workbench clone has local edits,
    [inspect and save them](README.md#recover-from-local-changes-in-the-installed-copy).
  - If it’s an incomplete download or a different folder, inspect
    it and move it aside before trying again. Ask whoever shared the
    Workbench with you if you’re unsure.
- **Git can't access the repository**
  - Check that the account you're using for Git has access to the Workbench repository, then retry Step 1.
- **`skipped Claude Code` or `skipped Codex`**
  - The settings folder for that tool is missing. Start the tool once and rerun install if you use it.
- **A message starting with `install:`**
  - Install stopped. Use the
    message to find the problem. Install checks for obstacles before making
    changes. If it stopped while applying changes, any changes it already
    printed took effect. Fix the named problem, rerun install, then check
    with `~/.agents/context-workbench/install --check`.
  - If neither tool's settings folder exists, start the tool you plan to
    use, then rerun install.
  - If you already have a skill with the same name as a Workbench skill,
    move or rename yours, then rerun install.
- **`nothing to do: already installed`**
  - You can rerun install as often as you like.
- **`env: invalid option -- 'S'`**
  - Some older Linux versions show this error. Run
    `python3 ~/.agents/context-workbench/install` and check with
    `python3 ~/.agents/context-workbench/install --check`. Ask your agent
    to run the Workbench's scripts with `python3` too. You can put that in
    your [personal rules](make-it-yours.md).

### Python and login shells

Run the [Python checks](#2-before-you-start) first.

- **The terminal check fails**
  - Install or select a newer Python, then check again. On a Mac,
    you can get Python from python.org or Homebrew.
- **The terminal check passes and the Codex check fails**
  - Check where your shell sets the `PATH` for the newer Python. Run `echo "$SHELL"`
    to see which shell you use. If your Python setup lives only in
    `~/.zshrc` or `~/.bashrc`, add the relevant setup to your login profile
    too. For zsh this is usually `~/.zprofile`. Bash reads the first
    available one of `~/.bash_profile`, `~/.bash_login` and `~/.profile`.
    If you use a conda initialization block for this Python, include the
    whole block from `# >>> conda initialize >>>` to
    `# <<< conda initialize <<<`.

Open a new terminal and repeat the checks. Once they pass, open a fresh
agent session. If a check still fails, ask whoever shared the Workbench
with you.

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
  - Ask the agent to
    "check this project's context files". The `workbench-check` skill reports
    broken links, stale or oversized files and install problems. Read the
    findings and ask for any repairs you want made.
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
  - A nonempty global `AGENTS.override.md`
    takes precedence over `AGENTS.md`. The install check flags that path
    even if the override is empty. See how to
    [keep your personal instructions](make-it-yours.md) if you move the
    override aside.
- **A Workbench script says `needs Python 3.9.25 or later`**
  - If you see this when your agent runs the script, compare the Python
    versions in the agent session and your terminal. Follow
    [Python and login shells](#python-and-login-shells).
- **Not sure where something belongs, or how something works?**
  - Ask the
    agent "Where should this go?" or "How does the Workbench work?" The
    `workbench-help` skill answers from the standard.
- **Still stuck?**
  - Ask whoever shared the Workbench with you. If you have access,
    you can also [open an issue](CONTRIBUTING.md).

## 7. Where to go next

- [Try the tutorial](tutorial/README.md) for a small made-up analysis
  across several sessions, then [use the same routine in your project](#4-your-first-project).
- [Pick a model and effort](models-and-efforts.md) that fits your plan.
- [Make it yours](make-it-yours.md) by adding your own rules and skills.
- [Look up a rule in the standard](standard.md). Start with *Principles*,
  *Layout* and *Headers and the index*.
- [Update the Workbench](README.md#update) when there's a new version.

## Other ways to install

### Install inside one project

Use this route when your agent can only work in one folder or you want
setup to stay there. The installer connects both tools in this project.
It adds rules to `WORKBENCH.md` and the pointer to `AGENTS.md`. The
project's `CLAUDE.md` uses `@AGENTS.md` to load those instructions.
The installer links skills in `.agents/skills/` and `.claude/skills/`.

Workbench procedures start with project skills only. If you have a
personal skill with the same name, [check which copy loaded](#session-and-project-questions).

1. **Start in the project’s own terminal.**
   - **Tutorial or new workspace context root**
     - Use a fresh plain folder on your project disk. Run
       `git rev-parse --show-toplevel`. Expect “not a git repository”.
       If you get a path, move to a fresh folder outside that checkout.
   - **Existing Git project**
     - Start at the top of the checkout. For a linked worktree, check
       which [additional Git directories](scripts.md#project-wiring)
       are needed. Repeat the approved `--within` options on the installer,
       its check and the project scripts in the steps below.
   - **Notes or instructions to keep**
     - [Agree on a migration](#migrate-an-existing-project) before
       creating files. If the project already uses the Workbench,
       keep the existing root.
   - **Remote session**
     - [Check access on that machine](#set-up-the-workbench-on-a-remote-linux-host) first.
2. **Choose which parent rules apply before you install.**
   - Use the `--standalone` example only if no enclosing workspace rules apply.
   - Otherwise make the current rules available in a permitted file
     inside the project. Replace `--standalone` with
     `--parent-rules "relative/path/to/rules.md"`. Keep private rules
     out of tracked files. If you’re unsure, check with the owner first.
3. **Get the Workbench.** Run this in the project folder. If you already
   have a checkout at this location, run just the two assignments and
   verify the checkout before continuing.

   ```bash
   project="$(pwd -P)"
   src="$project/.agents/context-workbench"
   ```

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git "$src"
   ```

   **Stop if the clone fails.** [Check the message](#install-messages)
   before running an installer from that folder.

4. **Install and check it.** Keep using the same terminal. Make the
   substitution from step 2 if you have parent rules.

   ```bash
   "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   If setup would edit tracked instructions, review the change with
   the owner. Add `--update-rules` to the install command only after
   approval. Keep `AGENTS.md` and `WORKBENCH.md` together in review.

   The installer lists the files it connected. The check should finish
   silently with exit 0. If it fails, [stop here](#install-messages).
5. **Create files only for a new root.**
   - **Already has Workbench context**
     - [Check that a new chat can find it](#check-the-saved-work).
       Skip the commands below.
   - **New root**
     - Run the following when you’re ready to create it. In a migration,
       wait for the agreed point in the plan.

   ```bash
   "$src/bin/context-init" --within "$project" "$project" &&
     "$src/bin/context-lint" --within "$project" "$project"
   ```

   Read the `to do:` lines from setup. Lint should finish silently with
   exit 0. You can still have something left to do.
   - **You see “Fresh setup”**
     - In step 6, paste the `context root:` and `to do: Fresh setup:`
       lines from this project’s successful setup into the chat.
     - Lost the output or changed the upgrade target? Ask the agent to
       check the [upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do).
       Reuse steps it can confirm you’ve completed.
   - **You see “Existing work”**
     - Even a `.venv` folder you made for this project counts as
       earlier work. Keep your Python environment. In the fresh chat
       in step 6, fill in the project details and then finish the
       [upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do)
       before recording the version.

6. **Open a fresh chat in this folder.** If you’re in the tutorial,
   [start Session 1](tutorial/README.md#session-1-set-up-the-project).
   Otherwise, tell the agent your project’s purpose, rules and what’s
   private. Ask it to fill in `AGENTS.md` and lint the saved edit.
   Review the *Workbench version* section before approving updates
   to the [version field](versioning.md#2-check-your-project). For a
   new root, ask the agent to verify the release.
   You can also check that edit yourself from the project folder in a new shell.

   ```bash
   .agents/context-workbench/bin/context-lint --within "$(pwd -P)" "$(pwd -P)/AGENTS.md"
   ```

   Expect no output and exit 0. On managed Linux, a plain folder may show
   an empty, read-only `.git`. File lint can still pass. Run the installer
   check in the terminal where you set up the project so it can verify
   Git tracking and ignores.

[Choose a private list of roots](#choose-a-private-list-of-known-roots) · [Allow your own skills](#personal-skills-in-a-project) · [Start using the project](#5-the-daily-routine)

### Set up the Workbench on a remote Linux host

The agent on a remote machine can have different access from your shell
on that same machine. Check both before choosing an installation.

#### 1. Check which machine and Python your agent uses

Open the intended project in your remote terminal. Run these commands there,
then ask the agent to run them from the session you plan to use.

```sh
hostname -s
pwd -P
command -v python3
python3 --version
```

- **Check the host and folder**

  - Look for your remote host and the physical path of the project you
    opened. The physical path can differ from the path you typed if a
    directory is a symlink.

- **Check Python in both places**

  - Workbench needs Python **3.9.25 or later** for personal and project
    installations. If the remote host starts with an older `python3`,
    choose a Python environment your site provides.
  - If your site gives you a directory containing its newer `python3`,
    put that directory first on `PATH` before starting the client from
    the remote terminal.

    ```sh
    export PATH="/path/to/your/site/python/bin:$PATH"
    python3 --version
    ```

  - Replace the example path with the one your site gives you. For a
    client opened from an editor or app, use the remote environment that
    starts that client. Open a fresh session and repeat the check there.
  - If the agent can only run programs inside the project, see
    [Prepare Python inside the project](tutorial/README.md#prepare-python-inside-the-project).

#### 2. Choose a checkout the agent can use

If you already have a Workbench checkout, give the agent its full path.
Ask it to read `skills/workbench-check/SKILL.md` in that copy and run
its `bin/context-lint --help` with the session’s usual permissions. A
help message and exit 0 tell you that the script starts with that
session’s Python.

| What the session can use | Setup |
|---|---|
| Your personal checkout and user-level skills are available across projects | Use the [personal install](#step-1-clone-the-workbench). |
| The project can use a specific checkout outside its own folder | Use [custom project setup](#custom-setup-from-your-terminal) with that checkout. If you share it across projects, repeat the access check and setup in each project. |
| The session can use software only inside the project | Use [Install inside one project](#install-inside-one-project). Set up the checkout inside that folder, then check its script from the agent session. |

A refusal stops the affected step. When choosing a new setup, use the
project-local route if that’s where you have access. Test it in a fresh
session. Getting a command to work in your terminal tells you only
what the terminal can do.

#### 3. Check the installation from a fresh session

If you’ve installed the Workbench and still need context files,
[set up your project](#set-up-a-project) before checking its root.

- **Check rules and skills**

  - Ask which Workbench rules are active and which file provides
    `workbench-check`. Look for the checkout you chose. If the skill is
    missing, check which folder the client opened and whether it can read
    the skill file from there.

- **Check the project**

  - Ask the agent to find the context root and run lint. The context root
    is the folder that holds this project's `context/README.md`. Check
    that the reported root is where you keep the project notes. Lint
    should finish silently with exit 0.

- **Check the wiring**

  - Run the installer check for your installation mode. If the agent
    reports that Git tracking and ignore checks are unavailable in a
    managed session, run the same installer check in the remote terminal
    where you set up the Workbench. Keep that result separate from the
    agent's lint result. See [Project wiring](scripts.md#project-wiring).
  - An audit without a folder also needs to verify that a saved project
    list is ignored and untracked. If the session cannot see Git metadata
    and reports the list as unavailable, name the project folder to audit
    it directly. For example, in a project installation run this from
    the project folder.

    ```bash
    ./.agents/context-workbench/bin/context-audit --within "$(pwd -P)" "$(pwd -P)"
    ```

    This skips the list lookup. If the named repository also needs Git
    to verify its placement, run the named check in the remote terminal.
    Run the command without the folder argument there to check the list.

### Custom setup from your terminal

Use the checkout you chose for the project. You can do this without a
setup conversation. The agent uses the same scripts.

1. **Confirm the project and its parent rules.** From the project folder,
   set `src` to the checkout’s absolute path. This example assumes an
   existing clone at `tools/Workbench copy`. Inside a Git project, ignore
   a custom checkout before setup, for example in a regular clone’s
   private `.git/info/exclude`.

   ```bash
   project="$(pwd -P)"
   src="$project/tools/Workbench copy"
   ```

   - Use `--standalone` below only when no enclosing workspace rules
     apply. Otherwise use `--parent-rules "relative/path/to/rules.md"`
     for a permitted copy of those rules in the project.
   - For a shared checkout, check that the agent can read and run it
     in each project. With project-only access, keep the checkout
     inside the project.
2. **Install and check.** If the project is already installed and checked,
   keep your original `project` and `src` and skip this step.

   ```bash
   "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   Expect the check to finish silently with exit 0. Stop at any error.
3. **Create the context files only if you need a new root.** If
   you already have a root, [check the saved work](#check-the-saved-work).
   For a migration, [agree on the inventory and plan first](#migrate-an-existing-project).

   ```bash
   "$src/bin/context-init" --within "$project" "$project"
   ```

   Read the printed to-do list. Fill in the purpose, rules and privacy
   limits in `AGENTS.md`. Preserve existing instructions and the
   `@AGENTS.md` line in `CLAUDE.md`. Keep the `context root:` and
   `to do: Fresh setup:` lines from this project’s successful setup.
   If you don’t have both, ask the agent to check the [upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do)
   and reuse any it can confirm.
4. **Verify the result.**

   ```bash
   "$src/install" --project "$project" --check &&
     (cd "$project" && "$src/bin/context-lint" --within "$project")
   ```

   Both checks should finish silently with exit 0. Ask a fresh chat
   which project rules it loaded and which file provides the setup skill.
   Paste the two lines if you have them. Review *Workbench version*
   with the agent and ask it to [verify the release](versioning.md#2-check-your-project).
   Expect your checkout’s `skills/workbench-setup/SKILL.md`.

#### A personal installation at another path

- **New installation**
  - Clone at your chosen location. Set `src` to its absolute path.
    Inspect `~/.agents/context-workbench` before making a link. Only
    if that name is free, run

    ```bash
    mkdir -p "$HOME/.agents" &&
      ln -s "$src" "$HOME/.agents/context-workbench"
    ```

  - Run `"$src/install"` and `"$src/install" --check`. Keep the link so
    existing header paths and the personal roots list keep working.
- **Moving an installation**
  - Verify that its Git status is clean, move the checkout yourself
    and make the link at the old path. Then rerun install and check.

#### A new clone, worktree or move

[Complete project setup](#install-inside-one-project) in each new clone
or worktree, including the choice of parent rules. Confirm that choice
again if you move the project or someone sets up an enclosing workspace
later. In a moved plain folder, correct the absolute `Context root:` path
on line one. Keep the [version field](versioning.md#2-check-your-project). Update a registered path in your
private list from a permitted session. [Update or remove project wiring](scripts.md#project-wiring)

## Optional settings

### Choose a private list of known roots

Use this if you want an audit to find several project folders from one private
list. Personal setup keeps its existing list. Project setup leaves the list off
until you choose a permitted private file. For either installation, use
a regular file outside home’s notes folder, with no other hard links.
Use the real path through real folders. A symlink anywhere along the
path prevents registration and audit, even if you skip home setup.

In the Workbench checkout, pick the command you need. For a project
installation, set `project` to the project’s absolute path and add
`--project "$project"` and any original `--within` options to each command.

- **See the current choice**
  - `./install --show-roots-file`
  - For a personal installation at a custom checkout, this also suggests
    a private file beside it.
- **Save a list path**
  - `./install --roots-file "/absolute/path/to/roots.txt"`
  - The old list stays where it is.
- **Turn the list off**
  - `./install --roots-file none`
- **Restore the default**
  - `./install --reset-roots-file`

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
  - An empty list (`[]`) means project skills only.
- **Replace your list with one directory**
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

Use the agent's own settings to load the Workbench rules and skills. The
installer configures Codex and Claude Code. In a Kilo CLI trial the rules
and skills loaded, and the saved files passed the tutorial checks for
Sessions 1 and 2. Sessions 3–5 are unverified.

1. **Find where the agent loads rules and skills.** Look in its setup guide,
   or ask the agent which startup instruction file and skill directories it
   uses for this account and project.
2. **Choose an accessible location.** Put the Workbench checkout where the
   session can read its files and run its scripts. Point the agent's startup
   instructions at the checkout's `templates/WORKBENCH.md`. Use the agent's supported
   method to make the checkout's `skills/` directory available at user
   scope. Follow its documented method for linking or registering skills.
3. **Check from a fresh session.** Open it in the project you want to work
   on. Ask it to use `workbench-help`, show which skill file it read and
   find the project’s context root. If you normally start in a child folder,
   open the check there. Compare the reported paths with the checkout and the
   folder that holds your project’s `context/README.md`.
