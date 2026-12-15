# Move your Workbench checkout from testers to main

**Moving from `testers`?** Once you have the v0.4.0 announcement,
switch the copy of Workbench you already use. Keep it in the same
place. Your projects, notes and reports stay with you.

- **One Workbench for several projects**
  - Switch that checkout once. Repeat the project install and check
    for every project that uses it.
- **A separate Workbench for each project**
  - Repeat the switch, install and check for each checkout.
- **Already switched?**
  - [Check the branch and commit](#check-where-you-landed) before
    you install.

## 1. Keep your work and feedback

1. **Find the Workbench checkout.** This is the folder with the
   Workbench `install` script. It’s normally `~/.agents/context-workbench`
   for a personal installation or `.agents/context-workbench` inside
   a project. Use the actual checkout if you chose another location.
2. **Save the details you’ll need to go back.** In that folder, run

   ```bash
   pwd -P
   git branch -vv
   git rev-parse HEAD
   git remote get-url origin
   ```

   Record the original path, branch, commit and installer flags privately.
   Check that `origin` is the Workbench repository you trust.
3. **Keep your feedback.** The feedback tool is retired.
   - Leave your project folders, context, logs and notes in place.
   - Keep the Markdown notes, report folders and ZIP files you need.
     Look in `~/workbench-feedback/` or the location you chose with
     `--out`. Copy anything saved inside the checkout to a private folder
     outside it.
   - Need one last report? Use the old tool in a preserved tester
     checkout. Review the files before deciding whether to share them.
4. **Check for local work.** Run `git status --porcelain --untracked-files=all`.
   Continue only if it succeeds and prints nothing. If it lists files,
   [save your work privately](README.md#recover-from-local-changes-in-the-installed-copy)
   and check again. An installation check alone can miss an edited copy.

## 2. Switch the checkout

Stay in the Workbench checkout. **Stop on a Git error or a message
about local changes.** Keep the original branch and your work.

1. **Does this copy fetch `main`?** In the Workbench checkout, run
   `git config --get-all remote.origin.fetch`. Look at the part
   before the colon on each line.

   - If you see `+refs/heads/*` or `+refs/heads/main`, Git already
     fetches `main`. Go to step 2.
   - If the output is empty or unfamiliar, pause and ask the person
     who invited you to check how this copy gets updates.

   **Only `+refs/heads/testers`?** That’s a single-branch clone.
   Run this once to add `main`. Git will still fetch `testers` too.

   ```bash
   git remote set-branches --add origin main
   ```

2. Fetch main and the announced version. Review the release and main before switching.

   ```bash
   if git fetch origin &&
      git fetch origin tag v0.4.0 &&
      git merge-base --is-ancestor v0.4.0 origin/main; then
     git log -1 --oneline origin/main
     git show --no-patch v0.4.0
     echo "v0.4.0 is on origin/main"
   else
     echo "STOP: could not verify v0.4.0 on origin/main"
   fi
   ```

   - **You see `STOP`**
     - Stay on your current branch and ask the person who invited
       you to check the release. If Git says `couldn't find remote ref
       refs/heads/testers`, this copy still expects the old branch.
       Keep your local copy.
   - **You see `v0.4.0 is on origin/main`**
     - Find the `commit` line below `tag v0.4.0`. The released commit
       starts with `17b1709`. Compare the full commit with the
       announcement before switching. The first line of the output
       shows the tip of `origin/main`, which may have advanced.

### Choose one way to switch

Read `git branch -vv` again. Look for a local branch named `main`.
Run `git worktree list`. If you see `[main]` next to another folder,
**stop**. Preserve that worktree and its work before switching or
renaming anything.

- **No local `main`**
  - Run `git switch --track origin/main`.
- **You already have a local `main`**
  - Run `git log --oneline origin/main..main`. Check for errors
    before interpreting an empty result.
  - **No commits listed**
    - Run `git switch main`, then `git merge --ff-only origin/main`,
      then `git branch --set-upstream-to=origin/main main`.
  - **One or more commits listed**
    - Preserve those commits on a backup branch. With an unused name,
      run `git branch -m main main-before-v0.4`, then
      `git switch --track origin/main`.

Your local `testers` branch and its commits stay available.

### Check where you landed

```bash
git branch -vv
git rev-parse HEAD origin/main
```

Look for `* main` tracking `origin/main` and two identical commit
hashes. Stop if either check fails. Repeat the
[clean checkout check](#1-keep-your-work-and-feedback) before installing.
Future updates start with `git pull --ff-only` from `main`.

## 3. Reapply and check your installation

- **Personal installation**
  - In the Workbench checkout, run `./install` and `./install --check`.
    If you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, use the same settings
    folders as before.
- **Project installation**
  - From the top of each project, run `project="$(pwd -P)"`.
    Use the original `--within` flags for both commands below. Check
    your original setup command or ask the owner if you’re unsure.
  - Run `"$project/.agents/context-workbench/install" --project "$project"`,
    then the same command with `--check`. This works with a linked checkout too.
  - The installer reuses the saved placement and parent rules when
    they still match. For a move or a missing record,
    [reconfirm placement](getting-started.md#install-inside-one-project)
    with the owner using `--standalone` or `--parent-rules`.
  - If the installer asks to update a tracked block, save your own
    edits and follow the project’s review process before using
    `--update-rules`.

The check should finish silently with exit 0. If it doesn’t,
[resolve the installer message](getting-started.md#install-messages)
before continuing.

## 4. Check the version and pick up your work

**Did you change Codex’s `project_doc_max_bytes`?** Lint and audit use
32 KiB in both installations. [Pass your limit with `--budget-bytes N`](scripts.md#whats-the-size-budget)
on both commands. If you lowered the limit, lint can otherwise pass a
file that Codex will cut short.

1. In the Workbench checkout, run `./install --version` by itself.
   At the v0.4.0 release, expect

   ```text
   Checkout: v0.4.0
   Project upgrade target: v0.4.0
   ```

   On `main`, you may already see a later commit such as
   `v0.4.0-2-g1a2b3c4`. Use **Project upgrade target** to decide which
   steps apply. [Resolve a tag conflict](versioning.md#3-upgrade-when-there-are-steps-to-do)
   before recording a release.
2. Open a fresh chat in each project. Ask it to [compare the first line
   of the root’s `AGENTS.md` with that target](versioning.md#2-check-your-project).
   Use the [released steps](CHANGELOG.md) for any missing upgrades.
   Keep the old field until all checks pass. From v0.5 on, the agent
   can verify a newer patch without another upgrade.
3. Ask where you left off. Compare the answer with your saved state file,
   check that lint passed and make sure you can still find your reports.

## If you need the earlier setup

- **Before switching back**
  - Check whether you need to [clear a newer personal skill selection](scripts.md#personal-skill-settings)
    or [reset the roots-list choice](scripts.md#the-list-of-known-roots).
    Use the newer installer for those steps.
- **If you need the older version**
  - Record why and use its own installer and check in the original mode.
    Keep the project’s [version field](versioning.md#2-check-your-project)
    even if it’s newer. Resolve file changes with the owner before
    reconnecting a shared project.
- **If you only need a feedback command**
  - Keep a separate tester checkout. Leave your current installation in place.
