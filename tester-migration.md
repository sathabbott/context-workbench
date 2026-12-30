# Move your Workbench checkout from testers to main

If you helped test Workbench, you can usually keep the copy you
already have. Your agent can switch that *checkout* (the folder with
the Workbench `install` script) from the `testers` branch to `main`.
Your projects, notes and reports stay with you.

## 1. Ask your agent to switch

Give your agent this guide if the tester copy predates it. The agent
can find the latest public release, even if the tip of `main` is newer.

> Move my Workbench from testers to the latest release on main.
> Follow the migration guide I linked. Keep my local work and reports.
> Check access before switching. Before changing project files or
> reinstalling, show me what needs my approval and wait for it.
> Check the plan, backups and sizes for all affected projects.
> Reinstall and check in the original mode and scope.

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
  - For a project installation, [confirm placement and parent rules](standard.md#project-placement-and-filesystem-scope)
    first. Match the project folder and selected checkout to the private
    record. Respect the original access limits.
  - Locate the selected checkout, usually `~/.agents/context-workbench`
    or the project’s `.agents/context-workbench`. If that path is a
    link, check its destination before following it. Keep a private
    record of the path, branch, commit, settings and installer options.
    Check who else uses it and [check Python](README.md#what-you-need)
    for the new release.
- **Check for local work**
  - In the Workbench checkout, have the agent run these commands. Stop
    on any error. Both paths must name the checkout you intend to switch.
    Confirm that `origin` is the trusted Workbench repository. The
    last command should succeed with no output.

    ```bash
    pwd -P
    git rev-parse --show-toplevel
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
    Check [whether you can select a fresh clone](#if-you-need-a-fresh-clone)
    before making one.
    Never reset, stash or rename someone’s work to make the switch.

## 3. Switch to the announced commit

These are the checks for your agent. Work in the clean Workbench
checkout. Stop on any error, unexpected branch or mismatch.

### Verify the release on main

Use the **trusted Workbench checkout**. Check `git remote -v` and
`git config --get-all remote.origin.fetch`. Expect the agreed `origin`
and the usual branch mapping under `refs/remotes/origin/`. Stop for
unknown settings or upstreams. Require Git 2.20+ for safe tag fetching
and 2.23+ for `git switch`. Use Bash and stop on any failure.

**Find the release.** Run `git ls-remote --refs --tags --sort=-v:refname origin`.
For “latest”, use the highest numeric final `vMAJOR.MINOR.PATCH`. For
a patch stay in the agreed minor. For a named release use only that
exact tag. Set `tag` to its short name and `object` to the full ID in
that row. This ID names the tag itself. It differs from the commit ID.

```bash
git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main \
  "refs/tags/$tag:refs/tags/$tag" &&
test "$(git rev-parse --verify "refs/tags/$tag")" = "${object:?}"
```

**Check the notice.** From v0.6 onward, this checks the annotated
tag against the release merge message and changelog. It runs on local
Git data without executing code from the incoming release.

<details>
<summary>Run the notice check in the trusted checkout</summary>

```bash
python3 -IB - "$tag" <<'PY'
import re, subprocess, sys

def git(*args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", *args], text=True).rstrip("\n")

def require(condition, reason):
    if not condition:
        sys.exit("STOP. " + reason)

tag = sys.argv[1]
require(re.fullmatch(r"v0\.(?:[6-9]|[1-9][0-9]+)\.(?:0|[1-9][0-9]*)", tag),
        "Expected a final release from v0.6 onward.")
ref = "refs/tags/" + tag
commit = git("rev-parse", "--verify", ref + "^{commit}")
notice = "Context Workbench " + tag
fields = "%(objecttype) %(tag) %(*objecttype) %(*objectname) %(subject)"
require(git("for-each-ref", "--format=" + fields, ref) ==
        f"tag {tag} commit {commit} {notice}", "Check the annotated tag.")
for revision in git("log", "--first-parent", "--format=%H", "--fixed-strings",
                    "--grep=" + notice, "refs/remotes/origin/main").splitlines():
    body = git("show", "-s", "--format=%b", revision).splitlines()
    if notice in body:
        require(revision == commit and len(git("show", "-s", "--format=%P", revision).split()) == 2
                and [s for s in body if s.startswith("Context Workbench v")] == [notice],
                "The latest release notice must be on the tagged merge.")
        break
else:
    sys.exit("STOP. Missing release notice on main.")
text = git("cat-file", "blob", commit + ":CHANGELOG.md")
first = next((s for s in text.splitlines() if s.startswith(("## ", "```", "~~~"))), "")
require(re.fullmatch("## " + re.escape(tag) + r" \(\d{4}-\d{2}-\d{2}\)", first),
        "Check the release heading.")
print("Verified", tag, "at", commit, "on main")
PY
```

</details>

Require exit 0 and `Verified`. Set `commit` to that full commit ID.
Match any agreed ID. The newest first-parent merge notice for this
version supersedes earlier attempts. The tip of `main` can be newer.

**For a release before v0.6** use the fetch above and the maintainer’s
published tag and full commit instead of the notice check. Set `commit`
to that ID. Require all three checks to pass.

```bash
test "$(git cat-file -t "refs/tags/$tag")" = tag &&
test "$(git rev-parse --verify "refs/tags/$tag^{commit}")" = "${commit:?}" &&
git merge-base --is-ancestor "$commit" refs/remotes/origin/main
```

On missing or conflicting evidence, stop and ask the maintainer.
Never replace a tag. For an update, [read the incoming instructions](versioning.md#choose-a-release)
at `commit` before switching. For testers, continue below.

### Choose one way to switch

Read the incoming [update procedure](versioning.md#choose-a-release) before
switching. Include its pre-switch checks and return here for the branch
change. For [v0.5 to v0.6](upgrade-v0.6.md), prepare audit callers and
check each project installation on the matching version first.

Moving to v0.5 with the marker in `AGENTS.md`? Check that each required
client and worker can read both files at startup and after compaction.
Follow [Move to WORKBENCH.md](skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
before switching. If a worker can’t read them, follow that procedure for
providing the approved instructions or pause that route.

Recheck the branch, worktrees and clean status from step 2.
**Stop at the first failed command.** If the switch fails, don’t run
the merge on the original branch.

- **No local `main`**
  - Run `git switch --no-overwrite-ignore -c main "$commit"`.
- **You already have a local `main`**
  - Check whether `main` can move forward to the release with
    `git merge-base --is-ancestor refs/heads/main "$commit"`.
    An exit status of 1 means `main` can’t fast-forward to that commit.
    Preserve it. It may be ahead or have local commits. Check the
    [fresh clone option](#if-you-need-a-fresh-clone). For any other
    nonzero status, stop and resolve the error first.
  - On success, switch with `git switch --no-overwrite-ignore main`
    unless you’re already on `main`. Confirm `git branch --show-current`
    prints `main`. Only then run `git merge --ff-only --no-overwrite-ignore "$commit"`.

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
    From v0.5 on, [preview each affected root](scripts.md#preview-an-upgrade).
    Check [path restrictions](CHANGELOG.md#optional-home-context) even
    if you skip home setup. Check the exact text at every step. For a
    split, get the owner’s approval of the plan and verify backups before
    the first refresh. Only v0.5 tools can perform that project split.
    For v0.6, [check the supported starting point](upgrade-v0.6.md#v050-recovery).
  - Use your [actual size limit](scripts.md#whats-the-size-budget) for
    preview, install, lint and audit. Omit it from `--check` and
    `--version`. Stop before writing if you can’t verify the sizes.
    If the plan won’t fit, [review the moves together](skills/workbench-maintain/SKILL.md#make-room-during-an-upgrade)
    or leave the originals and pause. Active rules, prohibitions,
    privacy restrictions and permissions stay in place.
- **Personal installation**
  - Keep the same `CLAUDE_CONFIG_DIR` and `CODEX_HOME` settings.
    Run `./install`, then `./install --check`.
- **Project installation**
  - From v0.5 on, review changes to the instruction pair if either file
    is tracked, if the managed rules would change or if installation
    would convert older inline instructions on v0.5. Review those
    conversions even in an untracked folder. Follow project review for tracked
    changes. Add `--update-rules` only to the approved install command
    when one of these changes applies.
  - Set `project` to the absolute project path. In the selected
    checkout run `./install --project "$project"` with the approved
    options. Then run `./install --project "$project" --check`.
    Keep your original `--within` flags on both commands.

Stop at the first error. Expect **no output and exit 0** from each
installation check. [Resolve installer messages](getting-started.md#install-messages)
before continuing.

## 5. Pick up your work

1. Open a fresh chat in each project. Give it the agreed tag, full
   commit ID and results of the install and check. Ask the agent to
   use `workbench-maintain` to [compare the checkout and project](versioning.md#2-check-your-project).
   Follow only the outstanding checklists, oldest first, while
   keeping the agreed release. Skip intermediate installs and version
   edits.
2. Have collaborators update before sharing a new field. Follow the
   selected release’s checklist, including fresh startup and pickup in
   each required client. Record the result last, after the installation
   and whole project pass. Keep the previous field if anything fails.
   - **If you’re checking an earlier v0.4.x migration**
     - The project records the upgrade target (`· version v0.4.0`).
       Leave an existing v0.4 record alone.
   - **From v0.5 onward**
     - Ask the owner to approve the guidance and first entry.
       [Verify the release](skills/workbench-maintain/SKILL.md#verify-a-release)
       before recording the full `Checkout` version. Never lower an
       existing field.
3. Ask where you left off. Compare the answer with your saved state,
   check that lint passed and make sure you can find your reports.

## If you need a fresh clone

A spare clone won’t change the copy your tools use. Before cloning,
ask the owner to agree on the switch and how to undo it. Keep the
original checkout, branches and reports.

- **Personal installation**
  - `~/.agents/context-workbench` must resolve to the new copy. If
    that path is free, you can [link a separate checkout](getting-started.md#a-personal-installation-at-another-path).
    If the name is taken, leave it alone until the owner has arranged
    the change.
- **Project installation**
  - The project’s `.agents/context-workbench` and private placement
    record must agree. Changing the selected path can prevent preview.
    Ask the owner to arrange a replacement at the same physical path
    or [plan a new placement](getting-started.md#a-new-clone-worktree-or-move)
    separately.

If there’s no safe plan, stop here. Otherwise set `tag` to the
announced release and `new_folder` to an unused absolute path.
Clone there.

```bash
git clone --branch "$tag" https://github.com/sathabbott/context-workbench.git "$new_folder"
```

Run the remaining Git checks from the new checkout. Git normally opens
the tag without a branch. Repeat the [Git checks from step 2](#2-keep-your-work-and-feedback)
there and [verify the release](#verify-the-release-on-main). Follow
the rest of step 3, including the pre-switch access check, to create
`main` and verify where you landed.

Have the owner complete the agreed selection. At the installed path,
confirm the checkout and any project placement again. Stop on a
mismatch. Return to [step 4](#4-check-sizes-before-reinstalling) from
that checkout. Keep the original until the owner verifies the result.

## If you need the earlier setup

- **If you only need a feedback command**
  - Keep a separate tester checkout. Leave your current installation in place.

To return an installation to an earlier checkout, follow these steps.

1. **Review the [return plan](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses)
   with the owner.** Record why and check local work, affected
   projects, settings, pins, backups and the saved commit. Keep the
   recorded version. Stop if the old setup can’t support it or if
   [home is active](scripts.md#home-checks) and older tools could scan
   it. Get separate approval before undoing anything.
2. **Use the newer installer first.** Save your settings privately.
   Check whether to [clear personal skill settings](scripts.md#personal-skill-settings)
   or [reset the roots-list choice](scripts.md#the-list-of-known-roots).
   If the instructions were split, [remove the new wiring before reverting](skills/workbench-maintain/SKILL.md#move-to-workbenchmd).
   Then return to the agreed checkout.
3. **Restore compatible files together.** Preserve later edits and
   the recorded version. Reconfirm project placement. Use the old
   installer in the original mode and scope, check the version and
   installation and verify startup before resuming. Stop and consult
   the owner on any conflict.
