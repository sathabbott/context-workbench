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
agents. You start one in a project folder, in a terminal or their desktop
apps, and talk to it in plain language. It reads and edits your files and
runs commands, asking your permission depending on its settings.

**They forget.** Every session starts from nothing, and a long session gets
*compacted*: the tool shortens the conversation to make room, and details
get lost. Whatever you explained yesterday is gone today unless it was
written down.

**The Workbench writes it down, in a fixed place.** Each project gets:

- `AGENTS.md`: your rules for agents working in the project (what they may
  and may not do, what is private). Both tools read it.
- `context/`: where things stand, what was decided and why. A file called
  `context/README.md` lists them all.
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
3. **Claude Code, Codex, or both**, installed by following each tool's own
   instructions and **started once**. Starting a tool creates its settings
   folder (`~/.claude` or `~/.codex`), which is how the Workbench knows you
   have it.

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

It prints one line for each change it makes, something like:

```
linked ~/.claude/skills/workbench-setup
linked ~/.agents/skills/workbench-setup
…
added the import line to ~/.claude/CLAUDE.md
added the rules block in ~/.codex/AGENTS.md
```

What happened: the Workbench's *skills* (instructions an agent loads when
your request matches one, such as "set up context files") are now linked
into both tools' skill folders. Claude Code now loads the rules through one
added line in `~/.claude/CLAUDE.md`. Codex gets a copy of them in a marked
block in `~/.codex/AGENTS.md`. Everything else in those files stays as it
was.

What else you might see:

- `skipped Codex: ~/.codex doesn't exist …` (or Claude Code): you haven't
  started that tool yet. Start it once, then run install again.
- `install: … ; move it aside, then rerun`: something of yours is in the
  way. Install changed nothing; deal with the path it names and run it
  again.
- `env: invalid option -- 'S'` (some older Linux versions): run
  `python3 ~/.agents/context-workbench/install` instead.

### Step 3: check it

```bash
~/.agents/context-workbench/install --check
```

**No output means everything is in place.** Otherwise each line names
what's missing and what to do, usually "run install".

### Step 4: see it in a session

Start a new session in any folder (`claude` for Claude Code, `codex` for
Codex) and ask:

> Do you have the Context Workbench rules loaded, and which workbench skills
> can you use?

It should say yes and name `workbench-setup`, `workbench-plan` and
`workbench-help` among others. You can also type `/skills` to see the list.
A session that was already open before you installed won't have them:
start a new one.

## 4. Your first project

### Workspace or repository?

A *context root* is the folder that holds a project's context. Choose one of
two kinds:

- **A workspace**: a plain folder that holds your repositories, such as
  `~/work/my-analysis/` with the analysis code checked out inside it. Its
  context stays private on your machine, and it can have a `notes/` folder
  for your own writing. Choose this when the context includes anything you
  wouldn't share.
- **A repository**: the top folder of a Git repository, whose context is
  committed and shared with everyone who can read the repository. Choose
  this when collaborators should see the same context. Nothing private goes
  in it.

If you're unsure, start with a workspace.

### Set it up

1. Start your agent in the project folder.
2. Ask: **"Set up context files for this project."** The `workbench-setup`
   skill asks which kind of root you want, then creates `AGENTS.md`,
   `CLAUDE.md`, `context/README.md` and `logs/` (and `notes/` in a
   workspace).
3. Fill in `AGENTS.md` with the agent: what the project is, your rules,
   and **what is private and where it must never go**. Rules live here,
   not in other files, because this is the file every session reads.
4. The agent finishes by running the Workbench's check (the *lint*). No
   output means the files are well formed.

**Already have notes, a long `CLAUDE.md` or a to-do file?** Ask instead:
**"Migrate this project onto the Workbench."** The agent takes stock and
proposes a plan first. Nothing moves until you agree.

## 5. The daily routine

1. **Start in the project folder.** The agent reads the rules, then
   `AGENTS.md`, the index and the current state. To check, ask: "Where do
   things stand?"
2. **Plan before big pieces of work:** "Plan *the next step*." The
   `workbench-plan` skill writes the goal, how you'll know it's done and
   the steps into the project's state file. Read it and correct it.
3. **Work.** When you decide something, the agent records it where it
   belongs. You can always say "record that decision".
4. **Before you stop,** ask: "Update the state file and the log before we
   stop." Check that the state file names the next step: that is what the
   next session starts from.
5. **Next time,** in a new session: "Pick up where we left off."

The agent runs the lint after changing context files. A clean run prints
nothing; if it prints problems, ask the agent to fix them.

## 6. When something goes wrong

- **The agent doesn't seem to know the project.** Ask it to "find the
  context root and read the state file". If it still has no rules, run
  `~/.agents/context-workbench/install --check`.
- **Your tool keeps asking permission** to run the Workbench's scripts or
  read its files: that's your tool's own safety setting. Allow it when
  you're happy to; you can usually allow it permanently from the prompt.
- **Codex ignores the rules.** A file `~/.codex/AGENTS.override.md` hides
  them; `install --check` will say so.
- **Not sure where something belongs?** Ask "Where should this go?" The
  `workbench-help` skill answers from the standard.

## 7. Where to go next

- The [tutorial](tutorial/README.md): a small made-up analysis, start to
  finish, across several sessions.
- [Make it yours](make-it-yours.md): your own rules and skills, alongside
  the Workbench's.
- The [standard](standard.md): how it all works. Start with *Principles*,
  *Layout* and *Headers and the index*.
- Updating later: see the [README](README.md#update).
