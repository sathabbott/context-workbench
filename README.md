# <img src="website/mark.svg" id="context-workbench" width="32" height="32" align="absmiddle" alt=""> Context Workbench

Agentic tools made easy. With Context Workbench, your coding *agent*
(a tool like Claude Code or Codex that reads and edits your files)
organizes your project’s knowledge as it works. It saves your rules,
decisions and results as plain text you can read and correct.

An index helps it find what each task needs and avoid *context bloat*,
when too much information buries what matters.

- **New to coding agents?**
  - [Read the tutorial](tutorial/README.md) without installing anything
    or [walk through your first project](getting-started.md).
- **Already use an agent?**
  - [Compare with your setup](#already-have-a-system) or
    [go straight to the commands](#what-you-need).
- **Someone sent you a project?**
  - [Join the project](getting-started.md#join-an-existing-project)
    and check what came with it.

[Daily use](getting-started.md#when-work-spans-sessions) · [Skills](#use-it) · [Get help](getting-started.md#6-when-something-goes-wrong) · [Check](#check) · [Update](#update) · [Uninstall](#uninstall)

## What did we decide yesterday?

Say you’re about to fit a peak. Yesterday you checked the data and
asked your agent to save where you stopped. Today you open the
project’s *state file*, the record of what’s done and what’s next.
Here’s what you find.

> **Peak fit**
>
> Checked `data/spectrum.csv`. Summing the `count` column over 80 rows
> gave 21,500 events. We still need to choose a model for the
> background under the peak.

Imagine starting a new *chat*, a conversation with your agent, in that
folder. What would you expect it to say if you asked this?

> Which file did we check? How many events did we count? What do I
> still need to decide?

The last question is the fun one. A chat can add up the counts again.
Can it tell which decision you left open?
[Try it with the practice data](getting-started.md#pick-up-a-checked-result-in-a-fresh-chat).

*Skills* are instructions your agent loads for a particular job. Use them
to [plan the work and get an independent review](chat-planning.md),
[hand a task to another chat](tutorial/README.md#hand-over-the-four-bin-check)
or [save your place](getting-started.md#when-work-spans-sessions).
The same routine works for an analysis, a codebase or a paper.

Using a different tool? [Set it up by hand](getting-started.md#set-up-another-agent).

<a id="already-use-an-agent"></a>

## Already have a system?

If you already keep notes, use your tool’s memory or have a long
instructions file, try opening a fresh chat. Can it answer these
questions? Can you tell which file it got each answer from?
Already have notes? [Ask for an inventory before moving them](getting-started.md#migrate-an-existing-project).

| What you’d like to know | Where the Workbench puts it |
|---|---|
| Which rules still apply? | `AGENTS.md` keeps your rules, privacy limits and standing permissions in your words, including when they end. |
| Which result did we settle on? | `context/README.md` indexes the state files. A header tells you how current each file is and how far to trust it. |
| Who’s doing what? | The task names its owner and next step. A transfer pauses that work until the switch is recorded. |
| How did we get here? | `logs/` keeps a dated record, newest entry last. |

Claude Code and Codex use the same files. The agent reads the index,
a file’s header and just the section it needs. After a change to the
context, logs or agent instructions, it runs `context-lint`. That can
catch a missing header, an oversized file or an unlisted one.
There are no automatic hooks. An agent can miss a step, and a
perfectly formatted result can still be wrong.

<a id="build-on-it"></a>

### What it costs

- **Keep the same layout**
  - Use the same folder names in each project. Every Markdown file in
    `context/` and `logs/` needs a seven-line header. Keep files with
    other headers outside those folders.
- **Keep your rules in `AGENTS.md`**
  - A *pointer* tells the agent to read `WORKBENCH.md` beside it.
    [Startup stops if a required read fails](standard.md#layout).
  - [Keep personal rules and skills](make-it-yours.md) in your account
    settings, outside the copy of Workbench you installed.
- **Plan for updates**
  - Workbench is in early development (0.x).
    [Upgrade your projects for a new minor version](versioning.md).
    Have collaborators update their tools before you share the new layout.
  - Patches in the same minor are compatible. With permission and
    successful checks, the agent can update the recorded patch in `WORKBENCH.md`.

## What you need

- **macOS or Linux, Git and access to this repository**
  - Check `git --version`. The repository below is public. If access is
    restricted, use your authorized account.
- **Python 3.9.25 or later**
  - For a new setup, choose a maintained Python release.
  - Run `python3 --version`. For Codex, also run `"$SHELL" -lc 'python3 --version'`.
    [Check your login shell](getting-started.md#python-and-login-shells)
    if either check fails or the version is too old.
- **Claude Code, Codex or both**
  - [Choose a trusted folder](getting-started.md#2-before-you-start) whose
    contents you may use with that service. Start each tool you’ll use and sign in.
  - If your agent needs [Python inside the project](tutorial/README.md#prepare-python-inside-the-project),
    prepare it there first. Ask the agent to run `python3 --version`
    in your project. **Every Python check must show 3.9.25 or later.**

## Install

Choose where the agent can run the tools. You’ll decide
[who can read the project files](getting-started.md#set-up-a-project)
separately. [Compare the four combinations](standard.md#layout).

- **Personal installation for your account, with access to your home folder**
  - Run the personal install below. It links the skills and
    [adds a pointer to each tool’s instructions](getting-started.md#step-2-install-the-rules-and-skills).
    Your instructions outside those additions stay in place.
- **Project installation for just this project**
  - [Install inside the project](getting-started.md#install-inside-one-project).
    Workbench starts with project skills only.
    [Check for a personal copy with the same name](getting-started.md#session-and-project-questions)
    if the wrong skill loads.
- **Remote machine or a checkout somewhere else**
  - [Check the remote session](getting-started.md#set-up-the-workbench-on-a-remote-linux-host)
    or [choose the checkout yourself](getting-started.md#custom-setup-from-your-terminal).

### Personal installation

Joining a project? [Check its installation first](getting-started.md#join-an-existing-project).
For a new project, start with the trusted Workbench repository below.

1. Clone the repository to your personal Workbench folder.
   Run this as one command, even if it wraps across several lines.

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
   ```

   If the clone fails, [check the message](getting-started.md#install-messages)
   before running anything in that folder.
   After cloning, [check the copy and choose a release if needed](getting-started.md#choose-a-workbench-release)
   before running the installer.

2. Run the install script on one line with no spaces. Keep the hyphen
   even if the command wraps there.

   ```bash
   ~/.agents/context-workbench/install
   ```

   If install skips a tool you use, start it once and run install again.
   You can leave an unused tool skipped. If installation stops,
   [check the message](getting-started.md#install-messages) before continuing.
   A Codex `AGENTS.override.md` in its settings folder can stop installation
   for both tools.

3. Check the installation. Run this on one line with a single space
   after `install`.

   ```bash
   ~/.agents/context-workbench/install --check
   ```

   **No output and exit status 0** mean the check passed for the tools
   the installer found. [Check the exit status](getting-started.md#step-3-check-the-installation).
   Otherwise [stop and check the message](getting-started.md#install-messages).

4. Choose a folder below. Open a fresh chat there so the new rules load.
   The agent may ask for permission to read the standard or run a script.
   Check the path and the command before approving it.
   [Need help picking a model?](models-and-efforts.md#1-find-your-starting-setting)

### Choose what to do next

- [Try the tutorial](tutorial/README.md#session-0-make-the-folder) in a practice folder.
- [Set up your own project](getting-started.md#set-up-a-project) in a plain folder or a Git repository.
- [Migrate an existing project](getting-started.md#migrate-an-existing-project) if it already has notes, logs or instructions.
- [Join an existing Workbench project](getting-started.md#join-an-existing-project) if someone sent you a copy.
- With a personal installation you can also [keep cross-project decisions at home](getting-started.md#optional-home-context).
  Installation alone creates no project records.

## Use it

In a project you’ve set up, try “Where did we leave off? Show me the
file you used.” You can ask in your own words or name a skill.

| Try asking… | Skill |
|---|---|
| [Choose where to keep the project files](getting-started.md#set-up-a-project), then ask for setup. | `workbench-setup` |
| “Show me a plan and wait.” | `workbench-plan` |
| “You’re the independent reviewer. Check the saved plot and return your findings here.” | `workbench-roles` |
| “Save where we are before I stop.” | `workbench-refresh` |
| “Help me hand just the count check to another chat.” | `workbench-handoff` |
| “Where do my rough notes go?” | `workbench-help` |
| “Check this project’s context files. Leave them as they are.” | `workbench-check` |
| “Move the finished fit into history.” | `workbench-maintain` |

- **Saving your place?**
  - [Save and resume](getting-started.md#when-work-spans-sessions).
    Asking for a plan leaves the work waiting for your go-ahead.
- **Need a second opinion?**
  - [Give a reviewer one assignment](chat-planning.md#example-with-a-fit-plot-and-independent-review).
    You keep the work.
- **Changing who owns a task?**
  - [Try a handoff](tutorial/README.md#hand-over-the-four-bin-check).
    The new owner waits until they can read back the recorded switch.
- **The wrong skill loaded**
  - [Check where it came from](getting-started.md#session-and-project-questions).
    In a project installation, ask for the project’s skill by path.

## Check

- **Did the installation work?**
  - Personal install · Run `~/.agents/context-workbench/install --check`.
  - Project install · From the top of the project, run
    `./.agents/context-workbench/install --project "$(pwd -P)" --check`
    with any original `--within` flags.
  - Expect **no output and exit status 0**. [Troubleshoot install messages](getting-started.md#install-messages).
- **Are the project files in order?**
  - Ask `workbench-check` to check one folder or several. For regular
    checks, [fill your private list and check coverage](getting-started.md#choose-a-private-list-of-known-roots).
  - Running it yourself? [Check one project](scripts.md#two-checks-you-can-run-now)
    or [audit several](scripts.md#context-audit-folder).
- **Is the guidance still right?**
  - Even a file edited today can name the wrong owner. Try “Use
    `workbench-check` to review the content of this project’s context
    files. Show me what needs attention. Leave the files unchanged.”
- **Did you change Codex’s instruction limit?**
  - The installer, lint and audit use 32 KiB in both modes. They don’t read
    your Codex settings. [Pass your limit in bytes](scripts.md#whats-the-size-budget)
    if it differs.
- **Do I need to upgrade a project?**
  - In the Workbench checkout run `./install --version` on its own.
    [Compare both lines with the project’s verified release](versioning.md#2-check-your-project).
  - A file audit can flag a version problem. To record a release,
    [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).

## Update

Update once per *checkout*, the copy that supplies the Workbench scripts.
Already installed and checked the agreed version?
[Compare it with each project](versioning.md#2-check-your-project).
Paused partway through? [Check where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).

1. **Find the copy you use.** Work in `~/.agents/context-workbench` or
   the project’s `.agents/context-workbench`, following any link to the
   actual folder. Check that `git rev-parse --show-toplevel` names that
   copy. Inspect `git branch -vv` and `git remote -v` locally. Stop on any
   unexpected folder, branch or remote. On `testers`?
   [Follow the tester migration](tester-migration.md) instead.
2. **Protect local work.** Check `git status` for an operation in progress.
   Run `git status --porcelain --untracked-files=all`. Expect success
   with no output. Also run `git status --short --ignored`. Inspect
   ignored paths locally. [Save anything you need](#recover-from-local-changes-in-the-installed-copy)
   outside Git before switching. Stop on any error, unfinished operation,
   unsaved work or doubtful path.

### Choose a release

Confirm the owner’s choice, the trusted remote, everyone using this copy
and all affected projects. Record the starting branch or detached state,
`git rev-parse HEAD` result, installation mode and scope privately in the chat.
Keep trials and pins in place. If Git is older than 2.20, stop and check
with the maintainer before fetching tags.

**Moving to v0.5 with the marker (`Context root:`) or Workbench rules
still in `AGENTS.md`?** Do [step 1 of the move](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
before switching. Check access to both files on every required route.
Stop on a conflict or failure.

- **You want to record a release or accept a patch offer**
  - Get the announced *tag* (release name) and full *commit ID* (exact
    revision) from the maintainer. For a patch offer stay in the agreed
    major and minor.
  - With the trusted `origin`, follow only
    [Verify the release on main](tester-migration.md#verify-the-release-on-main).
    Continue only after `Verified` with that tag and commit. Come back here
    with `commit` still set in the same terminal.
- **You want every change on `main`**
  - Include new minors only by agreement. A commit past a tag can support
    ordinary work but can’t verify a release.
  - On `main` tracking the trusted `origin/main`, run
    `git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main`.
    Stop on failure. Run `commit=$(git rev-parse --verify refs/remotes/origin/main)`.
    Stop on failure. Review that commit with the owner.

For either route, continue only on clean, unpinned `main` tracking the
trusted `origin/main`. Check `git merge-base --is-ancestor HEAD "$commit"`.
Only on exit 0, run `git merge --ff-only --no-overwrite-ignore "$commit"`.
Stop if the merge fails. If you’re ahead, detached, on another branch
or in a trial, agree on a separate switch with the owner. Never reset the checkout.

### Confirm the checkout

1. Compare `git rev-parse HEAD` with the full commit ID you selected.
   Repeat the clean status checks above. For v0.5 or later, confirm
   `templates/WORKBENCH.md` is a regular file here before running Workbench code.
2. Run `./install --version` by itself. For a release, `Checkout` must
   be the exact agreed tag. Check the [project upgrade target](versioning.md#1-check-your-workbench)
   separately. Stop on any mismatch. If you see a commit where you
   expected a tag, [check for missing tags](versioning.md#what-else-might-checkout-say).
   An older commit may predate the first tag.

### Preview each project

1. For v0.5 check [path and list restrictions](CHANGELOG.md#optional-home-context)
   even if you skip home setup. Ask your agent to use the selected
   checkout’s `workbench-maintain` to [preview every affected project](scripts.md#preview-an-upgrade)
   **before the first refresh**. Keep the original scope and any custom size limit.
2. For a split, get the owner’s approval for the exact move and verify
   backups before any refresh. Pause if the inputs changed. The project
   installer makes the approved split. With a personal installation,
   [move the project instructions separately](skills/workbench-maintain/SKILL.md#move-to-workbenchmd).
3. Need more room? Review the proposed moves, pointers, backups and sizes
   together. One approval covers the reorganization. Active rules and
   permissions stay in place. If you decline or there’s no safe fit, keep
   the originals and pause. The checkout may already have changed.
   [Check what’s installed and where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).

### Reinstall and check

Repeat the clean checkout checks. For a split, recheck the approved files
against the backup plan. Use the same settings folders. If you changed
the [size limit](scripts.md#whats-the-size-budget), include `--budget-bytes N`
on the install step only. **Stop at the first error.**

- **Personal installation**
  - Run `./install`, then `./install --check`.
- **Project installation**
  - Will the refresh change the instruction pair when either file is
    tracked, replace managed rules or convert the old inline layout?
    [Review the change first](getting-started.md#install-messages).
    Add `--update-rules` only to the approved project install command.
    Leave it off preview and check. Without approval, stop and use a matching copy.
  - For each project, set `project` to its absolute path. Run
    `./install --project "$project"` and `./install --project "$project" --check`
    with the original `--within` flags on both.

Expect **no output and status 0** from each installation check.
Run `./install --version` separately and confirm both lines again.
For a split, [finish the move and check the result](skills/workbench-maintain/SKILL.md#move-to-workbenchmd),
including fresh client checks. Open a fresh session before relying on
the new rules. [Carry your custom size limit into lint and audit](scripts.md#whats-the-size-budget).
[Compare each project with the installed version](versioning.md#2-check-your-project).

If you used the prototype with `claude --plugin-dir`, start plain `claude`
and ask for `workbench-plan` or `workbench-handoff`.

### Recover from local changes in the installed copy

Run these commands **inside the Workbench checkout** you are updating.
Quote paths with spaces when you change folders, for example
`cd "$project/tools/Workbench copy"`. Check that `git rev-parse --show-toplevel`
names the Workbench checkout before going on.

```bash
git status --porcelain --untracked-files=all
git status --short --ignored
git diff
git diff --cached
```

Check untracked and ignored files separately. Save what you need privately
outside the checkout and check the copies.
[Keep personal rules and skills in your settings](make-it-yours.md).
Never stash private material or someone else’s work.

For your own remaining changes you can also keep a local Git backup.
It includes staged, unstaged and untracked files. It skips ignored files.
Run the stash command only if there’s work to save.

```bash
git stash push --include-untracked -m "Save local Workbench changes"
```

Stop on failure. Check `git stash list` for your new entry. Ask the owner
about local commits. A stash won’t move them. Resume only after you’ve
protected ignored files and this command succeeds silently.

```bash
git status --porcelain --untracked-files=all
```

## Uninstall

Your checkout, saved context, private list and list setting stay in place.
[If the installer reports an edited instruction block, stop and preserve the file](getting-started.md#install-messages).

- **One project**
  - In the selected Workbench checkout, set `project` to the project’s
    absolute path. Run `./install --project "$project" --uninstall`
    with the original scope flags.
  - Removal clears the project’s personal skill selection, generated
    skill links, source link if present and Git placement record.
    It removes a pair created only by the installer if it’s untracked
    and unchanged. Tracked or initialized instructions stay, including
    placement in a plain workspace.
  - Claude imports and Git ignore rules stay too. Check whether `@AGENTS.md`
    still has a file to read. [Review any further removal with the project owner](scripts.md#project-wiring).
- **Personal installation**
  - If you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, set them as you did
    at installation. Run `~/.agents/context-workbench/install --uninstall`.
  - It removes the skill links and personal pointer blocks it added,
    and an instruction file if nothing remains in it. Before removing
    the checkout yourself, check whether another project still uses it.

## References

- [Rules and file layout](standard.md) · [Commands and exit codes](scripts.md)
- [Personal rules and skills](make-it-yours.md) · [Models and efforts](models-and-efforts.md)
- [Release notes and upgrade steps](CHANGELOG.md) · [How to contribute](CONTRIBUTING.md) · [Preview the guides](CONTRIBUTING.md#preview-the-guides)

## License

[BSD 3-Clause](LICENSE)
