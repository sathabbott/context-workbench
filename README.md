# Context Workbench

Context Workbench gives Claude Code, Codex and other coding agents\* a
proper place to work on your project, whether that's an analysis, a
codebase or a paper. Set it up once, and your agent keeps the project's
notebook as it works: the rules you set, the decisions you made, where
things stand and what happened along the way. These are plain files you
can read (*context files*), and you don't maintain them by hand. A fresh
chat reads them and picks up where the last one stopped.

The bench comes with tools your agent picks up when a task calls for
them. *Skills* (instructions an agent loads for one kind of task) plan
work across chats with an independent reviewer, hand work to another
chat, and save your place at the end of a session. Scripts check that
the files stay in shape. The agent also records what you've allowed it
to do, in your words, with when each permission ends.

\* Built and tested with Claude Code and Codex. In a Kilo CLI trial,
the saved files passed the checks for tutorial Sessions 1 and 2.
Sessions 3–5 remain unverified. [Set up other agents by hand](getting-started.md#set-up-another-agent).

In the tutorial, you save a plan to fit a made-up mass spectrum and leave
the background model undecided. Open a fresh chat in that folder, ask
where things stand and see if the agent finds the choice you left open.

- **See how it works**
  - Read through the [tutorial](tutorial/README.md) without installing anything.
- **Install with a walkthrough**
  - Follow [Getting started](getting-started.md) for each step and what to look for.
- **Go straight to the commands**
  - Check [what you need](#what-you-need), then [install](#install).

The Workbench is in early development (0.x, pre-release). Changes may
require you to adjust your projects. Your agent can also miss a step, so
the guides tell you what to look for.

### Already use an agent? 

[Pick up yesterday’s work in a fresh chat](getting-started.md#pick-up-a-checked-result-in-a-fresh-chat);
find the input you checked and the decision you left open.

Or [compare the Workbench with your setup](#already-have-a-system).

## What you need

- macOS or Linux, with Git.
- Python 3.11 or later as `python3`. Run `python3 --version`. If you use
  Codex, also run `"$SHELL" -lc 'python3 --version'`. **Both must show
  3.11 or later** for Codex. If a check fails, see
  [Python and login shells](getting-started.md#python-and-login-shells).
- Claude Code, Codex, or both. Start each tool once to create its settings
  folder, then ask it to run `python3 --version` in your project. Check
  that the agent also sees Python 3.11 or later.

## Install

Choose where the agent may work before cloning.

- **Inside one project only**
  - Start in a plain folder on your project disk or at the top of an existing Git checkout. [Install inside one project](getting-started.md#install-inside-one-project) sets up the Workbench there and checks your first context files.
- **A location you choose, or setup without a chat**
  - Follow [Custom setup from your terminal](getting-started.md#custom-setup-from-your-terminal).
- **Personal installation across projects**
  - Use the steps below.

A project installation uses only the project's skills unless you choose to [allow your own](getting-started.md#personal-skills-in-a-project).

A private workspace can hold smaller workspaces and Git checkouts with
their own context. Each root keeps its own state and logs. The enclosing
workspace's rules continue to apply. [See the layout](standard.md#layout).

1. Clone the repository to your personal Workbench folder.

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

   **No output and exit status 0** mean the check passed: the clone is
   unchanged, and the links and lines install added are in place for the
   tools whose settings folders the installer found.

4. Open a fresh Claude Code or Codex session so it loads the rules.
   It may ask for permission to run the Workbench's scripts or read the
   standard. Not sure which model or effort to choose? Start with
   [the setting for your plan](models-and-efforts.md#1-find-your-starting-setting).

### Choose what to do next

- [Practise with the peak-fit tutorial](tutorial/README.md). Run it
  yourself from Session 0, or read along on the page.
- [Set up a project](getting-started.md#set-up-a-project) with context files
  in a private workspace or a shared repository.
- [Migrate an existing project](getting-started.md#migrate-an-existing-project)
  by taking stock of the notes and instructions it already has.

## Use it

Skills are instructions your agent can load when a request matches.
Ask in your own words, or name a skill and say what you want it to do.
For example, in a new project folder, send
`/workbench-setup Set up context files in this folder.` in Claude Code
or `$workbench-setup Set up context files in this folder.` in Codex.

| I want to… | Ask for this |
|---|---|
| **Set up or migrate a project** | Ask `workbench-setup` to set up context files in your private workspace or shared repository. If the project already has notes and instructions, ask to migrate it. |
| **Plan work** | Ask `workbench-plan` to show a draft and wait. You can draft outside a Workbench project too. In a Workbench project, say when to **save** the agreed plan and when to **start** the work. You can also ask what can run while you're away or which chats you'd need. [Plan work across chats](chat-planning.md) |
| **Give an existing task to another chat** | Ask `workbench-handoff` to transfer the task. The old owner pauses. The recipient checks the saved work and acknowledges it. The publisher (the person or chat updating the task record) verifies the evidence and records the switch. The recipient reads back the switch before starting. [Try a handoff in the tutorial](tutorial/README.md#hand-over-the-four-bin-check) |
| **Ask how something works** | Ask `workbench-help` how to use the Workbench or where something belongs. |
| **Check one or more projects** | Ask `workbench-check` to check this project, or name several folders. For “check all my projects,” it reads your selected private list and reports which entries it could check. You can [save a list location](getting-started.md#choose-a-private-list-of-known-roots) for personal or project wiring. |
| **Stop or start fresh with the same owner** | Ask `workbench-refresh` to update the state file and log before you stop. In the fresh session, ask to pick up from the saved files. |
| **Tidy or upgrade project context** | Ask `workbench-maintain` to reorganise, split or slim your context files, or bring them up to the current standard. |

If a fresh chat can't find your saved work or the right skill, see
[Session and project questions](getting-started.md#session-and-project-questions).

## Update

In the **Workbench checkout** you want to update, run
`git status --porcelain --untracked-files=all`. It should succeed and print
nothing. If it fails or lists files, stop and [save your work](#recover-from-local-changes-in-the-installed-copy)
before you pull. Check again after the pull, before running the installer.

- **Project installation**
  - Run `git pull --ff-only` once in the chosen checkout. For each project
    using it, set `project` to the project's absolute path. From the checkout
    run `./install --project "$project"` and `./install --project "$project" --check`.
    Repeat the original `--within` flags on both commands.
  - If a tracked rules block differs, use a matching checkout or [review
    the update with the project](getting-started.md#install-messages).
- **Personal installation**
  - From the checkout (normally `~/.agents/context-workbench`), run
    `git pull --ff-only`. Once you've confirmed the checkout is clean,
    run `./install && ./install --check`.

- Stop at the first failure. If your local branch and the
  remote diverged, `--ff-only` stops the pull before a merge. If you see
  a message about local changes, [inspect and save them](#recover-from-local-changes-in-the-installed-copy).
  For other install or check problems, see [Install messages](getting-started.md#install-messages).
- Rerunning install refreshes the copy of the rules Codex reads. Open a
  fresh session to use the updated instructions. If you used the prototype
  with `claude --plugin-dir`, start plain `claude` and use
  `/workbench-plan` or `/workbench-handoff`.
- If `./install --version` in the checkout shows a commit where you expected a version,
  the checkout may be older than the first version tag, or the tags didn't
  arrive with the pull (a clone made with `--no-tags`, say). For missing
  tags, run `git fetch --tags` in that checkout.
- To see whether your project has an upgrade to do, check its adopted
  version and the [Workbench version guide](versioning.md).
- Keep your rules and skills in your own settings. Leave the installation
  clone unedited. [Make it yours](make-it-yours.md)

## Check

```bash
~/.agents/context-workbench/install --check
```

No output and exit status 0 mean the check passed for the detected
tools. A reported problem gives you the path and what
to do next. To check a project's context files, use [workbench-check](#use-it).

To see which version you have, run `~/.agents/context-workbench/install --version`.
It shows the checkout release and its project upgrade target.
[How to read the two values](versioning.md#1-check-your-workbench) · [Move from testers to main](tester-migration.md)

### Recover from local changes in the installed copy

Run these commands **inside the Workbench checkout** you are updating.
Quote paths with spaces when you change folders, for example
`cd "$project/tools/Workbench copy"`. Check that `git rev-parse --show-toplevel`
names the Workbench checkout before going on.

```bash
git status
git diff
git diff --cached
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
git stash push --include-untracked -m "Save local Workbench changes"
git status
```

Look for `nothing to commit, working tree clean`, then resume the update
or migration in that same checkout.

## Uninstall

For one project, run `./install --project "$project" --uninstall` from
the chosen checkout with the original scope flags. This removes your
personal skill selection for that project. It keeps your analysis,
context files, software checkout, roots list and saved roots-list choice.
Removing shared instructions from a tracked `AGENTS.md` goes through
the project's review.

For a personal installation, run

```bash
~/.agents/context-workbench/install --uninstall
```

It removes only what install added: the skill links, the import line and the
Codex block (and the file holding either, if nothing else is left in it).
Your projects' context files, your own settings and your list of known
roots stay. This includes a saved choice of list location and the list
itself (by default `~/.agents/context-workbench-roots.txt`). If you installed
with `CLAUDE_CONFIG_DIR` or `CODEX_HOME` set, set them the same way when you
uninstall. Delete `~/.agents/context-workbench` afterwards if you want it
gone.

## Already have a system?

Skip this section if the Workbench is your first setup. It's for you if
you already keep a long instructions file, lean on your tool's memory, or
use a *knowledge format* (a folder of Markdown files with metadata
describing what you know).

Those keep what you know. A project in progress also needs to say where
it stands, who is working on it and what the agent may do.

| You've probably met… | What the Workbench does |
|---|---|
| An instructions file that grew until the agent skimmed it | Keeps rules in `AGENTS.md` and moves the rest to context files read in layers: the index, a file's 7-line header, then only the section needed. |
| Notes you can't tell are still true | Gives every Markdown context file a header that says how far to trust it (`status`, `as-of`), and rewrites a state file to say what is true now. |
| A format nothing checks | Fails `context-lint` on a Markdown file without its header or over the size budget, and on a file missing from the index. Note that agents run it after each change to context files, logs or instruction files (`AGENTS.md`, `AGENTS.override.md`); there are no hooks. |
| Two tools, two setups | Gives Claude Code and Codex the same files and the same rules. |
| “Which chat is doing this?” | Names an owner for each task; in a handoff the old owner stops until the switch is recorded. |
| A permission given once and assumed forever | Records a standing permission in your words, with when it ends. |
| Updates that quietly break projects | Gives each minor version an upgrade checklist. Patches need no project changes. [Changelog](CHANGELOG.md) · [Versions](versioning.md) |

### What it costs

- Accept a fixed shape: the same 7-line header on every Markdown file in
  `context/` and `logs/`, and the same folder names in every project
  (`context/` and `logs/`, plus `notes/` in a private workspace).
- Install Python 3.11 or later for the scripts.
- Expect about 100 lines of rules in every session.
- Wire other tools in by hand; `install` knows Claude Code and Codex only.
- Keep Markdown files with another kind of header (YAML frontmatter, say)
  outside `context/` and `logs/`.

### Build on it

- Keep your own rules and skills beside the Workbench's, outside the
  clone, so updates don't collide. [Make it yours](make-it-yours.md)
- The maintainer's own projects and personal skills run on it.

## References

- [The context file standard](standard.md)
- [Script options and exit statuses](scripts.md)
- [Personal rules and skills](make-it-yours.md)
- [Models and efforts for your plan](models-and-efforts.md)
- [How to contribute](CONTRIBUTING.md)

## License

BSD 3-Clause: see [LICENSE](LICENSE).
