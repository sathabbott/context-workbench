# Context Workbench

AI coding agents like Claude Code and Codex forget: a long conversation gets
compacted, a new session starts from nothing. Context Workbench keeps what a
project knows in plain files instead (what was decided, where the work
stands, what happened) so that any session, in either tool, can pick up where
the last one stopped.

It is a small **standard** for those files, plus the scripts that check them
and skills that help your agent use them. **New to AI coding agents?** Start
with [Getting started](getting-started.md): it walks through installing,
your first project and the daily routine. The [standard](standard.md)
explains how it all works.

**Status:** early development (0.x, pre-release). Things may still change in
ways that need you to adjust your projects.

## What you need

- macOS or Linux, with Git.
- Python 3.11 or later as `python3` (check with `python3 --version`; with
  Codex, also `$SHELL -lc 'python3 --version'`: see [Getting
  started](getting-started.md), section 2).
- Claude Code, Codex, or both, each started at least once (that creates its
  settings folder, which install looks for).

## Install

1. Clone the repository to the one place the Workbench lives:

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
   ```

2. Run its install script:

   ```bash
   ~/.agents/context-workbench/install
   ```

   It prints each change it makes. For each tool you have, it links the
   Workbench's skills into that tool's skill folder and makes the tool
   load the Workbench's rules: an import line in `~/.claude/CLAUDE.md` for
   Claude Code, a marked block in `~/.codex/AGENTS.md` for Codex. (If you
   set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, it uses those folders instead.)
   Everything else in those files stays as it is.

   If it says "skipped Claude Code" or "skipped Codex", start that tool once
   and run install again. If something is in its way (a different link where
   the skill link goes, a file it can't read or write), it stops before
   changing anything and names the path: deal with that path, then run it
   again. If your system says `env: invalid option -- 'S'` (some older Linux
   versions), run it as `python3 ~/.agents/context-workbench/install`, and
   tell your agent to run the Workbench's scripts with `python3` the same way.

3. Start a new session in your tool. The rules load from then on.

The first time an agent runs one of the scripts or reads the standard, your
tool may ask for permission; allow it if you're happy to.

## Use it

The Workbench works through skills: instructions your agent loads when a
request matches. You ask in your own words; the agent picks the skill. If
it doesn't, name the skill: in Claude Code type `/workbench-setup` (or
another skill's name), in Codex type `$workbench-setup`.

- **Set up:** in a project folder, ask your agent to set up context files.
  The `workbench-setup` skill asks whether the folder is a **workspace** (a
  private folder that holds your repositories) or a **repository** whose
  context you want to share with everyone who can read it, then creates the
  files with you. To move an existing project onto the standard, ask it to
  migrate the project.
- **Plan:** ask it to plan a piece of work. The `workbench-plan` skill
  writes the plan into the project's state file, so the next session can
  carry on.
- **Help:** ask how the Workbench works, or where something belongs
  (`workbench-help`).
- **Check:** ask it to check the project's context files. The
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

Running install again refreshes the copy of the rules Codex reads. Never
edit the files in `~/.agents/context-workbench` yourself: your own rules and
skills belong in your own settings. [Make it yours](make-it-yours.md) shows
where they go.

## Check

```bash
~/.agents/context-workbench/install --check
```

It prints nothing when everything is in place. Otherwise each line says what
is missing or out of date and what to do, usually "run install". If it
reports local changes in `~/.agents/context-workbench`, someone edited the
installed copy: move anything you want to keep into your own settings,
then put the clone back as it was with
`git -C ~/.agents/context-workbench restore .` and
`git -C ~/.agents/context-workbench clean -fd` (which deletes files that
aren't part of the Workbench). `git -C ~/.agents/context-workbench status`
then shows nothing.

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
