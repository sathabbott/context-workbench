# Context Workbench

AI coding agents like Claude Code and Codex forget: a long conversation gets
compacted, a new session starts from nothing. Context Workbench keeps what a
project knows in plain files instead (what was decided, where the work
stands, what happened) so that any session, in either tool, can pick up where
the last one stopped.

It is a small **standard** for those files, plus the scripts that check them
and a skill that sets them up. The [standard](standard.md) explains it all;
start with its first three sections.

**Status:** early development (0.x, pre-release). Things may still change in
ways that need you to adjust your projects.

## What you need

- macOS or Linux, with Git.
- Python 3.11 or later as `python3` (check with `python3 --version`).
- Claude Code, Codex, or both.

## Install

1. Clone the repository to the one place the Workbench lives:

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
   ```

2. Run its install script:

   ```bash
   ~/.agents/context-workbench/install
   ```

   It prints what it changed. For each tool you have, it links the
   `context-files` skill into that tool's skill folder and makes the tool
   load the Workbench's rules: an import line in `~/.claude/CLAUDE.md` for
   Claude Code, a marked block in `~/.codex/AGENTS.md` for Codex. Everything
   else in those files stays as it is. It never overwrites something it
   didn't create; if something is in the way, it stops and tells you.

3. Start a new session in your tool. The rules load from then on.

The first time an agent runs one of the scripts or reads the standard, your
tool may ask for permission; allow it if you're happy to.

## Use it

In a project folder, ask your agent to set up context files. It uses the
`context-files` skill: it asks whether the folder is a **workspace** (a
private folder that holds your repositories) or a **repository** whose
context you want to share with everyone who can read it, then creates the
files with you. To move an existing project onto the standard, ask it to
migrate the project.

## Update

```bash
git -C ~/.agents/context-workbench pull
~/.agents/context-workbench/install
```

Running install again refreshes the copy of the rules Codex reads. Never
edit the files in `~/.agents/context-workbench` yourself: your own rules and
skills belong in your own settings.

## Check

```bash
~/.agents/context-workbench/install --check
```

It prints nothing when everything is in place. Otherwise each line says what
is missing or out of date, usually with "run install".

## Uninstall

```bash
~/.agents/context-workbench/install --uninstall
```

It removes only what install added: the skill links, the import line and the
Codex block. Your projects' context files and your own settings stay. Delete
`~/.agents/context-workbench` afterwards if you want it gone.

## License

BSD 3-Clause: see [LICENSE](LICENSE).
