# Getting started with Context Workbench

This guide is for you if you're comfortable in a terminal but new to AI
coding agents such as Claude Code and Codex. By the end, the Workbench is
installed, one of your projects has context files, and you know the daily
routine that lets each new session pick up where the last one stopped.

**Two ways in.** If you only want the install commands, the
[README](README.md#install) has them. This guide walks through the same
steps with what you should see at each one, then sets up your first project.
For a hands-on run on a small made-up analysis, do the
[tutorial](tutorial/README.md) afterwards.

## 1. What the tools are, and what the Workbench adds

**Claude Code** (from Anthropic) and **Codex** (from OpenAI) are AI coding
agents. They do the same kind of job: you start one in a project folder, in
a terminal or its desktop app, and talk to it in plain language. It reads
and edits your files and runs commands, asking your permission depending on
its settings. Each keeps its own settings (`~/.claude` and `~/.codex`) and
needs its own account. You can use either, or both on the same project.

**They forget.** Every session starts without yesterday's conversation, and
a long session gets *compacted*: the tool shortens the conversation to make
room, and details get lost. Whatever you explained yesterday is gone today
unless it was written down.

**The Workbench writes it down, in a fixed place.** Each project gets:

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

Check each of these first; the install relies on them.

1. **macOS or Linux, with Git.** `git --version` prints a version.
2. **Python 3.11 or later** as `python3`:

   ```bash
   python3 --version
   ```

   You should see `Python 3.11` or a later number. If it's older, install a
   newer Python (on a Mac, from python.org or Homebrew) before going on.

   If you use Codex, check the Python its commands will find too. Codex
   runs them in a *login shell*, which reads `~/.zprofile` but not
   `~/.zshrc` (with bash: `~/.bash_profile`, or `~/.profile` if you have
   no `~/.bash_profile`; not `~/.bashrc`). `echo $SHELL` shows which shell
   you use.

   ```bash
   $SHELL -lc 'python3 --version'
   ```

   If this shows an older version than the first check, the setup that
   puts your newer Python first on your `PATH` is only in `~/.zshrc` (or
   `~/.bashrc`). Copy it to the end of `~/.zprofile` (with bash, the
   profile file named above). That's usually one line; for conda, copy the
   whole block from `# >>> conda initialize >>>` to
   `# <<< conda initialize <<<`. Open a new terminal and check again. If
   it still shows the old version, ask whoever shared the Workbench with
   you.
3. **Claude Code, Codex, or both**, installed by following each tool's own
   instructions on its website (each needs an account), and **started
   once**. Starting a tool creates its settings folder (`~/.claude` or
   `~/.codex`), which is how the Workbench knows you have it.

## 3. Install, step by step

### Step 1: get the Workbench

```bash
git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
```

You should see `Cloning into '…/.agents/context-workbench'...`. The
Workbench always lives in this folder. You never edit files there; updates
come from GitHub.

### Step 2: wire it into your tools

```bash
~/.agents/context-workbench/install
```

It prints one line for each change it makes. With both tools, that is:

```
linked ~/.claude/skills/workbench-check
linked ~/.claude/skills/workbench-help
linked ~/.claude/skills/workbench-maintain
linked ~/.claude/skills/workbench-plan
linked ~/.claude/skills/workbench-refresh
linked ~/.claude/skills/workbench-setup
linked ~/.agents/skills/workbench-check
linked ~/.agents/skills/workbench-help
linked ~/.agents/skills/workbench-maintain
linked ~/.agents/skills/workbench-plan
linked ~/.agents/skills/workbench-refresh
linked ~/.agents/skills/workbench-setup
added the import line to ~/.claude/CLAUDE.md
added the rules block in ~/.codex/AGENTS.md
```

With one tool, you see only that tool's lines, plus a `skipped …` line for
the other.

What happened: the Workbench's *skills* (instructions an agent loads when
your request matches one, such as "set up context files") are now linked
into both tools' skill folders. Claude Code now loads the rules through one
added line in `~/.claude/CLAUDE.md`. Codex gets a copy of them in a marked
block in `~/.codex/AGENTS.md`. Everything else in those files stays as it
was.

What else you might see:

- `skipped Codex: ~/.codex doesn't exist …` (or Claude Code): you haven't
  started that tool. If you use it, start it once and run install again;
  if you don't, ignore the line.
- **A message starting with `install:` means it stopped.** Any lines
  printed above it are changes it made; nothing else changed. It names the
  path and what to do. The two you're most likely to meet:
  - `install: neither ~/.claude nor ~/.codex exists: …`: start Claude Code
    or Codex once, then rerun.
  - `install: … but the Workbench has a skill named '…' that goes there;
    move yours aside (or rename it), then rerun`: one of your own skills
    has the same name as a Workbench skill. Move or rename yours, then run
    install again.
