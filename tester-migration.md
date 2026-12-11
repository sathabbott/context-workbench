# Move your Workbench checkout from testers to main

Use these steps after the v0.4.0 announcement. Do this once per checkout. If several projects share a checkout, switch it once and run the installer and its check in each project. If each project has its own checkout, switch and check each one.

## 1. Keep your work and feedback

- Find the checkout you run today. The personal default is `~/.agents/context-workbench`. For an installation inside a project, the default is `.agents/context-workbench` from the project folder. Use the actual checkout if you set it somewhere else.
- Keep your project folders and their context, logs and notes. Copy any notes or reports you saved inside the Workbench checkout to a private folder outside it. Feedback notes and reports normally live in `~/workbench-feedback/`, or in the folder you chose with `--out`. Keep the Markdown notes, report folders and ZIPs you need. The old tool can still be run from a preserved tester checkout if you need one final local report. Review any generated material before choosing whether to share it.
- In the Workbench checkout run `git branch -vv`. Save the original path,
  branch, commit and installer flags. For either installation mode, keep
  the same checkout path. A project may already have a checkout or link
  there.

**Check before switching and again before installing.** Run
`git status --porcelain --untracked-files=all` in that checkout. Continue
only if it succeeds and prints nothing. If it lists files, [save your
changes privately](README.md#recover-from-local-changes-in-the-installed-copy)
and check again. Stop on a Git error. An installation check alone cannot
tell you whether the project uses an edited copy.

## 2. Switch the checkout

Run these commands inside the Workbench checkout. A prompt about local changes or a Git error means pause and keep what you have.

1. For a clone made with `--single-branch` on testers, add main to the branches you fetch.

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

   If the check prints `STOP`, stay on your current branch and ask whoever
   invited you to check the release.

3. Choose the command for your local main branch.

   - **No local main**
     - Run `git switch --track origin/main`.
   - **Local main with no commits of its own**
     - Check `git log --oneline origin/main..main`. If it prints nothing,
       run `git switch main`, `git merge --ff-only origin/main`, and
       `git branch --set-upstream-to=origin/main main`.
   - **Local main with commits of its own**
     - Run `git worktree list`. If another worktree uses main, stop and
       preserve that checkout and its work before renaming.
     - Run `git branch -m main main-before-v0.4` with an unused backup
       name, then run `git switch --track origin/main`.

   Your old testers branch and its commits stay available locally.

4. Check that main tracks origin/main and points at the same commit.

   ```bash
   git branch -vv
   git rev-parse HEAD origin/main
   ```

   Expect `* main` tracking `origin/main` and two identical hashes. Stop
   on a mismatch. Repeat the [clean checkout check](#1-keep-your-work-and-feedback)
   before installing. Future updates start with `git pull --ff-only` from main.

## 3. Reapply and check your installation

- **Personal installation**

  From the checkout, run `./install` and `./install --check`. Use the same
  client profile as before if you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`.

- **Project installation**

  From the top of each project, run `project="$(pwd -P)"`, then
  `"$project/.agents/context-workbench/install" --project "$project"`
  and the same command with `--check`. Include your original `--within`
  flags both times. This path also works for a linked checkout.
  The installer reuses the saved
  placement and parent-rules choice when they still match. If a project moved
  or the saved choice is missing, reconfirm placement with the project's
  owner and the appropriate `--standalone` or `--parent-rules` option.

  Look at your original setup command or ask the owner of a shared checkout
  if you need the directories. If the installer asks to update a rules block,
  follow the usual review for tracked files and save your own edits before
  using `--update-rules`.

- **Verify adoption and pickup**

  Run `./install --version` by itself in the Workbench checkout. On the v0.4.0 release,
  expect `Checkout: v0.4.0` and `Project upgrade target: v0.4.0`. If main
  has advanced to a later release, use the reported target. For a description
  such as `v0.4.0-2-g1a2b3c4` or an error about a checkout-tag conflict,
  follow [Workbench versions](versioning.md#3-upgrade-when-there-are-steps-to-do)
  before adopting. In a fresh session, ask for the project root's first
  `AGENTS.md` line and its applicable upgrade steps. Complete those with
  the project owner and verify the session finds the saved work and lint
  passes. The project records the adoption target after the checks pass.

## If you need the earlier setup

Before switching back, check whether you need to
[clear a newer personal skill selection](scripts.md#personal-skill-settings)
or [reset the roots-list choice](scripts.md#the-list-of-known-roots).
Use the newer installer for those steps.

Keep the previous checkout path, branch and commit until the new installation works. If you need to return to the earlier release, record why and use its own mode-specific install and check. A project already upgraded past that release should keep its adopted version. Resolve file changes with the project owner before rewiring a shared project. If you only need an old feedback command, you can keep a separate tester checkout without changing your current Workbench installation.
