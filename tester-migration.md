# Move your Workbench checkout from testers to main

If you helped test Workbench, you can usually keep the copy you
already have. Your agent can switch that *checkout* (the folder with
the Workbench `install` script) from the `testers` branch to `main`.
Your projects, notes and reports stay with you.

## 1. Ask your agent to switch

Wait for the release announcement. Give your agent a link to this
page along with the *tag* (release name) and full *commit ID* (exact
revision) from the announcement. Your tester copy might predate
this guide. **The latest commit on `main` may be newer.**

> Move my Workbench from testers to the announced release on main.
> Follow the migration guide I linked. Keep my local work and reports.
> Check that the instructions will fit before changing any project.
> Reinstall and check the release the same way I installed Workbench.
> Show me what needs my approval before you upgrade my projects.

- **One checkout for several projects**
  - Switch it once. Check each project that uses it. If you installed
    inside each project, repeat the project install and check for each.
- **A separate checkout per project**
  - Repeat the switch and checks for each copy.
- **Already on `main`?**
  - Start with step 2, then [verify the release](#verify-the-release-on-main).
    Don’t pull past it.

## 2. Keep your work and feedback

- **Save your reports**
  - The feedback tool has retired. Keep your Markdown notes, report
    folders and ZIP files in `~/workbench-feedback/` or the folder you
    chose with `--out`. Copy anything saved inside the checkout to a
    private folder outside it and check the copies before switching.
  - Need one last report? Use the old tool in a separate tester copy.
    Review the files before deciding whether to share them.
- **Check what you installed**
  - Find the selected checkout, normally `~/.agents/context-workbench`
    or the project’s `.agents/context-workbench`. Follow any link to
    the actual folder. Record the path, branch, commit, settings and
    installer options privately. Check who else uses it.
  - For a project installation, [confirm placement and parent rules](getting-started.md#install-inside-one-project)
    before running local software. Respect the original access limits.
- **Check for local work**
  - In the Workbench checkout, have the agent run the commands below.
    Check that `origin` is the trusted Workbench repository and that
    the last command succeeds with no output.

    ```bash
    pwd -P
    git remote get-url origin
    git branch -vv
    git rev-parse HEAD
    git worktree list
    git status
    git status --porcelain --untracked-files=all --ignored
    ```

  - **Stop** for local changes, untracked or ignored files, a Git
    operation in progress, another checkout using `main`, a trial
    or a pin. Keep the original intact.
    [A fresh clone](#if-you-need-a-fresh-clone) is an option.
    Never reset, stash or rename someone’s work to make the switch.

## 3. Switch to the announced commit

These are the checks for your agent. Work in the clean Workbench
checkout. Stop on any error, unexpected branch or mismatch.

### Verify the release on main

Have the agent set `tag` and `commit` to the announced tag and full
commit ID. Use those same values in every step. Check
`git config --get-all remote.origin.fetch` first. Expect the usual
`+refs/heads/*:` or `+refs/heads/main:` prefix or just
`+refs/heads/testers:`. Pause on unfamiliar settings or a different
upstream for `main`.

Fetch just the references you need. This also works for a
*single-branch clone* that normally fetches only `testers`.

```bash
if git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main \
     "refs/tags/$tag:refs/tags/$tag" &&
   kind=$(git cat-file -t "refs/tags/$tag") && test "$kind" = tag &&
   id=$(git rev-parse --verify "refs/tags/$tag^{commit}") &&
   test "$id" = "$commit" &&
   git merge-base --is-ancestor "$commit" refs/remotes/origin/main
then
  echo "Verified $tag at $commit on main"
else
  echo "STOP. Could not verify the release."
fi
```

- **You see `Verified` with the announced tag and commit**
  - Git found an annotated tag at the right commit, and that commit
    is on `origin/main`. You can now switch.
- **You see `STOP` or no confirmation**
  - Stay on the original branch. Ask the person who invited you to
    confirm the release. Don’t replace a tag.

### Choose one way to switch

If the announced release splits project instructions, start
[Move to WORKBENCH.md](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
before switching. Then recheck the branch, worktrees and clean status
from step 2.

- **No local `main`**
  - Run `git switch --no-overwrite-ignore -c main "$commit"`.
- **You already have a local `main`**
  - Check whether `main` can move forward to the release with
    `git merge-base --is-ancestor refs/heads/main "$commit"`.
    If it doesn’t exit 0, preserve that branch. It may have local
    commits or already be ahead of the release. Use the
    [fresh clone option](#if-you-need-a-fresh-clone).
  - On success, run `git switch --no-overwrite-ignore main`,
    then `git merge --ff-only --no-overwrite-ignore "$commit"`.
    Skip the switch if you’re already on `main`.

Your local `testers` branch and its commits stay available.

### Check where you landed

Only for a clone that fetches just `testers`, run
`git remote set-branches --add origin main` once. This keeps
`testers` and lets Git follow `main` too.

```bash
git branch --set-upstream-to=origin/main main
git branch -vv
git rev-parse HEAD
git status --porcelain --untracked-files=all --ignored
```

Look for `* main` tracking `origin/main`, the announced commit ID
and a clean checkout. It’s fine to see `behind` here. You want the
release even if more work has landed on `main` since then.

## 4. Check sizes before reinstalling

In the selected checkout, run `./install --version` on its own.
Look for the exact announced tag on the **Checkout** line. Check the **Project upgrade target**
against the [released steps](CHANGELOG.md). A patch and its upgrade
target can differ. [Resolve any discrepancy](versioning.md#what-else-might-checkout-say)
before continuing.

- **Before any project edits, including the first installer refresh**
  - Have the agent use the selected release’s
    [upgrade procedure](skills/workbench-maintain/SKILL.md#upgrade-a-project).
    Check each affected set of instructions at every step, including
    the new rules, version guidance and the version field at the
    end of the first line of the project’s `WORKBENCH.md`. Use your
    [actual size limit](scripts.md#whats-the-size-budget) on the
    preview and refresh, then on lint and audit. Follow the release’s
    instructions for passing a custom limit. For a split, finish the
    move procedure's exact plan and backup checks before refreshing.
    The approved project refresh performs the split. Personal refresh
    updates only personal wiring.
  - If they won’t fit, review all proposed moves together. Active
    rules, prohibitions, privacy restrictions and permissions stay
    in place. If you decline or there’s no safe fit, leave the originals
    alone and pause. If you can’t check the sizes, stop before writing.
- **Personal installation**
  - Keep the same `CLAUDE_CONFIG_DIR` and `CODEX_HOME` settings.
    Run `./install`, then `./install --check`.
- **Project installation**
  - Set `project` to the project’s absolute path. Keep the original
    `--within` flags on both commands. In the selected checkout run
    `./install --project "$project"`. Repeat it with `--check`.
  - For a tracked rules change, use the project’s review process
    before using `--update-rules` on the install step only.

Stop at the first error. Expect **no output and exit 0** from each
installation check. [Resolve installer messages](getting-started.md#install-messages)
before continuing.

## 5. Pick up your work

1. Open a fresh chat in each project. Give it the agreed tag, full
   commit ID and results of the install and check. Ask the agent to
   use `workbench-maintain` to [check what’s left](versioning.md#3-upgrade-when-there-are-steps-to-do).
   Keep that release even if an older checklist points to a pull.
   Apply outstanding checklists **oldest first**. Skip intermediate
   installs and version edits.
2. Have collaborators update before sharing a new field. Follow the
   selected release’s checklist, including fresh startup and pickup in
   each required client. Record the result last, after the
   installation and whole project pass. Keep the previous field if
   anything fails.
   - **On v0.4.x**
     - The project records the upgrade target (`· version v0.4.0`).
       Leave an existing v0.4 record alone.
   - **From v0.5 onward**
     - Review the guidance and first verified entry with the owner.
       Record the full release checked (`· verified vX.Y.Z`).
3. Ask where you left off. Compare the answer with your saved state,
   check that lint passed and make sure you can find your reports.

## If you need a fresh clone

Ask the owner before changing which copy Workbench uses. Keep the
original checkout, its branches and your reports. In a new, unused
folder, clone the announced tag from the trusted repository. Set
`tag` to the release tag and `new_folder` to the new path.

```bash
git clone --branch "$tag" https://github.com/sathabbott/context-workbench.git "$new_folder"
```

Git normally opens this copy at the tag without a branch. In the
new copy, repeat the [checkout checks](#2-keep-your-work-and-feedback)
and [verify the release](#verify-the-release-on-main). Create `main`
at the verified commit as in step 3. Before installing, agree how to
use this copy with your [personal](scripts.md#personal-wiring) or
[project installation](scripts.md#project-wiring). Keep the old copy
until the owner has checked the result. Stop if a path is occupied or
placement is uncertain. Resume at step 4.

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