- `nothing to do: already installed`: running it again changes nothing.
- `env: invalid option -- 'S'` (some older Linux versions): run
  `python3 ~/.agents/context-workbench/install` instead, and tell your
  agent to run the Workbench's scripts the same way
  (`python3 ~/.agents/context-workbench/bin/context-lint …`). To avoid
  repeating that, put it in your personal rules ([Make it
  yours](make-it-yours.md)).

### Step 3: check it

```bash
~/.agents/context-workbench/install --check
```

**No output means everything is in place.** Otherwise each line names
what's missing and what to do, usually "run install".

### Step 4: see it in a session

Start a new session in any folder (`claude` for Claude Code, `codex` for
Codex). The first time you start a tool in a folder, it asks whether you
trust that folder: say yes for your own folders. Then ask:

> Do you have the Context Workbench rules loaded, and which workbench skills
> can you use?

It should say yes and name `workbench-setup`, `workbench-plan` and
`workbench-help` among others. You can also type `/skills` to see the list.
A session that was open before you installed won't have the rules: start a
new one.

To end a session, type `/quit` (it works in both tools; Claude Code also
accepts `/exit`).

## 4. Your first project

### Workspace or repository?

A *context root* is the folder that holds a project's context. It comes in
two kinds:

- **A workspace**: a plain folder (not a Git repository) that holds your
  repositories. Its context stays private on your machine, and it can have
  a `notes/` folder for your own writing. Choose this when the context
  includes anything you wouldn't share.
- **A repository**: the top folder of a Git repository, whose context is
  committed and shared with everyone who can read the repository. Choose
  this when collaborators should see the same context. Nothing private goes
  in it.

**The kind follows from the folder you start in.** Set up in the top folder
of a Git repository and you get a repository root; set up in a plain folder
and you get a workspace. If you're unsure, choose a workspace.

### Set it up

1. **Go to the folder that will be the root.**
   - *Workspace:* make a new plain folder, outside any Git repository, and
     put your repository inside it:

     ```bash
     mkdir -p ~/work/my-analysis
     cd ~/work/my-analysis
     git clone <your repository's URL>
     ```

   - *Repository:* go to the repository's top folder, the one that holds
     its `.git`.
2. Start your agent there and ask: **"Set up context files for this
   project."** The `workbench-setup` skill confirms which kind of root this
   is, then creates `AGENTS.md`, `CLAUDE.md`, `context/README.md` and
   `logs/` (and `notes/` in a workspace). Expect it to ask permission to run
   the Workbench's scripts and read its files: allow them.
3. Fill in `AGENTS.md` with the agent: what the project is, your rules, and
   **what is private and where it must never go**. Rules live here, not in
   other files, because this is the file every session reads.
4. The agent finishes by running the Workbench's check (the *lint*). No
   output means the files are well formed. In a folder that already held
   files (an existing repository, say), it also records which version of the
   standard the project follows; that extra step is expected.

**Already have notes, a long `CLAUDE.md` or a to-do file?** Ask instead:
**"Migrate this project onto the Workbench."** The agent takes stock and
proposes a plan first. Nothing moves until you agree.

## 5. The daily routine

"The project folder" below is the root folder you set up in. Start your
sessions there, not in a repository inside it.

1. **Start in the root folder and say: "Pick up where we left off."** The
   tool has already loaded the rules and `AGENTS.md`; this makes the agent
   read the index, the current state file and the last log entry, and tell
   you the next step.
2. **Plan before big pieces of work:** "Plan *the next step*." The
   `workbench-plan` skill shows you a draft (the goal, how you'll know it's
   done, the steps); once you agree, it writes it into the state file.
3. **Work.** When you decide something, the agent records it where it
   belongs. You can always say "record that decision".
4. **Before you stop,** ask: "Update the state file and the log before we
   stop." The `workbench-refresh` skill saves where things stand and tells
   you how to pick up. Open the state file (listed in `context/README.md`)
   and check that it names the next step: that is what the next session
   starts from. Do the same when a conversation has grown long: save, then
   start a fresh session and pick up.
5. **End the session** with `/quit`.

The agent runs the lint after changing context files. A clean run prints
nothing; if it prints problems, ask the agent to fix them.

## 6. When something goes wrong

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
  runs it, though `python3 --version` in your terminal shows a newer one:
  the agent's commands find a different `python3`. Do the Codex check in
  section 2 and follow it, then start a new session.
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
