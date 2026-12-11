# Getting started with Context Workbench

This guide is for you if you're comfortable in a terminal but new to AI
coding agents such as Claude Code and Codex.

- **Just looking?**
  - Read [what the Workbench adds](#1-what-the-tools-are-and-what-the-workbench-adds)
    or follow the [tutorial](tutorial/README.md) on the page. You can read
    along without an agent account or an installation.
- **Ready to try it?**
  - Check [what you need](#2-before-you-start) and
    [install it step by step](#3-install-step-by-step). If you just want the
    commands, use the [README](README.md#what-you-need).
- **Already installed?**
  - [Set up a project](#set-up-a-project), or
    [plan a migration](#migrate-an-existing-project) if the project already
    has notes, logs or substantial agent instructions.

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

**The Workbench keeps that record in your project.**

- `AGENTS.md`: your rules for agents working in the project (what they may
  and may not do, what is private). Both tools read it.
- `context/`: where things stand, what was decided and why. A file called
  `context/README.md` lists them all; where things stand now is in a state
  file such as `context/analysis/state.md`.
- `logs/`: what each session did, newest at the end.

The Workbench also installs rules that tell the agent to find these
files, read them before working, and update them as it goes. Your agent
can miss a step. Look for the expected result before moving on.

## 2. Before you start

1. **Use macOS or Linux, with Git.** Run `git --version` and check that
   it prints a version. Make sure you can access the Workbench repository
   on GitHub with your own authorized account if access is restricted.
2. **Check for Python 3.11 or later** as `python3`. Run this in your terminal.

   ```bash
   python3 --version
   ```

   If you use Codex, check the Python its commands will find too. Codex
   normally runs them in a *login shell*, which reads its own startup files.

   ```bash
   "$SHELL" -lc 'python3 --version'
   ```

   **Each check you run must show Python 3.11 or later.** The versions
   can differ. See [Python and login shells](#python-and-login-shells)
   if a check fails.
   Once you have the agent open in your project, ask it to run
   `python3 --version` too. Check for 3.11 or later in that session.
3. **Install Claude Code, Codex, or both** using each tool's own
   instructions. Sign in and **start each tool once**. That creates its
   settings folder (`~/.claude` or `~/.codex` by default). The personal
   installer uses those folders to detect the tools you use. The project
   installer wires both tools inside the project folder.

## 3. Install, step by step

**Where can your agent work?** If it can read your home installation, follow the personal setup below. If it can only work inside this project, start with [Install inside one project](#install-inside-one-project). On another machine, [check the remote environment](#set-up-the-workbench-on-a-remote-linux-host). For a nondefault location or setup without a chat, see [Custom setup from your terminal](#custom-setup-from-your-terminal).

### Step 1. Clone the Workbench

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

```bash
~/.agents/context-workbench/install
```

- Install prints each change it makes.
- It links the Workbench's skills into each tool it finds. *Skills* are
  instructions your agent loads when a request matches.
- Claude Code loads the rules through an import line in
  `~/.claude/CLAUDE.md`.
- Codex loads them from a marked block in `~/.codex/AGENTS.md`.
- Your existing instructions outside those additions stay in place.
- If you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, install uses those
  settings folders.

If a tool you use is skipped, start it once and run install again. You can
leave an unused tool skipped. If install stops with an error, see
[Install messages](#install-messages).

<details>
<summary>See example install output for both tools</summary>

```
linked ~/.claude/skills/workbench-check
linked ~/.claude/skills/workbench-handoff
linked ~/.claude/skills/workbench-help
linked ~/.claude/skills/workbench-maintain
linked ~/.claude/skills/workbench-plan
linked ~/.claude/skills/workbench-refresh
linked ~/.claude/skills/workbench-setup
linked ~/.agents/skills/workbench-check
linked ~/.agents/skills/workbench-handoff
linked ~/.agents/skills/workbench-help
linked ~/.agents/skills/workbench-maintain
linked ~/.agents/skills/workbench-plan
linked ~/.agents/skills/workbench-refresh
linked ~/.agents/skills/workbench-setup
added the import line to ~/.claude/CLAUDE.md
added the rules block in ~/.codex/AGENTS.md
```

With one tool, you see that tool's lines plus a `skipped …` line for the
other.

</details>

### Step 3. Check the installation

```bash
~/.agents/context-workbench/install --check
```

**No output means the wiring check passed for the tools install found.**
If a tool you use was skipped, go back to Step 2. If you see a message,
follow its hint or check [Install messages](#install-messages).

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

### Set up the Workbench on a remote Linux host

Use this section to choose where to put the Workbench when your agent runs
on another machine. A *checkout* is the copy of the Workbench that provides
its scripts and skills. Your remote terminal and your agent can have
different access to that copy, even on the same machine.

These checks describe what to look for in your own session. Access depends
on how you open the project and which permissions the client has there.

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

  - Workbench needs Python **3.11 or later** for personal and project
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

Say you have one project on the remote host and an existing Workbench
checkout. Ask the agent to read the checkout's
`skills/workbench-check/SKILL.md` and run its `bin/context-lint --help`
using the full path to that checkout and the session’s usual permissions. A help message and exit 0 confirm the script starts with that
session's Python.

| What the session can use | Setup |
|---|---|
| Your personal checkout and user-level skills are available across projects | Use the [personal install](#step-1-clone-the-workbench). |
| The project can use a specific checkout outside its own folder | Use [custom project setup](#custom-setup-from-your-terminal) with that checkout. If you share it across projects, repeat the access check and setup in each project. |
| The session can use software only inside the project | Use [Install inside one project](#install-inside-one-project). Set up the checkout inside that folder, then check its script from the agent session. |

If access to an outside checkout is denied, use the project-local route
where your permissions allow it. Check again in a fresh session. A
successful run in your terminal alone can't establish that the client can
use the checkout.

#### 3. Check the installation from a fresh session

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
    it directly. For example, from that project run
    `./.agents/context-workbench/bin/context-audit "$(pwd -P)"`. This skips
    the list lookup. If the named repository also needs Git to verify
    its placement, run the named check in the remote terminal. Run the
    command without the folder there to check the saved list.

### Install inside one project

Start in a terminal in the folder where you want the Workbench to live. For the tutorial, use a fresh folder on your project disk. Run `git rev-parse --show-toplevel` there. Expect “not a git repository”. If it prints a path, choose a fresh folder outside that checkout.

For an existing Git project, start at the top of its checkout. For an existing Workbench root, keep the tracked files and skip the block that creates a root. For a project new to Workbench that already has notes or agent instructions, [agree on a migration first](#migrate-an-existing-project). Run the clone and installer commands below when ready to wire the project. Run `context-init` when the migration calls for creating context files.

On another machine, [check the remote environment](#set-up-the-workbench-on-a-remote-linux-host) before installing.

1. **Choose which parent rules apply.** The example below is for a standalone project. If an enclosing workspace has rules that apply, make the current rules available in a permitted file inside the project. Replace `--standalone` in the command below with `--parent-rules "relative/path/to/rules.md"`. Keep private rules out of tracked files. If you cannot establish which rules apply, finish that with the workspace owner first.
2. **Install and check the project.** Run this block in the project's normal terminal. If the clone already exists, verify it is the intended checkout and start at the installer line with `project` and `src` set as shown.

   ```bash
   project="$(pwd -P)"
   src="$project/.agents/context-workbench"
   git clone https://github.com/sathabbott/context-workbench.git "$src" &&
     "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   After a successful check, **only if you're creating a root**, run

   ```bash
   "$src/bin/context-init" --within "$project" "$project" &&
     "$src/bin/context-lint" --within "$project" "$project"
   ```

   The installer lists the files it wired into this folder. `context-init` prints the files it created and any remaining to-dos. In a fresh practice folder lint finishes silently with exit 0. If you prepared Python inside the folder first, lint also passes and init asks you to [complete the upgrade steps and record the adopted version](skills/workbench-maintain/SKILL.md#upgrade-a-project).
3. **Open a fresh chat in the same folder.** For an existing root, ask
   where things stand and check that it finds your saved work. For a new
   root, tell the agent the project's purpose and privacy rules so it can fill in the placeholders in `AGENTS.md`. Ask it to lint the saved edit. The command below works in a new shell from the project root:

   ```bash
   .agents/context-workbench/bin/context-lint --within "$(pwd -P)" "$(pwd -P)/AGENTS.md"
   ```

   A clean edit finishes silently with exit 0. If a managed Linux session shows an empty, read-only `.git` in a confirmed plain folder, file lint still works. Run the installation check in the normal terminal where setup ran. It needs to see whether Git tracks or ignores the installation files.

**Your own skills.** You don't need to do anything. By default, a project
installation uses only the project's skills and the selected checkout. The
Workbench makes no request to read your personal skills, and setup needs
no agent or personal path. If you want the Workbench to use some of yours,
see [Personal skills in a project](#personal-skills-in-a-project).

### Custom setup from your terminal

If you already know your project rules, doing setup yourself can save agent tokens by skipping the setup conversation. The skill and the terminal use the same installer, scaffold and lint.

1. **Wire your chosen checkout to the project.** Start in the target
   project folder. This example uses an existing clone at
   `tools/Workbench copy` inside it. Change `src` to your checkout's
   actual path. If the clone will be inside a Git project, ignore that
   location before setup. A regular checkout can use its private
   `.git/info/exclude`.

   ```bash
   project="$(pwd -P)"
   src="$project/tools/Workbench copy"
   "$src/install" --project "$project" --standalone
   ```

   Use `--standalone` only when no enclosing workspace rules apply.
   Otherwise use `--parent-rules "relative/path/to/rules.md"` for a
   permitted copy of those rules in the project. A checkout shared by
   several projects needs read and execute access at its actual location.
   With project-only access, keep the checkout inside the project.
   If you already installed it in the previous section, keep your
   original `src` and go straight to step 2.
2. **Create the context files.**

   ```bash
   "$src/bin/context-init" --within "$project" "$project"
   ```

   Read the printed to-do list. Fill in your project's purpose, rules, and privacy in `AGENTS.md`. Preserve existing instructions and the `@AGENTS.md` line in `CLAUDE.md`. For a migration, inventory existing notes, agree where they belong, and [complete the applicable upgrade steps](skills/workbench-maintain/SKILL.md#upgrade-a-project) before recording the adopted version.
3. **Verify the result.**

   ```bash
   "$src/install" --project "$project" --check
   (cd "$project" && "$src/bin/context-lint" --within "$project")
   ```

   Both should finish silently with exit status zero. Open a fresh chat in the project and ask which project rules it loaded and which file it used for the setup skill. Expect the selected checkout’s `skills/workbench-setup/SKILL.md`.

**A personal installation at another path.** Choose this when you want personal wiring across projects. Clone at your chosen location. With `src` set to its absolute path, make `~/.agents/context-workbench` a link to it, then run `"$src/install"` and `"$src/install" --check`. For a free destination, use `mkdir -p "$HOME/.agents"` and `ln -s "$src" "$HOME/.agents/context-workbench"`. Inspect an occupied destination before making the link. To relocate an existing installation, check that its Git status is clean, move it yourself, then create the compatibility link at its old location. Existing context headers and the personal list of roots keep working.

**A new clone, worktree or move.** Complete project setup in each copy and reconfirm its parent rules. Repeat that confirmation if someone sets up an enclosing workspace later. A moved plain folder also needs its absolute `Context root:` path corrected on line one. Keep its adopted version. Update a registered path in your private list from a permitted session. See [project wiring](scripts.md#project-wiring) for updates and uninstall.

### Choose a private list of known roots

Use this if you want an audit to find several project folders from one private
list. Personal setup keeps its existing list. Project setup leaves the list off
until you choose a permitted private file.

| To | Run in your chosen Workbench checkout |
|---|---|
| See the current choice | `./install --show-roots-file` |
| Save a list path | `./install --roots-file "/absolute/path/to/roots.txt"` |
| Turn the list off | `./install --roots-file none` |
| Restore the default | `./install --reset-roots-file` |

Add `--project "$project"` for project wiring. For a personal installation
at a custom checkout, the show command suggests a private file beside it.
Selecting a new path keeps the old list where it is. [List of known roots](scripts.md#the-list-of-known-roots)

### Personal skills in a project

Skip this if you want project skills only. After wiring the project, you can ask
`workbench-setup` to show, replace or clear your list, or run the same installer yourself.
In your terminal, use the `src` and `project` from the setup above. Choose
the command for what you want to do.

| To | Run |
|---|---|
| View your directories | `"$src/install" --project "$project" --show-personal-skills` |
| Allow a directory | `"$src/install" --project "$project" --personal-skill-dir "/absolute/path/to/my-skills"` |
| Switch back to project skills only | `"$src/install" --project "$project" --no-personal-skills` |

The first command prints a list. An empty list (`[]`) means project skills
only. To select several directories, repeat `--personal-skill-dir` in one
command. It replaces the previous list and saves the paths without opening
them. The choice belongs to your account in this project.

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
   instructions at the checkout's `rules.md`. Use the agent's supported
   method to make the checkout's `skills/` directory available at user
   scope. Follow its documented method for linking or registering skills.
3. **Check from a fresh session.** Open it in the project you want to work
   on. Ask it to use `workbench-help`, show which skill file it read and
   find the project’s context root. If you normally start in a child folder,
   open the check there. Compare the reported paths with the checkout and the
   folder that holds your project’s `context/README.md`.

### Choose what to do next

- **Practise first**
  - [Try the peak-fit tutorial](tutorial/README.md), a
    toy analysis. Run it yourself from Session 0, or read along on the page.
    You'll save a plan and check that a fresh chat can find the decision you
    left open.
- **Set up a project**
  - [Choose where the context should live](#set-up-a-project),
    in a private workspace or a shared Git repository.
- **Migrate an existing project**
  - [Ask for an inventory and a plan](#migrate-an-existing-project)
    if you already have project notes, logs or agent instructions to organise.

## 4. Your first project

### Set up a project

**Joining a shared repository that already has `context/README.md`?**
Clone it and read `AGENTS.md` at the top.

- **It says “Workbench installed in this project”**
  - [Confirm local placement and run the project install and check](#install-inside-one-project)
    in this clone, even if you have a personal install. Keep the tracked
    files. Skip `context-init` because the root already exists.
- **It uses personal wiring**
  - Check that your personal install is up to date.

Open a fresh session at the top and ask what's finished, what's next and
where decisions live. Only tracked files came with the clone. Skip the
new-root instructions below.

1. **Choose the folder that will hold the context.** This is your
   *context root*.
   - **Private workspace**
     - Choose a plain folder. It can be inside another private workspace. Stay
       outside Git checkouts and the workspace's `context/`, `logs/` and
       `notes/`. The enclosing workspace's rules, prohibitions and privacy
       still apply. If you need a new folder, run
       `mkdir ~/my-analysis` or use your own folder name. Keep context and
       personal notes here on your machine. You can put your project
       repositories inside the workspace. If you're unsure which kind to
       use, choose this one.
   - **Shared repository**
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

   **Private workspace**

   > Set up context files for this project. Use this folder as a private workspace.

   **Shared repository**

   > Set up context files for this project. Use this Git repository as the context root so its context can be shared with collaborators who can read it.

   - Look for confirmation of the folder and the kind of root you chose.
   - If the agent asks to read or run an installed file, check the
     [path or command before approving](#session-and-project-questions).
   - If it finds project notes, logs or substantial agent instructions,
     follow [Migrate an existing project](#migrate-an-existing-project).
3. **Fill in `AGENTS.md` with your agent.** Tell it what the project is,
   what rules it should follow, and what is private and where it must stay.
   Both tools read these rules when you start a session.
4. **Check the result.**
   - Look for `AGENTS.md`, `CLAUDE.md`, `context/README.md` and `logs/` in
     the root, plus `notes/` in a private workspace.
   - Ask the agent to confirm that the Workbench's file check (the *lint*)
     found no problems.
   - Look for ` · version vMAJOR.MINOR.PATCH` at the end of the first line of
     `AGENTS.md`. It records the [version the project adopted](versioning.md).
   - The project uses your current Workbench install.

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
- When the migration is complete, check that the agent recorded it in the
  session log and recorded the adopted version (` · version vMAJOR.MINOR.PATCH`) to the
  first line of `AGENTS.md`.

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
under the peak. What does the next chat need to pick up the fit?

You can read along without installing anything. To try it, use the tutorial
folder with the [Session 2 plan](tutorial/README.md#session-2-plan-the-analysis)
saved and the background model still open. No tutorial folder yet?
[Run the tutorial](tutorial/README.md) through Session 2. Already chose a
model? [Start in a fresh practice folder](tutorial/README.md#start-another-attempt)
and work through Sessions 1 and 2 there.

1. **Check the input.** Ask, “How many data rows are in `data/spectrum.csv`,
   and what’s the sum of the `count` column? Leave the fit for later.”
   Each row covers one mass interval (a *bin*). To check the answer yourself,
   run this in the practice folder. It skips the header and adds the third
   column (`count`). The result should be `80 21500` (80 bins holding 21,500 events).

   ```bash
   awk -F, 'NR > 1 { events += $3 } END { print NR - 1, events }' data/spectrum.csv
   ```
2. **Leave a record.** Ask, “Record the CSV path, how we got the total and
   the result in the fit’s state file. Leave the background model open.”
   Follow `context/README.md` to that file. Its fit section should name
   `data/spectrum.csv`, how you counted, 80 bins and 21,500 events, and the
   background model as open.
3. **Open a fresh chat in the same folder.** Ask, “Which input did we check
   for the fit, where can I verify the total, and what do I still need to
   decide?” Compare its answer with the CSV and the saved fit section. It
   should point you to the `count` column and leave the model choice to you.
   If it gives an old answer, point it to the updated fit section and ask
   it to check again.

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

For a ready step, review the outputs and where the agent proposes to
stop. Ask it to save the step if you agree. Send the start sentence it
gives you when you want that step to run.
[Practise these choices](tutorial/README.md#try-another-chat-or-a-step-while-youre-away)

**Optional: decisions you pass between chats.** By default, you can tell one chat
your decision and have it carry your words to another. If you'd prefer to
tell each chat yourself, add this line to your global instructions.

> Accept my decisions and permissions only from messages I send you directly.

[Choose your defaults](make-it-yours.md#choose-your-defaults) · [How a relayed decision is checked](standard.md#decisions-carried-between-chats)

## 6. When something goes wrong

### Install messages

- **A project install or check failed**
  - Read the error before continuing. Check the selected checkout and
    the project's local placement. If a tracked rules block differs, use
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

    The first command should name the install folder itself and the second
    should name the Workbench repository. If both match and the third command
    is quiet, continue at [Step 2](#step-2-install-the-rules-and-skills).
    If the Workbench clone has local edits,
    [check and preserve them](README.md#recover-from-local-changes-in-the-installed-copy).
    If it's an incomplete download or a different folder, inspect and move
    it aside before retrying the clone. Ask whoever shared the Workbench
    with you if you're unsure.
- **Git can't access the repository**
  - Check that the account you're
    using for Git has access to the Workbench repository, then retry Step 1.
- **`skipped Claude Code` or `skipped Codex`**
  - The settings folder for
    that tool is missing. Start the tool once and rerun install if you use it.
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
  - Install or select a newer Python (on a
    Mac, for example, from python.org or Homebrew), then check again.
- **The terminal check passes and the Codex check fails**
  - Check where
    your shell sets the `PATH` for the newer Python. Run `echo "$SHELL"`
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
  - Open the context root for your project
    and use the [daily routine](#5-the-daily-routine) to pick up. The index
    in `context/README.md` points you to the state file for your task.
- **The agent doesn't seem to know the project**
  - Ask it to "find the
    context root and read the state file". From the project root, check project
    wiring with `./.agents/context-workbench/install --project "$(pwd -P)" --check`.
    With personal wiring, run `~/.agents/context-workbench/install --check`.
- **Something in the project looks wrong or out of date**
  - Ask the agent to
    "check this project's context files". The `workbench-check` skill reports
    broken links, stale or oversized files and install problems. Read the
    findings and ask for any repairs you want made.
- **The agent doesn't use the skill you expected**
  - Name the skill in
    chat, or invoke it with your request. For example, use
    `/workbench-plan Draft a plan to check the fit. Show me the draft and wait.`
    in Claude Code or
    `$workbench-plan Draft a plan to check the fit. Show me the draft and wait.`
    in Codex.
- **Your tool asks permission to run a script or read a file**
  - Check the
    exact command or path and what it will do. For example, a setup command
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
- **A Workbench script says `needs Python 3.11 or later`**
  - If you see this when your agent runs the script, compare the terminal and Codex checks and follow
    [Python and login shells](#python-and-login-shells).
- **Not sure where something belongs, or how something works?**
  - Ask the
    agent "Where should this go?" or "How does the Workbench work?" The
    `workbench-help` skill answers from the standard.
- **Still stuck?**
  - Ask whoever shared the Workbench with you, or open an issue on its GitHub page.

## 7. Where to go next

- [Try the tutorial](tutorial/README.md) for a small made-up analysis
  across several sessions, then [use the same routine in your project](#4-your-first-project).
- [Pick a model and effort](models-and-efforts.md) that fits your plan.
- [Make it yours](make-it-yours.md) by adding your own rules and skills.
- [Look up a rule in the standard](standard.md). Start with *Principles*,
  *Layout* and *Headers and the index*.
- [Update the Workbench](README.md#update) when there's a new version.
