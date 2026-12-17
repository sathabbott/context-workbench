# <img src="website/mark.svg" width="32" height="32" align="absmiddle" alt=""> Context Workbench

Agentic tools made easy. With Context Workbench, your coding *agent*
(a tool like Claude Code or Codex that reads and edits your files)
organizes your project’s knowledge as it works. It saves your rules,
decisions and results as plain text you can read and correct.

An index helps it find what each task needs and avoid *context bloat*,
when too much information buries what matters. Skills for planning,
review and handoffs are built in, so you can get on with your project.

- **New to coding agents?**
  - [Read the tutorial](tutorial/README.md) without installing anything
    or [walk through your first project](getting-started.md).
- **Already use an agent?**
  - [Compare with your setup](#already-have-a-system) or
    [go straight to the commands](#what-you-need).
- **Someone sent you a project?**
  - [Join the project](getting-started.md#join-an-existing-project)
    and check what came with it.

[Daily use](#use-it) · [Check](#check) · [Update](#update) · [Uninstall](#uninstall)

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

Now open a **new chat** in that folder.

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
We’ve tested Claude Code and Codex. In a Kilo CLI trial, the saved files
passed the checks for tutorial Sessions 1 and 2. Sessions 3–5 remain
unverified for Kilo.

<a id="already-use-an-agent"></a>

## Already have a system?

If you already keep notes, use your tool’s memory or have a long
instructions file, try opening a fresh chat. Can it answer these
questions? Can you tell which file it got each answer from?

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

### What it costs

- Use the same folder names in each project. Every Markdown file in
  `context/` and `logs/` needs a seven-line header. Keep files with
  other headers outside those folders.
- **Your rules stay in `AGENTS.md`.** The agent follows a short pointer
  to `WORKBENCH.md` next to it. The project instructions tell the agent
  which installation to use. With a personal installation it also reads
  one shared file in the personal checkout. With a project installation
  it skips the home pointer. If a required read fails, the agent stops. Have collaborators
  [update their tools](versioning.md) before sharing the new layout.
- The Workbench is still in early development (0.x). A new minor version
  asks you to [upgrade your projects](versioning.md). Patches in the
  same minor are compatible. After successful checks an agent can
  update the verified patch on the first line of `WORKBENCH.md`.

### Build on it

- [Keep your own rules and skills](make-it-yours.md) alongside the
  Workbench’s, outside its checkout. That’s how the maintainer uses it.
- [Ask for an inventory](getting-started.md#migrate-an-existing-project)
  before moving existing notes. You can [keep private files outside
  a repository context root](standard.md#layout).

## What you need

- **macOS or Linux, Git and access to this repository**
  - If access is restricted, use your own authorized GitHub account.
- **Python 3.9.25 or later**
  - For a new setup, choose a maintained Python release.
  - Run `python3 --version`. For Codex, also run `"$SHELL" -lc 'python3 --version'`.
    [Check your login shell](getting-started.md#python-and-login-shells) if they disagree.
- **Claude Code, Codex or both**
  - Sign in and start each tool once. If your agent needs
    [Python inside the project](tutorial/README.md#prepare-python-inside-the-project),
    prepare it there first. Ask the agent to run `python3 --version`
    in your project. **Every Python check must show 3.9.25 or later.**

## Install

Choose a personal installation for your account or a project installation
for one project. Either can serve a private workspace context root or a
shared repository context root. [Compare the four combinations](standard.md#layout).

- **Several projects, with access to your home folder**
  - Run the personal install below. It links the skills and
    [adds a pointer to each tool’s instructions](getting-started.md#step-2-install-the-rules-and-skills).
    Your instructions outside those additions stay in place.
- **Just this project**
  - [Install inside the project](getting-started.md#install-inside-one-project).
    Workbench starts with project skills only.
    [Check for a personal copy with the same name](getting-started.md#session-and-project-questions)
    if the wrong skill loads.
- **Remote machine or a checkout somewhere else**
  - [Check the remote session](getting-started.md#set-up-the-workbench-on-a-remote-linux-host)
    or [choose the checkout yourself](getting-started.md#custom-setup-from-your-terminal).

### Personal installation

1. Clone the repository to your personal Workbench folder.
   Run this as one command, even if it wraps across several lines.

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
   ```

   If the clone fails, [check the message](getting-started.md#install-messages)
   before running anything in that folder.

2. Run the install script on one line with no spaces. Keep the hyphen
   even if the command wraps there.

   ```bash
   ~/.agents/context-workbench/install
   ```

   If install skips a tool you use, start it once and run install again.
   You can leave an unused tool skipped. See [Install messages](getting-started.md#install-messages)
   for help with errors.

3. Check the installation. Run this on one line with a single space
   after `install`.

   ```bash
   ~/.agents/context-workbench/install --check
   ```

   **No output and exit status 0** mean the check passed for the tools
   the installer found. [How to check the exit status](getting-started.md#step-3-check-the-installation)

4. Open a fresh chat in the project folder so the new rules load.
   The agent may ask for permission to read the standard or run a script.
   Check the path and the command before approving it.
   [Need help picking a model?](models-and-efforts.md#1-find-your-starting-setting)

### Choose what to do next

- With a personal installation, [keep cross-project decisions at home](getting-started.md#optional-home-context) or skip this option. Installation alone creates no context root.

- [Try the tutorial](tutorial/README.md#session-0-make-the-folder) in a practice folder.
- [Set up a new project](getting-started.md#set-up-a-project) in a workspace context root or repository context root.
- [Migrate an existing project](getting-started.md#migrate-an-existing-project) if it already has notes, logs or instructions.

## Use it

Ask in your own words, or name the skill. With a personal installation,
try either of these in a new, empty project folder.

- **Claude Code**
  - `/workbench-setup Set up context files in this folder.`
- **Codex**
  - `$workbench-setup Set up context files in this folder.`

Using a project installation? [Check which skill the agent opened](getting-started.md#session-and-project-questions)
if you have a personal copy with the same name.

| Try asking… | Skill |
|---|---|
| “Set up a workspace context root in this folder.” | `workbench-setup` |
| “Show me a plan and wait.” | `workbench-plan` |
| “You’re the independent reviewer. Check the saved plot and return your findings here.” | `workbench-roles` |
| “Save where we are before I stop.” | `workbench-refresh` |
| “Help me hand just the count check to another chat.” | `workbench-handoff` |
| “Where do my rough notes go?” | `workbench-help` |
| “Check this project’s context files. Leave them as they are.” | `workbench-check` |
| “Move the finished fit into history.” | `workbench-maintain` |

- **You’re still doing the work**
  - [Save and pick up in a fresh chat](getting-started.md#when-work-spans-sessions).
  - Ask what’s ready for a read-only answer. Asking the agent to
    [prepare work to run while you’re away](getting-started.md#when-work-spans-sessions)
    saves a plan where safe. You still decide when to start.
- **You want another chat to do one step**
  - [Tell that chat which step to start](standard.md#state-logs-and-tasks).
    Only that step gets your go-ahead.
  - For a second opinion, [give the reviewer an assignment](chat-planning.md#example-with-a-fit-plot-and-independent-review).
    The reviewer can return findings without taking over the work.
- **Someone else is taking over**
  - [Try a handoff](tutorial/README.md#hand-over-the-four-bin-check).
    The old owner pauses. The recipient checks the saved work and
    acknowledges it. The *publisher*, the person or chat updating the
    task record, verifies the evidence and records the switch. The
    recipient reads that change back before starting.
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
  - Ask `workbench-check` to check one folder or several. To check all
    your projects, [choose a private list](getting-started.md#choose-a-private-list-of-known-roots).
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

## Update

1. **Find the Workbench checkout.** This is the copy that supplies the
   scripts, normally `~/.agents/context-workbench` or the project’s
   `.agents/context-workbench`. Work in that folder.
    - On the `testers` branch? [Switch to `main` and update Workbench](tester-migration.md)
      instead of continuing below.
2. **Check for local work.** Run `git status --porcelain --untracked-files=all`.
   Continue only if it succeeds and prints nothing. Otherwise
   [inspect and save your changes](#recover-from-local-changes-in-the-installed-copy).
3. **Update once per checkout.** Before switching, check the trusted
   remote and note the branch or detached state, commit, installation
   mode and scope in the chat. If the release splits project instructions,
   start [Move to WORKBENCH.md](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
   before switching. Leave trials and pins in place. Stop
   at any failure. Repeat step 2 before installing.
   - **Updating to the latest `main`**
     - Run `git pull --ff-only` on `main` only when you want all changes,
       including any new minor.
   - **Accepting a patch offer or updating to a specific release**
     - The agent confirms the installation, affected projects and agreed
       release with the owner. For example, for v0.5.2 on a trusted
       `origin`, fetch with `git fetch origin tag v0.5.2`. Check the
       annotated tag and commit against the announcement. Confirm the
       agreed version and, for a patch offer, the same major and minor.
       Use `git merge --ff-only refs/tags/v0.5.2`. Verify the exact
       commit before installing. Stop on a mismatch.
4. **Check that the instructions will fit.**
   - Before changing any project, ask your agent to use the selected
     checkout’s `workbench-maintain` to [preview the upgrade](scripts.md#preview-an-upgrade)
     for every affected project. Do this before the first installer
     refresh. For a split, finish the move procedure's exact plan and
     backup checks before refreshing. The approved project refresh
     performs the split. Personal refresh updates only personal wiring.
   - If you need more room, review the proposed moves, pointers,
     backup and sizes together. One approval covers the reorganization.
     Your active rules and permissions stay in place. If you decline
     or there’s no safe fit, pause the upgrade and keep the originals.
     The checkout may already have changed. Ask your agent to
     [report what’s installed and where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).
5. **Run the installer and its check.**
   - Use the same settings folders as before. If you changed the
     [size limit](scripts.md#whats-the-size-budget), include
     `--budget-bytes N` on the install step. Stop at the first error.
   - **Personal installation**
     - Run `./install`, then `./install --check`.
   - **Project installation**
     - For each project using this checkout, set `project` to that project’s
       absolute path. Run `./install --project "$project"` and
       `./install --project "$project" --check` with the original `--within`
       flags on both. If tracked rules will change, [review the change](getting-started.md#install-messages)
       first. Add `--update-rules` only to the approved install command.
       Otherwise use a matching checkout.
6. **Open a fresh session.** The installer refreshes the rules Codex reads.
   If you changed Codex’s instruction limit, [pass that limit to lint
   and audit](scripts.md#whats-the-size-budget) before checking your projects.
   [Check whether each project needs an upgrade](versioning.md).
   If `./install --version` in the Workbench checkout shows a commit
   where you expected a tag, [check for missing tags](versioning.md#what-else-might-checkout-say).
   An older commit may predate the first tag.

If you used the prototype with `claude --plugin-dir`, start plain `claude`
and ask for `workbench-plan` or `workbench-handoff`.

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

Your checkout, project files and private list of projects stay in
place. The Workbench also keeps your choice of where to put the list.

- **One project**
  - In the selected Workbench checkout, set `project` to the project’s
    absolute path. Run `./install --project "$project" --uninstall`
    with the original scope flags.
  - This removes the local setup and your personal skill selection
    for that project. Tracked or initialized projects keep both instruction
    files, including the placement record in a workspace context root.
    [Review the change with your collaborators](scripts.md#project-wiring)
    before removing them.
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
