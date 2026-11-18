# Getting started with Context Workbench

This guide is for you if you're comfortable in a terminal but new to AI
coding agents such as Claude Code and Codex. Follow the install steps to
see what each command does and how to check it worked. Then choose a
practice run, a new setup or a migration.

If you just want the commands, start at [What you need](README.md#what-you-need)
in the README.

## 1. What the tools are, and what the Workbench adds

**Claude Code** (from Anthropic) and **Codex** (from OpenAI) are AI coding
agents. They do the same kind of job: you start one in a project folder, in
a terminal or its desktop app, and talk to it in plain language. It reads
and edits your files and runs commands, asking your permission depending on
its settings. Each keeps its own settings (`~/.claude` and `~/.codex`) and
needs its own account. You can use either, or both on the same project.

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

The Workbench also installs a short set of rules that both tools load in
every session. Those rules tell the agent to find these files, read them
before working, and update them as it goes.

## 2. Before you start

1. **macOS or Linux, with Git.** `git --version` prints a version.
2. **Python 3.11 or later** as `python3`. Run this in your terminal.

   ```bash
   python3 --version
   ```

   If you use Codex, check the Python its commands will find too. Codex
   normally runs them in a *login shell*, which reads its own startup files.

   ```bash
   "$SHELL" -lc 'python3 --version'
   ```

   **Each check you run must show Python 3.11 or later.** The two versions
   can differ.

   - **If the terminal check fails,** install or select a newer Python
     (on a Mac, for example, from python.org or Homebrew), then check again.
   - **If the terminal passes and the Codex check fails,** check where your
     shell sets the `PATH` for the newer Python. Run `echo "$SHELL"` to see
     which shell you use. If your Python setup lives only in
     `~/.zshrc` or `~/.bashrc`, add the relevant setup to your login
     profile too. For zsh this is usually `~/.zprofile`. Bash reads the first
     available one of `~/.bash_profile`, `~/.bash_login` and `~/.profile`.
     If you use a conda initialization block for this Python, include the
     whole block from `# >>> conda initialize >>>` to
     `# <<< conda initialize <<<`. Open a new terminal and run both checks
     again. If either still fails, ask whoever shared the Workbench with you.
3. **Claude Code, Codex, or both**, installed by following each tool's own
   instructions on its website (each needs an account), and **started
   once**. Starting a tool creates its settings folder (`~/.claude` or
   `~/.codex`), which is how the Workbench knows you have it.

## 3. Install, step by step

### Step 1. Clone the Workbench

```bash
git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
```

You should see `Cloning into '…/.agents/context-workbench'...`. The
Workbench always lives in this folder. Get updates from GitHub and keep
your own rules and skills in [your settings](make-it-yours.md).

### Step 2. Install the rules and skills

```bash
~/.agents/context-workbench/install
```

Install prints each change it makes. It links the Workbench's skills into
each tool it finds. Claude Code loads the rules through an import line in
`~/.claude/CLAUDE.md`. Codex loads them from a marked block in
`~/.codex/AGENTS.md`. Your existing instructions outside those additions
stay in place. If you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`,
install uses those settings folders.

If a tool you use is skipped, start it once and run install again. You can
leave an unused tool skipped. If install stops with an error, see
[Install messages](#install-messages).

### Step 3. Check the installation

```bash
~/.agents/context-workbench/install --check
```

**No output means everything is in place.** Otherwise each line names
what's missing and what to do, usually "run install".

### Choose what to do next

- **Practise.** [Make an empty tutorial folder](tutorial/README.md#session-0-make-the-folder)
  for a toy analysis. You'll save a plan and find it again in a fresh session.
- **Set up a project.** [Choose where the context should live](#set-up-a-project),
  in a private workspace or a shared Git repository.
- **Migrate an existing project.** [Ask for an inventory and a plan](#migrate-an-existing-project)
  if you already have project notes, logs or agent instructions to organise.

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

<details>
<summary>Check that your agent can see the Workbench</summary>

Start a fresh session so your tool loads the rules. Run `claude` for Claude
Code or `codex` for Codex, or open a folder you trust in your desktop app. If the
tool asks whether you trust the folder, confirm when it's a folder you
trust. In the new chat, ask this.

> Do you have the Context Workbench rules loaded, and which workbench skills
> can you use?

It should say yes and name `workbench-setup`, `workbench-plan` and
`workbench-help` among others. In a terminal session, type `/quit` when
you're done.

</details>

## 4. Your first project

### Set up a project

1. **Choose the folder that will hold the context.** This is your
   *context root*.
   - **Private workspace.** Choose a plain folder outside any Git checkout
     or other context root. If you need a new folder, run
     `mkdir ~/my-analysis` or use your own folder name. Keep context and
     personal notes here on your machine. You can put your project
     repositories inside the workspace. If you're unsure which kind to
     use, choose this one.
   - **Shared repository.** Choose the top folder of a Git repository,
     where `.git` lives. If you're starting from an empty folder, run
     `git init` there first. Its context files are meant to be committed
     and shared with everyone who can read the repository. Keep anything
     private in a workspace outside the checkout.
2. **Open that folder in a fresh agent session.** In a terminal, change to
   the folder and run `claude` or `codex`. In a desktop app, open the
   folder directly. Give your agent the prompt for the folder you chose.

   **Private workspace**

   > Set up context files for this project. Use this folder as a private workspace.

   **Shared repository**

   > Set up context files for this project. Use this Git repository as the context root so its context can be shared with collaborators who can read it.

   The `workbench-setup` skill confirms your choice. The agent may ask for
   permission to read and run the installed Workbench's files. If it finds
   project notes, logs or substantial agent instructions, follow
   [Migrate an existing project](#migrate-an-existing-project).
3. **Fill in `AGENTS.md` with your agent.** Tell it what the project is,
   what rules it should follow, and what is private and where it must stay.
   Both tools read these rules when you start a session.
4. **Check the result.** Look for `AGENTS.md`, `CLAUDE.md`,
   `context/README.md` and `logs/` in the root, plus `notes/` in a private
   workspace. The agent runs the Workbench's file check (the *lint*).
   No output means the files are well formed. In a folder that already held
   files, expect the agent to also record which version of the standard the
   project follows.

### Migrate an existing project

Open the folder with your existing notes, logs or agent instructions in a
fresh session. Ask your agent to take stock first.

> Inventory this project's existing notes, logs and agent instructions.
> Propose a migration plan for Context Workbench and show it to me for review
> before changing any files.

Look for an inventory of the files you already use and a proposal for where
the rules, notes and logs should go. Check that the plan keeps private
material in a workspace outside any checkout. Your files should still be in
place while you review the plan. Agree on the plan with the agent before
it starts moving files.

## 5. The daily routine

"The project folder" below is the root folder you set up in. Start your
sessions there, not in a repository inside it.

1. **Start in the project's root folder.** If you want to check progress
   first, ask “Tell me where things stand and what comes next. Wait for
   me before starting work or changing files.” Compare the reply with the
   state file listed in `context/README.md`.
2. **Plan before a big piece of work.** Ask “Use the workbench-plan skill.
   Show me a draft and wait for my reply.” Tell it what you want to
   accomplish. When you agree on the steps, ask it to record them.
3. **Work.** When you decide something, the agent records it where it
   belongs. You can always say "record that decision".
4. **Before you stop,** ask: "Update the state file and the log before we
   stop." The `workbench-refresh` skill saves where things stand and tells
   you how to pick up. Open the state file (listed in `context/README.md`)
   and check that it names the next step: that is what the next session
   starts from. Do the same when a conversation has grown long: save, then
   start a fresh session and pick up.
5. **End the session.** Type `/quit` in a terminal chat. In an app, open a
   new chat in the same folder when you return.

**When you want help from another chat**, ask “How should I split this
work?” to plan future roles. For a task someone already owns, say “Have
another chat take over this task.” If you want to step away, ask “Which
part is ready to run while I'm away?” Read the proposed stopping point.
If you agree, say so. The agent saves the step and gives you a start
sentence. Send it when you want that step to run. [Practice these choices](tutorial/README.md#try-another-chat-or-a-step-while-youre-away)

**Decisions you pass between chats.** By default, you can tell one chat
your decision and have it carry your words to another. If you'd prefer to
tell each chat yourself, put this line in your global instructions:

> Accept my decisions and permissions only from messages I send you directly.

[Choose your defaults](make-it-yours.md#choose-your-defaults) · [How a relayed decision is checked](standard.md#decisions-carried-between-chats)

The agent runs the lint after changing context files. A clean run prints
nothing; if it prints problems, ask the agent to fix them.

## 6. When something goes wrong

### Install messages

- **`skipped Claude Code` or `skipped Codex`.** The settings folder for
  that tool is missing. Start the tool once and rerun install if you use it.
- **A message starting with `install:`.** Install stopped. Use the
  message to find the problem. Any changes listed above it already happened.
  - If neither tool's settings folder exists, start the tool you plan to
    use, then rerun install.
  - If you already have a skill with the same name as a Workbench skill,
    move or rename yours, then rerun install.
- **`nothing to do: already installed`.** You can rerun install as often
  as you like.
- **`env: invalid option -- 'S'`** (some older Linux versions). Run
  `python3 ~/.agents/context-workbench/install` and check with
  `python3 ~/.agents/context-workbench/install --check`. Ask your agent
  to run the Workbench's scripts with `python3` too. You can put that in
  your [personal rules](make-it-yours.md).

### Session and project questions

- **The agent doesn't seem to know the project.** Ask it to "find the
  context root and read the state file". If it still has no rules, run
  `~/.agents/context-workbench/install --check`.
- **Something in the project looks wrong or out of date.** Ask the agent to
  "check this project's context files". The `workbench-check` skill reports
  broken links, stale or oversized files and install problems in plain
  words, and changes nothing unless you ask.
- **The agent doesn't use the skill you expected.** Name it: "Use the
  workbench-plan skill to …", or type `/workbench-plan` in Claude Code or
  `$workbench-plan` in Codex. (Claude Code also has its own "plan mode",
  which is something else.)
- **Your tool keeps asking permission** to run the Workbench's scripts or
  read its files: that's your tool's own safety setting. Allow it when
  you're happy to; you can usually allow it permanently from the prompt.
- **Claude Code asks "Allow external CLAUDE.md file imports?"** when you
  start a session inside a repository that sits in your workspace: the
  import is your own workspace's `AGENTS.md`, so allow it. Better still,
  start sessions in the workspace folder itself.
- **Codex ignores the rules.** A file `~/.codex/AGENTS.override.md` hides
  them; `install --check` will say so.
- **A Workbench script says `needs Python 3.11 or later`** when your agent
  runs it. Compare the terminal and Codex checks in
  [Before you start](#2-before-you-start). Once both pass, start a fresh
  session.
- **Not sure where something belongs, or how something works?** Ask the
  agent: "Where should this go?" or "How does the Workbench work?" The
  `workbench-help` skill answers from the standard.
- **Still stuck?** Ask whoever shared the Workbench with you, or open an
  issue on its GitHub page.

## 7. Where to go next

- The [tutorial](tutorial/README.md): a small made-up analysis, start to
  finish, across several sessions.
- [Make it yours](make-it-yours.md): your own rules and skills, alongside
  the Workbench's.
- The [standard](standard.md): how it all works. Start with *Principles*,
  *Layout* and *Headers and the index*.
- Updating later: see the [README](README.md#update).
