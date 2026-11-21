# Context Workbench

A fresh chat shouldn't mean explaining your whole project again. Context
Workbench keeps your rules, decisions and progress in plain files
(*context files*) that coding *agents* such as Claude Code and Codex can
both read. It provides a standard for those files, scripts to check them,
and *skills*: instructions your agent loads for a particular task.

In the tutorial, you save a plan to fit a made-up mass spectrum and leave
the background model undecided. Open a fresh chat in that folder, ask
where things stand and see if the agent finds the choice you left open.

- **See how it works.** Read through the [tutorial](tutorial/README.md)
  without installing anything.
- **Install with a walkthrough.** Follow [Getting started](getting-started.md)
  for each step and what to look for.
- **Go straight to the commands.** Check [what you need](#what-you-need),
  then [install](#install).

The Workbench is in early development (0.x, pre-release). Changes may
require you to adjust your projects. Your agent can also miss a step, so
the guides tell you what to look for.

## What you need

- macOS or Linux, with Git.
- Python 3.11 or later as `python3`. Run `python3 --version`. If you use
  Codex, also run `"$SHELL" -lc 'python3 --version'`. **Both must show
  3.11 or later** for Codex. If a check fails, see
  [Python and login shells](getting-started.md#python-and-login-shells).
- Claude Code, Codex, or both, each started at least once (that creates its
  settings folder, which install looks for).

## Install

Choose where the agent may work before cloning.

- **Inside one project only.** Follow [Install inside one project](getting-started.md#install-inside-one-project). Everything the agent needs from the Workbench can live in that project.
- **A location you choose, or setup without a chat.** Follow [Custom setup from your terminal](getting-started.md#custom-setup-from-your-terminal).
- **Personal installation across projects.** Use the steps below.

A project installation uses only the project's skills unless you choose to [allow your own](getting-started.md#personal-skills-in-a-project).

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
| **Check one or more projects** | Ask `workbench-check` to check this project, or name several folders. For “check all my projects,” it reads your selected private list and reports which entries it could check. In a project-only session the list is off unless you select one. [List of known roots](scripts.md#the-list-of-known-roots) |
| **Stop or start fresh with the same owner** | Ask `workbench-refresh` to update the state file and log before you stop. In the fresh session, ask to pick up from the saved files. |
| **Tidy or upgrade project context** | Ask `workbench-maintain` to reorganise, split or slim your context files, or bring them up to the current standard. |

If a fresh chat can't find your saved work or the right skill, see
[Session and project questions](getting-started.md#session-and-project-questions).

## Update

For a project installation, pull in the chosen checkout and rerun its `install --project "$project"` and `install --project "$project" --check` in each project using it. A tracked rules-block update belongs in the project’s usual review. The commands below update a personal installation.

```bash
git -C ~/.agents/context-workbench pull --ff-only &&
  ~/.agents/context-workbench/install &&
  ~/.agents/context-workbench/install --check
```

- The commands stop at the first failure. If your local branch and the
  remote diverged, `--ff-only` stops the pull before a merge. If you see
  a message about local changes, [inspect and save them](#recover-from-local-changes-in-the-installed-copy).
  For other install or check problems, see [Install messages](getting-started.md#install-messages).
- Rerunning install refreshes the copy of the rules Codex reads. Open a
  fresh session to use the updated instructions. If you used the prototype
  with `claude --plugin-dir`, start plain `claude` and use
  `/workbench-plan` or `/workbench-handoff`.
- To adopt a numbered change in a project, check the changes and ask
  `workbench-maintain` to upgrade that project. [Changelog](CHANGELOG.md)
- Keep your rules and skills in your own settings. Leave the installation
  clone unedited. [Make it yours](make-it-yours.md)

## Check

```bash
~/.agents/context-workbench/install --check
```

No output and exit status 0 mean the check passed for the detected
tools. A reported problem gives you the path and what
to do next. To check a project's context files, use [workbench-check](#use-it).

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

For one project, run its chosen checkout’s `install --project "$project" --uninstall`. It keeps your analysis, context files and the software checkout. Removing shared instructions from a tracked `AGENTS.md` goes through the project's review. The following commands apply to personal wiring.

```bash
~/.agents/context-workbench/install --uninstall
```

It removes only what install added: the skill links, the import line and the
Codex block (and the file holding either, if nothing else is left in it).
Your projects' context files, your own settings and your list of known
roots (`~/.agents/context-workbench-roots.txt`) stay. If you installed
with `CLAUDE_CONFIG_DIR` or `CODEX_HOME` set, set them the same way when you
uninstall. Delete `~/.agents/context-workbench` afterwards if you want it
gone.

## References

- [The context file standard](standard.md)
- [Script options and exit statuses](scripts.md)
- [Personal rules and skills](make-it-yours.md)
- [Models and efforts for your plan](models-and-efforts.md)
- [How to contribute](CONTRIBUTING.md)

## License

BSD 3-Clause: see [LICENSE](LICENSE).
