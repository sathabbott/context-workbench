# Context Workbench

In the [tutorial](tutorial/README.md), you plan a fit to a made-up mass
spectrum and leave the background model undecided. Open a fresh chat in
that folder and ask where things stand. Claude Code or Codex reads the
saved plan and tells you which choice you left open.

Context Workbench keeps your project's rules, decisions and progress in
plain files so either tool can pick up in a new session. It includes a
[standard](standard.md) for those files, scripts that check them, and skills
that help your agent use them.

- **New to AI coding agents?** Follow [Getting started](getting-started.md)
  to install the Workbench and see what to expect at each step.
- **Just want the commands?** Check [what you need](#what-you-need) and
  [install](#install).

**Status:** early development (0.x, pre-release). Things may still change in
ways that need you to adjust your projects.

## What you need

- macOS or Linux, with Git.
- Python 3.11 or later as `python3`. Run `python3 --version`. If you use
  Codex, also run `"$SHELL" -lc 'python3 --version'`. **Both must show
  3.11 or later** for Codex. If a check fails, see
  [Before you start](getting-started.md#2-before-you-start).
- Claude Code, Codex, or both, each started at least once (that creates its
  settings folder, which install looks for).

## Install

1. Clone the repository to the Workbench's install folder.

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
   ```

2. Run its install script.

   ```bash
   ~/.agents/context-workbench/install
   ```

   If install skips a tool you use, start it once and run install again.
   You can leave an unused tool skipped. See [Install messages](getting-started.md#install-messages)
   for help with errors.

3. Check the installation.

   ```bash
   ~/.agents/context-workbench/install --check
   ```

   **No output means the check passed.**

### Choose what to do next

- [Practise in an empty tutorial folder](tutorial/README.md#session-0-make-the-folder).
- [Set up a project](getting-started.md#set-up-a-project) with context files
  in a private workspace or a shared repository.
- [Migrate an existing project](getting-started.md#migrate-an-existing-project)
  by taking stock of the notes and instructions it already has.

Start a fresh session so your tool loads the rules. The tool may ask
permission to run the Workbench's scripts or read the standard.

## Use it

Skills are instructions your agent can load when a request matches.
Ask in your own words or name a skill directly. In Claude Code, type
`/workbench-setup` or another skill's name. In Codex, type
`$workbench-setup`.

- **Set up:** in a project folder, ask your agent to set up context files.
  The `workbench-setup` skill asks whether the folder is a **workspace** (a
  private folder that holds your repositories) or a **repository** whose
  context you want to share with everyone who can read it, then creates the
  files with you. To move an existing project onto the standard, ask it to
  migrate the project.
- **Plan:** ask for a draft or type `/workbench-plan` in Claude Code.
  The agent shows you the draft and waits. You can plan outside a
  Workbench project too. In a project,
  you can agree to save the plan and come back to it later. Tell the agent
  when to start the work. You can also ask which chats you need
  or what you can safely start before stepping away. [Plan with another chat](chat-planning.md)
- **Hand work to another chat:** say “Have another chat take over this
  task,” or type `/workbench-handoff` in Claude Code. The old owner stays
  paused until the new chat has checked the saved work and the publisher
  records the switch. The new owner reads it back before starting.
- **Help:** ask how the Workbench works, or where something belongs
  (`workbench-help`).
- **Check:** ask it to check this project, or list the project folders
  you want it to check together. The
  `workbench-check` skill reports broken links, stale or oversized files and
  install problems in plain words, and changes nothing unless you ask.
- **Stop or start fresh:** before you stop, or when a conversation has
  grown long, ask it to update the state file and the log. The
  `workbench-refresh` skill saves where things stand, and the next session
  picks up from the files.
- **Tidy:** ask it to reorganise, split or slim the project's context
  files, or upgrade them to the latest change (`workbench-maintain`).

## Update

```bash
git -C ~/.agents/context-workbench pull
~/.agents/context-workbench/install
```

Running install again refreshes the copy of the rules Codex reads.
If you used the Workbench prototype with `claude --plugin-dir`, start
plain `claude` and use `/workbench-plan` or `/workbench-handoff`.
Start a fresh session to use the updated instructions. Never
edit the files in `~/.agents/context-workbench` yourself: your own rules and
skills belong in your own settings. [Make it yours](make-it-yours.md) shows
where they go.

## Check

```bash
~/.agents/context-workbench/install --check
```

It prints nothing when the check passes. Otherwise, each line names a
problem and what to do.

### Recover from local changes in the installed copy

If the check reports local changes, inspect them first.

```bash
git -C ~/.agents/context-workbench status
git -C ~/.agents/context-workbench diff
git -C ~/.agents/context-workbench diff --cached
```

`status` also lists untracked files. Open those separately to see what
they contain. Copy anything you want to keep to a folder outside the
clone. Put your own rules and skills in your settings as described in
[Make it yours](make-it-yours.md).

With your copies saved, you can clean up while keeping a Git backup of
the changes. This stashes staged and unstaged changes and untracked files
from the working tree. You can see the backup with `git stash list` in
the clone.

```bash
git -C ~/.agents/context-workbench stash push --include-untracked -m "Save local Workbench changes"
git -C ~/.agents/context-workbench status
```

Look for `nothing to commit, working tree clean`, then run
`~/.agents/context-workbench/install --check` again.

## Uninstall

```bash
~/.agents/context-workbench/install --uninstall
```

It removes only what install added: the skill links, the import line and the
Codex block (and the file holding either, if nothing else is left in it).
Your projects' context files and your own settings stay. If you installed
with `CLAUDE_CONFIG_DIR` or `CODEX_HOME` set, set them the same way when you
uninstall. Delete `~/.agents/context-workbench` afterwards if you want it
gone.

## License

BSD 3-Clause: see [LICENSE](LICENSE).
