# Setup details

For a new folder on your own machine, follow [Set up](setup.md).
Already working here? [Use it](use-it.md#what-to-ask).

<a id="getting-started-with-context-workbench"></a>
<a id="7-where-to-go-next"></a>
<a id="choose-what-to-do-next"></a>

- **Existing project**
  - [Join a project](#join-an-existing-project) · [Move existing records](#migrate-an-existing-project) · [Set up a shared repository](#set-up-a-project)
- **Different installation**
  - [One project](#install-inside-one-project) · [Remote Linux](#set-up-the-workbench-on-a-remote-linux-host) · [Custom path](#custom-setup-from-your-terminal)
- **Trouble with setup**
  - [Messages and fixes](#6-when-something-goes-wrong) · [Check your version](versioning.md)

<a id="1-what-the-tools-are-and-what-the-workbench-adds"></a>

## What’s in a project?

Claude Code and Codex are coding *agents*. In a *chat*, you can ask
an agent to read files, run commands and make edits within your permissions.
A *skill* gives it instructions for one job. You can ask in plain language.

Open the *context root*, the folder containing `context/README.md`.
The agent uses that index to find a task, reads the file header and
opens the relevant section. Both tools can use the same project files.

| What you need | Where to look |
|---|---|
| Project rules, privacy and permissions | `AGENTS.md`. Claude Code imports it through `CLAUDE.md`. |
| Startup checks and project version | `WORKBENCH.md`, linked from `AGENTS.md` |
| Decisions, owner and next step | The task’s *state file* listed in `context/README.md` |
| Past work | `logs/`, newest entry last |

Workbench uses [fixed folder names and seven-line headers](standard.md#layout).
After edits, the agent runs `context-lint` to check the structure.
An agent can miss a step. Check important results against the files.
Keep [personal settings](make-it-yours.md) outside the Workbench checkout.

<a id="2-before-you-start"></a>

## Before you start

[Joining a project](#join-an-existing-project)? Check which installation
it uses first. [Remote session](#set-up-the-workbench-on-a-remote-linux-host)?
Check the agent’s machine too.

1. **Open a trusted folder on macOS or Linux.**
   - For practice, create an empty folder outside Git.
     Confirm the full path and that you may use its files with the service.
   - Check `git --version` and access to this repository on GitHub.
2. **Start each agent you plan to use and sign in.**
   - [Claude Code](https://code.claude.com/docs/en/quickstart) ·
     [Codex in a terminal](https://learn.chatgpt.com/docs/codex/cli) ·
     [Desktop](https://learn.chatgpt.com/docs/quickstart)
   - In a terminal in that folder, run `claude` or `codex`.
     In an app, open the folder. The personal installer looks for
     the tools’ settings folders.
3. **Check for Python 3.9.25 or later.**
   - Run `python3 --version` in the terminal. For Codex also run
     `"$SHELL" -lc 'python3 --version'` to check the *login shell*,
     which reads its own startup files.
   - Ask each agent to run `python3 --version` in the folder.
     If needed, [prepare Python inside the project](#prepare-python-inside-the-project).
   - [Fix any failed or older check](#python-and-login-shells).
     On a Mac, 3.9.6 is too old. For new setups choose a maintained
     Python. [3.9.25](https://www.python.org/downloads/release/python-3925/)
     still works, but 3.9 no longer gets security fixes.

<a id="3-install-step-by-step"></a>
<a id="step-1-clone-the-workbench"></a>

## Personal installation

[Clone, verify and install](setup.md#1-install-once-per-account) once
per account. The *checkout* is the copy that supplies Workbench scripts
and skills. Projects that select a project installation use their own copy.

<a id="step-2-install-the-rules-and-skills"></a>

### What the installer changes

| Tool | Instruction file | Skill links |
|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills/` |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills/` |

Use absolute paths for custom settings. `CLAUDE_CONFIG_DIR` changes
both Claude locations. `CODEX_HOME` changes the Codex instruction folder
only. Keep personal instructions outside the marked blocks.

If you enabled home, check the [backup and update](scripts.md#updating-home)
before reinstalling. Installation never turns home on.

<a id="step-3-check-the-installation"></a>

### Check the installation

The installer lists changes. If it skipped a tool you need, start that
tool and repeat installation. [Resolve any error](#install-messages)
before continuing. A Codex `AGENTS.override.md` can stop both tools.

Run `~/.agents/context-workbench/install --check`. Expect no output
and status 0. In Bash or Zsh, check with `echo $?` immediately.
The result covers only the tools the installer found.

<a id="step-4-start-a-fresh-local-session"></a>

### Open a new chat

Open the trusted project folder again so the rules load.

<details>
<summary>Check what your agent can see</summary>

> **You** · Which Workbench skills can you use here?

Look for `workbench-setup`, `workbench-plan` and `workbench-help`.
With multiple copies, [check which file opened](#session-and-project-questions).

</details>

<a id="4-your-first-project"></a>

## Your first project

Installation connects the tools. Setup creates the project files.
Either installation supports a [private workspace or shared repository](standard.md#layout).

### Join an existing project

In a trusted clone, open `AGENTS.md`. Follow its pointer to
`WORKBENCH.md` and find the `Context root:` line. Only for an older
layout with neither a pointer nor a separate file, check line one
of `AGENTS.md`. Look for `context/README.md`. A clone includes only
tracked files. Stop on missing or conflicting instructions or index.

1. **Use the installation named in `standard:`.**
   - **`.agents/context-workbench/standard.md`**
     - [Connect this clone](#install-inside-one-project) to the project
       installation, even if you have a personal copy. A new clone lacks
       *placement*, the private record of paths and parent rules. If
       connected, verify placement and read the named rules first.
   - **`~/.agents/context-workbench/standard.md`**
     - Use the personal installation. [Install it](setup.md#1-install-once-per-account)
       if absent.
   - **Selected tools confirmed absent**
     - Ask for setup help. Independent work can continue under available
       rules, holds and known incompatibilities. A denial or broken link
       doesn’t prove absence.

   <a id="compare-the-selected-installation"></a>
   **Compare the selected installation.** Confirm the checkout has a
   regular `templates/WORKBENCH.md`. Follow startup checks including task
   ownership and holds. Have the agent run the selected installer by
   absolute path with `--version` alone. For a manual check, use
   `./install --version` in that checkout. [Check all three lines](versioning.md#2-check-your-project).
   Older installed minor? Stop project work. Keep the marker and
   [update with the owner](versioning.md#update). [Check the installation](versioning.md#check)
   in its original mode. Stop on failed checks.
2. **Check the saved work.** <a id="check-the-saved-work"></a>
   Open a new chat at the top of the clone on the branch or worktree
   holding your task.

   > **You** · What’s finished and what’s next? Show me the files you
   > used. Leave them unchanged.

3. **Check the answer.** Follow `context/README.md` to the task’s state
   file. Missing task? Ask the owner. [Wrong answer?](#session-and-project-questions)

[Start working](use-it.md#what-to-ask). Skip new root setup.

### Set up a project

Have the successful `context-init` output for this new root?
Start at step 3. Existing notes or instructions? [Plan the move](#migrate-an-existing-project) first.

1. **Choose a folder.**
   - **Private workspace**
     - Use a plain folder outside Git, for example `mkdir ~/my-analysis`.
       Check any existing folder first. You can put repositories inside it.
       Stay outside an enclosing workspace’s `context/`, `logs/` and
       `notes/`. Its rules still apply.
   - **Shared Git repository**
     - Use the top of the checkout. To start one, confirm the empty
       folder is outside Git, then run `git init`. Everyone who can read
       the repository can read committed records.
   - **Privacy**
     - Keep raw data in approved storage. Share only files permitted
       with the service. Personal setup normally registers the full
       path on a [private list](#choose-a-private-list-of-known-roots).
       Change that choice before setup. Project registration defaults to off.
2. **Open a new chat there.** For a [private folder](setup.md#2-open-the-folder-in-a-new-chat)
   use the workspace prompt. For a repository you want to share, ask

   > **You** · Use this Git repository as the context root.
   > Set up project files I can share with collaborators.

   Confirm the folder, type of root, [commands and paths](#session-and-project-questions).
   If existing records turn up, plan a migration. Keep `context root:`,
   `created:` and `to do:` from successful setup. Check registration
   separately under `known roots:`.
3. **Review the instructions.** Tell the agent the project’s purpose,
   rules and privacy limits for `AGENTS.md`. Read *Workbench version*
   in `WORKBENCH.md`. Approve the [first verified version](versioning.md#2-check-your-project)
   separately from future automatic patch updates. You can ask for
   proposals only. File limits and project review still apply.
4. **Verify the result.**
   - Look for `AGENTS.md`, `WORKBENCH.md`, `CLAUDE.md`, `context/README.md`
     and `logs/`, plus `notes/` in a private workspace.
   - Use `Fresh setup:` only if this successful setup created both
     instruction files and the target still matches. Otherwise
     [check upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do).
   - Ask the agent to [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).
     Installation check and whole-project lint should finish silently
     with status 0. Stop on failure.
   - On line one of `WORKBENCH.md`, compare the verified version with
     the exact `Checkout` release. A trial can’t verify a release.
     If blank, ask what’s missing. The installation owner may need to
     confirm the release. The project owner approves the first entry.
     Restart verification after a wait.

### Migrate an existing project

Agree on which folders and records the agent may read. Keep private notes
closed. Plan the move before installing inside the project.

> **You** · List the existing records and instructions we agreed to check.
> Show me where each would go. Wait before changing files.

- **Before moving**
  - Keep private material outside Git. Keep current rules and
    permissions in `AGENTS.md`. Approve the moves and [registration choice](#choose-a-private-list-of-known-roots).
- **After moving**
  - Check links, the session log and registration. Ask the agent to
    [finish any upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do).
    Keep the old version in `WORKBENCH.md` until verification succeeds.

<a id="5-the-daily-routine"></a>

## When work spans sessions

<details>
<summary>Command restrictions? Mention them in your first message.</summary>

Give the full folder path with links resolved, any shell limits and the
path to any required Git wrapper. The agent checks the saved assignment,
owner and holds before checking the version.

</details>

If a required check is denied, stop the work that needs it.
Don’t try another route.

1. **Open the project where you saved the task.**
   - Check the folder and branch. Ask where you left off on that task.
     Compare the reply with the state file listed in `context/README.md`.
2. **Record decisions as you go.**
   - Check the changed file and lint result. Review unrelated findings separately.
3. **Before closing the chat, ask it to update the state and log.**
   - Look for a next step or completion. Use the pickup prompt from
     `workbench-refresh` in a fresh chat. Another owner or pending transfer?
     [Check the handoff](standard.md#transfer-a-task) before continuing.

<a id="pick-up-a-checked-result-in-a-fresh-chat"></a>

[Follow an example across two days](use-it.md)

### Optional planning and work across chats

- **Draft or readiness question**
  - The agent should leave files alone. If it starts early, stop it and
    check what ran or changed.
- **Prepare a step to run while you’re away**
  - This saves a plan where safe. Check what’s ready, what needs a
    decision and who can help. Nothing should start yet.
- **Start a saved step**
  - Check the owner, outputs and stopping point. For `Owner: unassigned`,
    send the start sentence to one chat. That approves only that step.

[Practice with the Friday talk example](tutorial/README.md)

### Who can pass on your decisions?

An identifiable chat can carry your words to another. That alone doesn’t
transfer the task. [Choose who can relay decisions](make-it-yours.md#who-can-carry-your-decision).

<a id="6-when-something-goes-wrong"></a>

## When something goes wrong

[Install messages](#install-messages) · [Python](#python-and-login-shells) · [Wrong project or skill](#session-and-project-questions) · [Home setup](#personal-home-setup-stopped)

### Install messages

- **The instructions would go over the budget**
  - If you changed Codex’s [size limit](scripts.md#whats-the-size-budget),
    pass `--budget-bytes N` with your limit in bytes on a writing install,
    upgrade preview, lint and audit. Leave it off `--check` and `--version`.
  - Before refreshing, ask `workbench-maintain` to [check each step](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade).
    In a project preview, `Refresh` determines whether the proposed
    instructions fit. Check the automatic instruction chain, separate
    `WORKBENCH.md` and any changing personal Codex file separately.
    Review moves together. Keep rules and permissions in place.
- **A project install or check failed**
  - Check the message, selected checkout and placement. For a partial
    write, compare with the approved plan and backups first.
  - **Rules or layout differ?**
    - Stop before retrying. [Joining](#join-an-existing-project)? Use a
      matching checkout. For inline rules, [check recovery](upgrade-v0.6.md#v050-recovery).
      Keep `--update-rules` off checks and previews.
  - **First install stopped before saving placement?**
    - If only links and ignore rules changed, check that they match the
      approved preview. Keep your original files.
    - If only one of `AGENTS.md` and `WORKBENCH.md` changed, stop.
      Back up both files if present. Have the owner restore the originals
      and set aside any newly created file. Preserve edits and the index.
    - With the original files or a complete pair, [repeat the install](#install-inside-one-project)
      using the same checkout and `--standalone` or `--parent-rules` choice.
      Leave that choice off the check. Keep the approved `--within` options.
  - **Placement already saved?**
    - Did a branch change remove `AGENTS.md`, `WORKBENCH.md` or the
      ignore rules? Keep private settings out of Git. Preserve edits
      and return to the branch with those files and rules, or ask the
      owner to restore them from a backup.
    - Set `project` to the physical project path. Once fixed, run
      `./install --project "$project"` then `./install --project "$project" --check`
      in the selected checkout. Keep the original `--within` options on both.
      Expect a silent check and status 0.
- **Git says the clone folder already exists**
  - Keep it intact. For personal setup use `src="$HOME/.agents/context-workbench"`.
    For a project use the `src` you chose. Check the physical location
    with the owner. Stop on a broken or unexpected link.
  - Check the top folder, trusted remote, [chosen commit](#choose-a-workbench-release)
    and local work. Stop at the first error or mismatch.

    ```bash
    git -C "$src" rev-parse --show-toplevel
    git -C "$src" remote get-url origin
    git -C "$src" rev-parse HEAD
    git -C "$src" status --porcelain --untracked-files=all
    git -C "$src" status --short --ignored
    ```

  - The first status check should be silent. Inspect ignored files in
    the second. [Save local work](versioning.md#recover-from-local-changes-in-the-installed-copy)
    before switching. For an older installation use [Update](versioning.md#update).
    For an unused matching copy resume your install step. Unsure who
    owns it? Ask before moving it.
- **Git can’t access the repository**
  - Check the address, network and any required account access. Retry
    the clone only when the destination is free.
- **`skipped Claude Code` or `skipped Codex`**
  - Start the missing tool once if you use it. Rerun install and check.
- **A personal `AGENTS.override.md` exists**
  - When the installer detects Codex, even an empty override stops setup
    for both tools. [Preserve your rules](make-it-yours.md) and review the
    file with its owner before moving it aside. Then [install](setup.md#1-install-once-per-account)
    and [check](#step-3-check-the-installation) again.
- **Unrecognized or edited personal block**
  - Stop and back up the whole file. [Identify the block and recover it](scripts.md#check-or-remove-a-personal-installation)
    before retrying.
- **A personal instruction file is a symbolic link**
  - Even a check can stop here. Confirm the link’s destination with its
    owner before changing anything.
- **Another personal setup error starting with `install:`**
  - Read the message. Changes printed before the stop took effect. Check
    them before retrying. If neither settings folder exists, start the
    tool you plan to use. For a skill name conflict, move or rename your
    own skill first. Once resolved, rerun the same install and check.
- **`nothing to do: already installed`**
  - No changes were needed. Check the installation.
- **`env: invalid option -- 'S'`**
  - On systems without `env -S`, put `python3 -IB` before the same
    script and arguments, for example `python3 -IB ~/.agents/context-workbench/install --check`.
    Keep project paths and scope for a project installation.
  - `context-audit` launches other scripts directly. If they fail, report
    the audit as unavailable and ask your site for a supported environment.

### Python and login shells

Run the [Python checks](#2-before-you-start) first.

- **The terminal check fails**
  - Install or select a newer Python. On a Mac, try python.org or Homebrew.
- **The terminal passes but the login shell or agent uses another Python**
  - Check `echo "$SHELL"` and where you set `PATH`. If setup lives only in
    `~/.zshrc` or `~/.bashrc`, check your login profile before editing.
    Zsh usually reads `~/.zprofile`. Bash reads the first available file
    among `~/.bash_profile`, `~/.bash_login` and `~/.profile`.
  - For site-managed Python or conda use the site’s startup instructions.
    Avoid initializing twice. For an app check the environment that launches it.

Repeat the checks in a new terminal. Ask a fresh agent session to run
`python3 --version` again. Still seeing an older version? Ask whoever
shared Workbench with you.

### Session and project questions

If a required check is denied, stop dependent work. Don’t try another route.

- **The agent doesn’t seem to know the project**
  - Check that it opened the folder and branch containing your work.
    Ask it to find `context/README.md` and follow the index to the
    state file for your task.
  - [Check your installation](versioning.md#check). In a project installation,
    run the check from the project folder with any original `--within` flags.
- **Something in the project looks wrong or out of date**
  - **Files and links** · “Use `workbench-check` to check this project’s context files.”
  - **Installation** · “Check the Workbench installation for this project too.”
  - **Decisions** · “Review the content of this project’s context files. Which instructions or decisions look out of date?”
  - Ask for a report first. Choose repairs after reading it.
- **The agent skips the skill you expected**
  - For example, you have a spectrum and want a draft fit plan.
  - **With a project installation**
    - A personal copy can have the same name. For example, Claude
      Code’s [slash command can select your personal skill](https://code.claude.com/docs/en/skills#resolve-skills-that-share-a-name)
      even in a project installation.
    - Ask for the project file by path. Check the file the tool
      actually opened.

      > **You** · Read `.agents/context-workbench/skills/workbench-plan/SKILL.md`
      > here. Draft a plan to fit the spectrum and wait.

    - If the tool refuses the read, stop that step and any steps
      that need it. Check which project setup the owner intended.
  - **With a personal installation**
    - Try `/workbench-plan Draft a plan to check the fit. Show me the draft and wait.`
      in Claude Code or
      `$workbench-plan Draft a plan to check the fit. Show me the draft and wait.`
      in Codex.
- **Your tool asks permission to run a script or read a file**
  - Check the exact command or path and what it will do. For example, a setup command
    should run your selected checkout's `bin/context-init` on the folder
    you chose. If the path or command is unclear, ask your agent to show it
    before approving. Approve the specific action you intend.
- **Claude Code asks "Allow external CLAUDE.md file imports?"**
  - If you see this when starting a session inside a repository in your workspace, check that the
    path shown is your workspace's `AGENTS.md` before you allow the import.
    For workspace work, start sessions in the workspace folder itself.
- **Codex ignores the rules**
  - A nonempty global `AGENTS.override.md` takes precedence over `AGENTS.md`.
    If Codex is detected, the personal installer stops even for an empty
    override. [Preserve your rules and check installation](#install-messages).
    For a project override, [review project rules](scripts.md#project-wiring)
    with the owner.
- **A Workbench script says `needs Python 3.9.25 or later`**
  - If you see this when your agent runs the script, compare the Python
    versions in the agent session and your terminal. Follow
    [Python and login shells](#python-and-login-shells).
- **Not sure where something belongs, or how something works?**
  - Ask “Where should this go?” or “How does the Workbench work?”
    The `workbench-help` skill answers from the standard.
- **Still stuck?**
  - [Questions & Help](https://github.com/sathabbott/context-workbench/discussions/categories/questions-help)
    is public. Ask there with a small example using made-up paths.
    Leave out private data and project details.
  - For private help, ask whoever shared the Workbench with you.

### Personal home setup stopped

You can open `~/.agents/context-workbench/getting-started.md` directly
even when discovery fails. Preserve the files. Never create an empty
index to hide a missing one.

- **Setup stopped before activation**
  - A pristine `context/README.md.new` with the expected home instructions
    in order can indicate incomplete setup. The staged index alone is
    ambiguous. Don’t rerun ordinary setup to repair it.
  - Only the original checked setup or your confirmation of the exact
    retained files permits completion. Check every remaining write against
    [the publication order](scripts.md#home-checks). If uncertain, preserve
    and review the files before starting over.
- **Active, verification pending**
  - A valid `context/README.md` activates home. Keep it and restart
    verification. Without fresh setup evidence for this target, complete
    the applicable upgrade checklist first. Missing `verified` alone proves nothing.
- **Damaged or ambiguous**
  - Stop for missing instructions, an invalid marker, competing indexes
    or a lost active index, even before first verification. Restore from
    a confirmed copy with the owner. Preserve edits and restrictions.
    Recheck discovery, bounded lint, affected placements and client startup.
- **Retiring home**
  - Before reverting to older tools, review restrictions, preserve records
    privately and remove only approved additions and matching registration.
    Recheck children. Uninstalling alone leaves the context root in place.

## Other ways to install

### Choose a Workbench release

- **Check the copy you just cloned**
  - Open a terminal in the Workbench folder. Check that
    `git rev-parse --show-toplevel` names that folder and
    `git remote get-url origin` names the trusted repository. Read the
    full *commit ID* (the exact revision) with `git rev-parse HEAD`.
    For v0.5 or later confirm `templates/WORKBENCH.md` is a regular file.
    Stop on any failure or unexpected result.
  - For a new project you can use the trusted default branch, `main`.
    Return to your install step. A commit past a release can support
    ordinary work but can’t verify a release.
- **You need a particular release**
  - Use the release agreed with the project owner. A *tag* names it.
    Reuse the installation owner’s confirmation of the tag and commit
    here, or [verify the release on main](tester-migration.md#verify-the-release-on-main).
    Stop on any missing or conflicting evidence. Keep that terminal open.
    Already at that commit? Return to setup.
  - To select it in a **new, unused clone** with Git 2.23 or later,
    [check for local work](versioning.md#update) first. Stop on changes.
    Run `git switch --detach --no-overwrite-ignore "$commit"`. Stop on
    failure. Confirm `git rev-parse HEAD` matches, repeat the clean status
    and template checks. This leaves the checkout detached at that release.
    Record any instruction to keep it there.
- **Already in use or a check failed?**
  - Preserve the copy and [check with the owner](#install-messages).
    Don’t switch an existing installation here.

Return to the original terminal and folder. Keep the paths and scope
you set there. Before recording a release, check `Checkout` with
`./install --version` by itself in the selected Workbench checkout.

### Install inside one project

This keeps setup inside one project and connects both tools. The
installer adds rules to `WORKBENCH.md`, a pointer to `AGENTS.md` and
an `@AGENTS.md` import in `CLAUDE.md`. It links skills under
`.agents/skills/` and `.claude/skills/`. In Git it can also edit
`.gitignore`. Review the proposed changes and the result. Keep the
Workbench checkout, skill links and private settings out of commits.

- **Joining a project with a Workbench index?**
  - [Read the instructions first](#join-an-existing-project). Agree on
    a matching release. Use steps 1–4 only. Don’t convert instructions
    or run `context-init` here.
- **Starting a new root?**
  - [Choose a private folder or shared repository](#set-up-a-project).
    For a new repository run `git init` at the chosen top level before
    setup. Follow all six steps.
- **Already installed here?**
  - [Check that installation](versioning.md#check). To change versions
    [use Update](versioning.md#update).

Workbench procedures start with project skills only. If a personal skill
has the same name, [check which copy loaded](#session-and-project-questions).

1. **Start in the project’s terminal.**
   - **Practice folder or new private workspace**
     - In a fresh plain folder, run `git rev-parse --show-toplevel`.
       Expect “not a git repository”. If you get a path, choose a folder
       outside that checkout. For other failures, stop and check Git access.
   - **Git project**
     - Start at the top of the checkout. A *linked worktree* is another
       working folder for the same repository. In a permitted terminal,
       `git rev-parse --absolute-git-dir` and
       `git rev-parse --path-format=absolute --git-common-dir` identify
       its own Git directory and the shared one.
       [Check access to both](scripts.md#project-wiring). Stop if a
       command fails or a needed directory is outside your access.
     - Repeat only approved extra `--within DIR` options on project install,
       check and each context script, even in a new shell. For scripts
       keep `--within "$project"` too. Run `--version` alone.
   - **Existing notes or instructions**
     - [Agree on a migration](#migrate-an-existing-project) before writing.
       Keep any existing Workbench root.
   - **Remote session**
     - [Check access on that machine](#set-up-the-workbench-on-a-remote-linux-host) first.
2. **Choose the parent rules.** Workbench saves *placement* for this copy,
   including the physical project path, checkout and choice of parent rules.
   Look in `WORKBENCH.md` in a plain folder or the ignored
   `.agents/context-workbench-local.md` in Git.
   - Use `--standalone` only when no enclosing workspace rules apply.
   - Otherwise use `--parent-rules "relative/path/to/rules.md"` instead.
     Supply the current rules in a nonempty regular file inside this
     project. A copied pointer, symbolic link or path containing `..`
     won’t work. Keep private copies ignored and untracked. Unsure? Ask the owner.
3. **Get Workbench.** Set both paths in the project folder.

   ```bash
   project="$(pwd -P)"
   src="$project/.agents/context-workbench"
   ```

   If the destination is occupied, [check the source or link](#install-messages)
   and any saved placement with the owner. Stop on a mismatch.
   Only for a free destination, run

   ```bash
   git clone https://github.com/sathabbott/context-workbench.git "$src"
   ```

   **Stop if the clone fails.** [Check the copy](#choose-a-workbench-release)
   in `"$src"` before running its installer. Use the agreed release for
   an existing project. Return to the project terminal with `project` and
   `src` still set.
4. **Install and check.** Apply step 2’s choice, any extra scope and
   [your Codex size limit](#install-messages).
   - **Joining a shared root**
     - Keep the shared instructions. Stop if setup wants to change them.
       A fresh clone without saved placement can’t preview an upgrade.
       Use a matching checkout or ask the owner to [preview the update](versioning.md#update)
       in an established installation. Don’t add `--update-rules` here.
   - **Adding Workbench for the first time**
     - [Preview setup privately](scripts.md#preview-an-upgrade). Add
       `--check-upgrade --diff` to the first command below, with your
       placement choice. Review each proposed file. For approved changes
       to tracked instructions add `--update-rules` only on install.
       [Already have Workbench instructions?](upgrade-v0.6.md#v050-recovery)

   ```bash
   "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   The installer lists changes. The check should finish silently with
   exit 0. [Stop on failure](#install-messages). **Joining?**
   [Compare the selected installation](#compare-the-selected-installation)
   before reading saved work. Skip steps 5–6.
5. **Create files only for a new root.** For a migration wait until the
   agreed step. Registration is off unless you selected a list. Keep the
   same scope and your custom limit on lint.

   ```bash
   "$src/bin/context-init" --within "$project" "$project" &&
     "$src/bin/context-lint" --within "$project" "$project"
   ```

   Keep the successful setup output. `created:` can include starter
   files the installer left for `context-init` to fill in. Read every
   `to do:` and the separate registration result. Expect silent lint
   and exit 0. On failure stop and preserve the files. If the plan needs
   manual edits, finish the approved edits and lint again before verification.

   - **`Fresh setup:`**
     - Paste `context root:`, `created:` and `to do: Fresh setup:` from
       this run into the chat in step 6.
   - **`Existing work:`, missing output or a changed upgrade target**
     - Even a `.venv` folder counts as earlier work. Keep it. In step 6
       [check outstanding upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do)
       with the owner. Reuse steps you can confirm. Do this if neither
       label appears too.
6. **Open a fresh chat in this folder.**
   [Follow steps 3 and 4 of Set up a project](#set-up-a-project)
   to finish `AGENTS.md`, decide on the first version entry and future
   patches, and verify the whole project.

   For a separate check of just `AGENTS.md` in the project folder,
   repeat any approved extra `--within` options and custom lint budget.

   ```bash
   .agents/context-workbench/bin/context-lint --within "$(pwd -P)" "$(pwd -P)/AGENTS.md"
   ```

   Expect no output and exit 0. On managed Linux, a plain folder may show
   an empty, read-only `.git`. File lint can still pass. Run the installer
   check in the terminal where you set up the project so it can verify
   Git tracking and ignores.

[Choose a private list of roots](#choose-a-private-list-of-known-roots) · [Allow your own skills](#personal-skills-in-a-project) · [Start using the project](#5-the-daily-routine)

### Prepare Python inside the project

Use this if the agent can only run software inside the project folder. In a
terminal allowed to download Python, install [uv](https://docs.astral.sh/uv/guides/install-python/)
first. Check `pwd -P`. Run one line at a time and stop on the first error.
Keep `.workbench-tmp/` and `.venv/` out of Git.

```bash
project="$(pwd -P)"
export UV_PYTHON_INSTALL_DIR="$project/.workbench-tmp/python"
uv python install 3.13 --no-bin
base="$(uv python find --managed-python --system 3.13)"
"$base" -m venv "$project/.venv"
```

**Set the paths in this terminal.** In a new terminal, enter the same folder
and set `project="$(pwd -P)"` again. Reuse the existing environment.

```bash
export PATH="$project/.venv/bin:$PATH"
export TMPDIR="$project/.workbench-tmp/tmp"
mkdir -p "$TMPDIR"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'from pathlib import Path; import sys; print(Path(sys.executable).resolve(), sys.base_prefix, sep="\n")'
```

Both paths should be inside the project folder. Keep `.workbench-tmp/python`
when cleaning temporary files. Start `claude` or `codex` from this terminal
and ask it to repeat the Python check before running Workbench. If either
path is outside the folder, [fix the session environment](#python-and-login-shells)
before continuing. Repeat the check after switching tools or terminals.

[Install Workbench](#install-inside-one-project) from the same terminal if
needed. `context-init` will say `to do: Existing work:` because `.venv` is
already there.

### Set up the Workbench on a remote Linux host

The agent can have different access from your shell on the same machine.

#### 1. Check which machine and Python your agent uses

In the remote terminal, open a trusted folder and
[start your agent there](#2-before-you-start).
Run these commands in the terminal and ask the agent to run them too.

```sh
hostname -s
pwd -P
command -v python3
python3 --version
```

- **Compare host and folder**
  - A symbolic link can make the physical path differ from what you
    typed. Wrong host or physical path? Stop and reconnect before setup.
- **Check Python in both places**
  - Both need `python3` at 3.9.25 or later. For an older version use
    your site’s environment. If the site gives you a directory containing
    `python3`, replace the example path below before starting the client.

    ```sh
    export PATH="/path/to/your/site/python/bin:$PATH"
    python3 --version
    ```

  - For an editor or app, use the environment that starts the client.
    Repeat the check in a fresh session. Limited to this folder?
    [Prepare Python inside the project](#prepare-python-inside-the-project).

#### 2. Choose a checkout the agent can use

[Joining a project?](#join-an-existing-project) Follow its installation
choice. Don’t probe another copy. For an installed project, check placement
and parent rules first. For a new setup, give the agent only the full path
of a trusted checkout it may use.

Ask it to read `skills/workbench-check/SKILL.md` there and run
`bin/context-lint --help` with its usual permissions. Help and exit 0
show that the script starts with that Python. The installation and
project still need checking.

| What the session can use | Setup |
|---|---|
| Your personal checkout and skills | [Check your installation](versioning.md#check) or [install it](setup.md#1-install-once-per-account). |
| A specific checkout outside the project | [Use that copy](#custom-setup-from-your-terminal). Check access and setup in each project. |
| Only software inside the project | [Install inside it](#install-inside-one-project). Test the script from the agent session. |

A refusal stops the affected step. For a new setup choose a permitted
location. Test it in a fresh session. A successful terminal check tells
you only what the terminal can do.

#### 3. Check the installation from a fresh session

Need project files? [Set up the project](#set-up-a-project) first.

- **Rules and skills**
  - Ask which rules are active and which file provides `workbench-check`.
    Confirm the chosen checkout. If the skill is missing, check the open
    folder and permission to read that file.
- **Project files**
  - Ask the agent to find the root and run lint. Check that the folder
    contains the intended `context/README.md`. Expect silent success and exit 0.
- **Installation**
  - [Run the installation check](versioning.md#check). If the agent can’t check
    Git tracking and ignores, run that same check in the permitted remote
    terminal. Report it separately from lint. [Project wiring](scripts.md#project-wiring)
- **Several projects**
  - An audit using a list needs an enabled private list. In Git, its
    protection must be checkable. If unavailable, audit a named project
    from a permitted session instead. For a project installation, run
    this in the project folder with approved extra `--within` options
    and any custom budget.

    ```bash
    ./.agents/context-workbench/bin/context-audit --within "$(pwd -P)" "$(pwd -P)"
    ```

    Read the last line on exit 0. You may still need to upgrade a project.
    This skips the list. If checking placement needs Git, use the remote
    terminal. To [check the list itself](#choose-a-private-list-of-known-roots)
    omit only the final folder argument. Keep the scope.

### Custom setup from your terminal

Already installed and checked? Keep `src` and `project` and go to step 3.
For existing notes, [agree on a migration](#migrate-an-existing-project)
first. For a shared project [check its installation choice](#join-an-existing-project).

1. **Confirm the project and checkout.** In the project folder, set
   `project="$(pwd -P)"` and `src` to your chosen checkout’s absolute path.
   For example, only for a copy in `tools/Workbench copy` use
   `src="$project/tools/Workbench copy"`.
   - In Git, ignore that copy before setup, for example in a regular
     clone’s private `.git/info/exclude`. [Check your chosen release](#choose-a-workbench-release).
   - [Follow the same parent rules and scope choices](#install-inside-one-project).
     Replace `--standalone` when parent rules apply. Keep approved extra
     `--within` options on both installer calls and all context scripts.
     Check access in every project using a shared copy. With project-only
     access, keep the checkout inside the project.
2. **Install and check.** Apply the [rules review and budget](#install-inside-one-project)
   before writing. For an existing shared root stop if setup would change
   instructions. Use a matching checkout or the owner’s upgrade route.

   ```bash
   "$src/install" --project "$project" --standalone &&
     "$src/install" --project "$project" --check
   ```

   Expect the check to finish silently with exit 0. Stop at any error.
3. **Create files only for a new root.** Existing root?
   [Compare the selected installation](#compare-the-selected-installation)
   and stop here. For a migration wait for the agreed step. Use the
   installed link so any saved list belongs to this project, even with
   extra scope.

   ```bash
   "$project/.agents/context-workbench/bin/context-init" --within "$project" "$project"
   ```

   Stop on failure. Read each `to do:`. Complete `AGENTS.md` with the
   project purpose, rules and privacy limits. Keep existing instructions
   and `@AGENTS.md` in `CLAUDE.md`. Keep `context root:`, `created:` and
   `to do: Fresh setup:`. If any are missing, [check upgrade steps](versioning.md#3-upgrade-when-there-are-steps-to-do).
4. **Verify the result.** Keep approved extra scope on both commands
   and any custom budget on lint only.

   ```bash
   "$src/install" --project "$project" --check &&
     "$project/.agents/context-workbench/bin/context-lint" --within "$project" "$project"
   ```

   Expect no output and exit 0 from both. Stop on failure. Ask a fresh
   chat which project rules it loaded and which setup skill it opened.
   Expect your checkout’s `skills/workbench-setup/SKILL.md`. Give it the
   successful setup output and [review the first version decision](#set-up-a-project).

#### A personal installation at another path

- **New installation**
  - Clone at your chosen location. Set `src` to its absolute path.
    [Check the copy and release](#choose-a-workbench-release). Inspect
    `~/.agents/context-workbench`. A broken link still occupies the name.
    Only if it’s free, run

    ```bash
    mkdir -p "$HOME/.agents" &&
      ln -s "$src" "$HOME/.agents/context-workbench"
    ```

  - Run `"$src/install"` and then `"$src/install" --check`. Stop on failure.
    Expect no output and status 0 from the check. Keep the link so the
    personal instructions resolve. The default private list stays in `~/.agents/`.
- **Moving an installation**
  - Confirm who uses this copy and where the links point. Stop if the
    move would break another project’s installation. [Check for local work](versioning.md#recover-from-local-changes-in-the-installed-copy).
    After an agreed move, confirm `~/.agents/context-workbench` points to the
    new copy. Keep the list and any custom choice. Rerun the same install and check.

#### A new clone, worktree or move

- **New clone or worktree**
  - [Join the project](#join-an-existing-project) in its recorded mode.
    Keep `Context root: .` in Git.
- **Moved plain folder**
  - Confirm the physical path and correct only the path on line one of
    `WORKBENCH.md` with the owner. Keep `standard:` and the version field.
    For an inline layout, [check the move procedure](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
    before editing.
- **Project installation**
  - [Reconfirm placement and parent rules](#install-inside-one-project)
    for every new copy, move or change of enclosing workspace. Pause
    Workbench until confirmed. [Check project wiring](scripts.md#project-wiring).

Recheck the installation and lint the root. If registered, update your
private list in a permitted session.

## Optional settings

### Optional home context

With a **personal installation**, you can make your home folder
(`~/`) a *workspace context root*. It can keep a decision that applies
across projects, such as how you label plots. A project still owns
its figures, decisions and logs. **Skip this if you only need project
records.** Installation alone sets up the tools without creating a home context root.

1. **Decide whether the extra responsibility is worth it.**
   - A damaged home can pause work in nested projects and in folders
     without their own context root. Claude Code may ask about importing
     home instructions. Opening all of home can give a client access to
     unrelated files. Prefer a narrowly scoped session. Workbench limits
     its checks, not the client's own access.
2. **Check the proposed paths with your agent.**
   - Ask whether a dotfile manager or external Git directory controls
     them. Stop for Git, syncing or sharing of home or those paths,
     symlinks, existing files, conflicting homes or uncertain access.
     An unrelated synced folder elsewhere is fine. Review parent rules,
     any project installation placements and the [local tools that can
     reach home](scripts.md#home-checks). Never search home.
3. **Review the exact changes before approving.**
   - Ask for the personal home procedure in `workbench-setup`. It adds
     `~/WORKBENCH.md`, `~/AGENTS.md`, `~/CLAUDE.md`, `~/context/`,
     `~/logs/` and `~/notes/`. Global client preferences and permissions
     stay where they are. No existing material is imported.
   - Avoid concurrent edits and new client sessions until activation finishes.
     Verify the installation and the context root separately.
   - Keep the `context root:` and `Fresh setup:` lines. Approve the first
     version separately.
     Reopen each client you use. Decide whether to register home only
     after verification. [If setup stops](#personal-home-setup-stopped)

### Choose a private list of known roots

A list lets an *audit* check several projects at once. Personal setup
normally registers roots in `~/.agents/context-workbench-roots.txt`.
Project registration defaults to off. Saving a different path neither
moves entries nor fills the list.

Use a regular private file outside `~/notes/` with no other hard links.
A symbolic link anywhere in the path prevents registration and audit
even if you skip home setup. In Git, keep the list ignored and untracked.
In project mode the list and folders must be within approved scope.

In the Workbench checkout, choose a command. For a project installation
set `project` to the physical project path. Add `--project "$project"`
and any original `--within` options to each installer command.

| What to do | Command |
|---|---|
| See the current choice | `./install --show-roots-file` |
| Save a list path | `./install --roots-file "/absolute/path/to/roots.txt"` |
| Turn the list off | `./install --roots-file none` |
| Restore the default | `./install --reset-roots-file` |

A custom personal checkout can suggest a private file beside it.

1. **Check entries privately.** Keep existing entries. With the owner’s
   approval for the list and path, put one physical path per line from
   `pwd -P` in each root. A literal `~/` won’t work. Never edit around
   a denied registration.
2. **Audit without naming folders.** Include your custom lint budget.
   - Personal · `~/.agents/context-workbench/bin/context-audit`
   - Project · `"$project/.agents/context-workbench/bin/context-audit" --within "$project"`
     with approved extra scope. Use this installed path even for a custom
     source. With several `--within` paths a direct call from the source
     can’t identify the saved list.
3. **Compare with your list.** Check `All-roots coverage`, unavailable
   checks and blocked entries. Two entries may reach the same root.
   Complete coverage can include violations. On success, check for
   [reminders](scripts.md#context-audit-folder) too.
   List unavailable? [Name only folders you can check](#3-check-the-installation-from-a-fresh-session)
   and report the gap.

[How the list of known roots works](scripts.md#the-list-of-known-roots)

### Personal skills in a project

Skip this if you want project skills only. After wiring the project, you can ask
`workbench-setup` to show, replace or clear your list, or run the same installer yourself.
Use the `src` and `project` from setup in the same terminal. In a new
terminal, start at the project folder and set `project="$(pwd -P)"` and
`src="$project/.agents/context-workbench"`. Repeat the original `--within`
options if you used any.

- **View your directories**
  - `"$src/install" --project "$project" --show-personal-skills`
  - `[]` means project skills only for now. With `personal skill settings unavailable`,
    the saved choice couldn’t be checked, even with exit 0. Keep settings
    intact. Report the gap privately. A denial stops personal lookup.
- **Replace your list with one directory**
  - Choose the actual folder containing skill folders. In the
    [linked skill example](make-it-yours.md#using-your-skills-in-a-project-installation)
    that’s the full path to `my-tools`, containing `usage-check/`.
    Select only directories you want searched. Workbench won’t follow
    a link from `.agents/skills/` outside your selection.
  - `"$src/install" --project "$project" --personal-skill-dir "/absolute/path/to/my-skills"`
  - To choose several directories, repeat `--personal-skill-dir` in one
    command. The installer saves the paths without opening them.
- **Switch back to project skills only**
  - `"$src/install" --project "$project" --no-personal-skills`

The choice belongs to your account in this project.

During a Workbench procedure, this choice applies even if you name a personal
skill or extra guidance file in chat. The client can still advertise skills at
startup. When you opt in, personal lookup stays in your selected directories.
A sandbox refusal ends personal lookup for that session. The agent tells you
what it couldn't check. A step that needs the unavailable skill and any steps
that depend on it stay blocked. Independent project checks continue. Keep
personal paths in private settings or chat.

### Set up another agent

The installer configures Claude Code and Codex. We’ve tested both.
In an earlier Kilo CLI trial the rules and skills loaded and the saved
files matched an earlier tutorial through the saved plan. Later
steps and this revision remain unverified for Kilo.

1. **Find where the agent loads rules and skills.** Look in its setup guide,
   or ask the agent which startup instruction file and skill directories it
   uses for this account and project.
2. **Use the installation the project selects.**
   - **Personal** · Keep the [personal path](#a-personal-installation-at-another-path).
     Check project instructions first. Only when personal rules apply
     should the tool read `~/.agents/context-workbench/templates/WORKBENCH.md`
     and use personal skills.
   - **Project** · Follow the project’s `AGENTS.md` and `WORKBENCH.md`.
     Keep placement, scope and skill rules. Don’t register this copy
     across your account.
   - Follow the tool’s instructions. If it can’t respect these limits,
     stop before opening project data.
3. **Check from a fresh session.** Open it in the project you want to work
   on. Ask it to use `workbench-help`, show which skill file it read and
   find the project’s context root. If you normally start in a child folder,
   open the check there. Compare the reported paths with the checkout and the
   folder that holds your project’s `context/README.md`.
   Confirm the selected checkout, permissions and version before relying on it.
