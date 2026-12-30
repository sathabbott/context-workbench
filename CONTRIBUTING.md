# Contributing

Use this guide to report a problem, check a change and get it reviewed.

**Discussions and Issues are public.** Remove private paths, project names
and account details before sharing an example.

- **[Discussions](https://github.com/sathabbott/context-workbench/discussions)**
  - Ask a question, give feedback or suggest an idea.
    [Which category should I use?](help.md#community-help)
- **[Issues](https://github.com/sathabbott/context-workbench/issues)**
  - Report a bug or track a specific change. For a bug, include the steps
    to reproduce it, what you expected and what happened.

Talk to the maintainer before starting a large change. If your idea
changes a rule or how the Workbench behaves, [start with a proposal](#changing-the-standard).

## Making a change

1. **Choose a base for your task branch.** Agree on the problem you
   want to solve and what can wait. The *base* is the branch you start
   from and ask to merge back into. Never commit new work directly to
   `main` or `dev`.

   - **Choose `main` for changes compatible with the current release**
     - A guide correction or a new test can go here between releases.
       Merging a guide correction can [publish it right away](#publishing-on-github-pages).
   - **Choose `dev` for changes that may require a project upgrade**
     - For example, use `dev` if existing projects would have to
       update their instructions. Check the [release rules](#releases)
       if you’re unsure.
     - Keep `dev` working and testable across releases. Leave unfinished
       experiments on their task branches.
2. **Keep it shareable.** Before each push, check the diff and commit metadata for
   personal paths, machine names, private project names and email addresses.
3. **[Check your change](#which-checks-do-i-need).** Run the commands
   from the top of your checkout.
4. **Get an independent review.** Give someone who didn’t write the
   change, or a fresh agent session, the requirements, diff and results
   for the commit you want reviewed. Address the findings or explain
   why you disagree.
5. **Open a pull request against your base.** If you don’t have access,
   send the change to the maintainer to open it. Explain what changes
   and why. Give the last release, the expected [release impact](#releases)
   and any action existing projects need to take. Include trade-offs
   and checks you couldn’t run.
6. **Get approval to merge.** Wait for independent review and the
   applicable local and GitHub checks to pass. The maintainer approves
   the exact revision in a separate decision. For changes going to
   `main`, [check what will publish](#publishing-on-github-pages) before
   asking for approval.
7. **Verify the merge.** Check that all the files on the merged commit
   match the merge result GitHub tested. Confirm that **Tests** passes
   on the merged commit too. If the merge publishes guides, check the
   deployment and the changed pages.

### Closing issues on dev

A fix can be complete on `dev` before it ships. After verifying the
merge, the maintainer follows these steps for each issue it fully resolves.

1. Confirm which release should include the fix. Assign its milestone.
2. Link the pull request or commit in a comment. Say the fix is on
   `dev` and name the expected release.
3. Close the issue as completed.

Keep partially resolved issues open. Track release checks separately.

### Keeping dev current

After each update to `main`, the maintainer syncs `dev`. Edits beyond
conflict resolution and all merges into `main` follow the
[usual process](#making-a-change).
Stop and report any missing or failed check.

1. Fetch both branches. If `dev` already contains the latest commit on
   `main`, you’re done. Use the remote tips throughout.
2. Confirm the incoming changes passed independent review and GitHub
   checks. In a clean checkout at the `dev` tip, merge the `main` tip
   locally. Never rebase or force-push.
3. **A clean merge with no edits has standing approval**, whoever
   updated `main`. Skip the second pull request and independent review.

   **On conflict, stop.** Before resolving it, ask the maintainer whether
   to open a pull request, get an independent review, both or neither.
   Only consider batching conflicts that need a pull request or review.
4. **For every sync**, run the [applicable checks](#which-checks-do-i-need)
   on the combined files. After a conflict, follow the maintainer’s
   decision and get approval for the resolution even if they chose neither.
5. Recheck both remote tips. If either moved, start over. If a pull
   request is required, use a merge commit. Otherwise, push directly to `dev`.
   Verify that the files on `dev` match what you checked locally and
   that **Tests** passes on that commit.

### Which checks do I need?

For every change, run this repository’s lint from the top of the
checkout with Python 3.9.25 or later. If your Codex limit differs,
[use your own byte limit](scripts.md#whats-the-size-budget) for the
local check.

```bash
bin/context-lint
```

Expect no output and exit status 0. Exit 2 means the check couldn’t
finish. Resolve the error and rerun it. If lint reports a finding,
fix anything your change introduced and flag existing issues for
the maintainer. Then use all the sections below that apply.

- **Scripts, installer, tests, compatibility or the standard**
  - Run the full suite with the changes together. Look for `OK` and
    exit status 0.

    ```bash
    tests/run-tests
    ```

  - For a bug fix, also reproduce the original problem and confirm
    that the fix resolves it.

  - If you change compatibility, try the affected Python versions,
    installation modes and environments too.
- **Rules, skills or upgrades**
  - Follow the [proposal and review steps](#changing-the-standard)
    for changes in behavior. Try the affected steps in a disposable
    project with the clients they apply to. If there’s an upgrade,
    check the migration on a copy of an existing project. Confirm a
    fresh session can pick it up and that the project kept its work.
- **Guides, site assets or the site build**
  - [Preview the guides](#preview-the-guides). Check the affected
    pages, links and examples. Check layout changes on a narrow screen
    too. You can skip the full local suite for guide text or images
    alone unless another section requires it. For example, even a
    prose edit to `standard.md` needs the full suite.
- **Repository context**
  - If you move text, check that it’s intact and that links to it
    still work. For context changes alone, lint and these checks suffice.
- **Release notes**
  - The scripts read `CHANGELOG.md`. [Preview the notes](#preview-the-guides).
    Check the [entry format](#writing-a-release-entry)
    and all three lines of [`./install --version`](versioning.md#1-check-your-workbench).
    Before tagging, the checkout can still show the previous tag plus
    commits. The project upgrade target should already be correct.

GitHub’s **Tests** workflow runs the full suite and lint on Linux and
macOS for pull requests and every push to `main` or `dev`,
including merges. To check what runs on a push, look at
`.github/workflows/tests.yml` on the branch you pushed to.

### What if I revise it?

Repeat the [applicable checks](#which-checks-do-i-need) and have the
revised change independently reviewed.

**Did the maintainer select your change for a trial?** Use the steps
below after the first independent review only for that trial. A trial
checkout alone doesn’t qualify.

1. Run lint again and repeat the checks the revision could affect.
   Reuse a passing result only if the relevant inputs, environment
   and expected behavior still match. Say which commit passed and
   why the result still applies. If you’re unsure, rerun the check.
2. Give the independent reviewer the previous verdict, open findings
   and the diff since that review. Ask them to check the fixes and
   how they affect the rest of the change. Get a fresh review of the
   whole change if the design, scope, behavior or safeguards change
   substantially.

For example, correcting a typo in an installation example calls for
trying the corrected command. Changing what the installer does calls
for the full suite and a review of the installation instructions too.

## Preview the guides

Edit the Markdown in the checkout. The site uses the same files you
read on GitHub. To add a guide, put it in the sidebar in
`website/zensical.toml`. Only those guides and the assets selected in
`website/build.py` go into the site.

**Reviewing a branch or a tag?** Even in a local preview, links to
skills and `example/` open GitHub’s `main`. Check those
files in the checkout you’re reviewing.

The optional site build needs Python 3.11 or later. From the top of
your checkout, put the build tools and the preview in a temporary folder.
The `doctest` step checks how the build script handles lists and quotes.
It prints nothing when it passes. A failure stops the command sequence
before the site build.

```bash
preview="$(mktemp -d)" &&
python3 -m venv "$preview/venv" &&
"$preview/venv/bin/python" -m pip install -r website/requirements.txt &&
"$preview/venv/bin/python" -m doctest website/build.py &&
"$preview/venv/bin/python" website/build.py "$preview/site/context-workbench" &&
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$preview/site"
```

If any step fails, fix it and start again with a fresh temporary
folder. Once the server starts, open `http://127.0.0.1:8000/context-workbench/`.
Check your links, lists and command examples on a narrow screen too.
Press **Ctrl+C** in the terminal to stop the server. Use a fresh output
folder for each build.

### Publishing on GitHub Pages

**Merging a guide change into `main` can publish it immediately.**
On pull requests and on pushes to `main`, a change to a top-level
Markdown file, `tutorial/README.md`, anything
under `website/` or the workflow itself triggers the build. Editing a
skill alone won’t trigger it.

The [Reader guides workflow](https://github.com/sathabbott/context-workbench/blob/main/.github/workflows/pages.yml)
builds the site on matching pull requests. It deploys only from public
`main` with publication enabled, after a matching push or a manual run.
Deployment requires a passing site build and runs independently of the
script tests.

Check the preview before merging. After a deployment, confirm it used
the intended commit and check the changed pages or assets on the
[live site](https://sathabbott.github.io/context-workbench/).

For initial publication, get the maintainer’s approval. The maintainer
selects **GitHub Actions** in
**Settings → Pages**, sets the repository variable `WORKBENCH_PAGES`
to `true` and runs **Reader guides** on `main`.
Removing the variable stops future deployments.
It leaves the published site in place.

#### Updating the publishing dependencies

**Reader guides** checks the SHA-256 digest of every wheel it installs.
`website/requirements-pages.txt` records one reviewed wheel per package
for Ubuntu 24.04 x86-64 with CPython 3.14. The Python patch version and
pip itself can still change. Local previews use `website/requirements.txt`.

1. If you change a direct dependency, edit `website/requirements.txt`
   first. Recheck the publishing list when a dependency, runner,
   architecture or Python version changes.
2. On the publishing target, download wheels into a new temporary folder.
   Use a fresh virtual environment with the target Python and resolve
   from PyPI.

   ```bash
   wheels="$(mktemp -d)" &&
   python -m pip download --no-cache-dir --index-url https://pypi.org/simple \
     --only-binary=:all: -r website/requirements.txt --dest "$wheels" &&
   python -m pip hash "$wheels"/*.whl
   ```

3. Compare the resolved package names and versions with the previous list.
   For each wheel, check the filename for the target and match its
   SHA-256 digest to the digest in PyPI's download details. Record each
   exact package pin and digest in `website/requirements-pages.txt` and
   remove entries for packages no longer needed. Keep the direct pins
   in the same order as `website/requirements.txt`.
4. In a fresh virtual environment on the publishing target, run the same
   install as the workflow, then run the doctest and build. If pip reports
   a missing wheel or a digest mismatch, stop and check the selected file
   before updating the list. Review the dependency changes and confirm
   that **Reader guides** passes on the pull request.

   ```bash
   python -m pip install --require-hashes --only-binary=:all: \
     -r website/requirements-pages.txt
   ```

## Changing the standard

1. **Write down the proposal.** What changes? Why? What must existing
   users do?
2. **Review it before implementation.** Use the other tool (Codex for a
   Claude Code proposal and vice versa) or another independent reviewer
   the maintainer chooses. Resolve findings until the reviewer agrees.
   The maintainer decides.
3. **Write any upgrade steps with the change.** Several changes can
   share one checklist. Review each change. Have the finished work
   reviewed the same way before release.

## Releases

Give the expected release impact and any required project action
separately, even if the release number is still open.
Use `none` for changes confined to this repository’s own workflow or
tests. They don’t need a Workbench release.

- **Major**
  - Stays at zero before 1.0. No compatibility promise yet. A future
    incompatible change to the [public interface](versioning.md)
    needs a major release from 1.0 on. Stop until a reviewed migration
    supports it, with owner consent, trusted instructions, a preview,
    a backup and verification.
- **Minor**
  - Start a new minor for features or required changes. State explicitly
    whether existing projects have steps to take. A checklist can cover
    several actions. Record verification only after the checks pass.
- **Patch**
  - Use a patch for compatible fixes. No project or collaborator update
    may be required.

[Compare the checkout and the project’s verified release](versioning.md).

### Preparing a release branch

1. Once the maintainer chooses what to release, create a temporary
   release branch from the reviewed source. Use `main` for compatible
   work that can ship as a patch. Use reviewed `dev` work for a minor.
   Carry forward compatible changes
   already on `main`.
2. Open the release pull request into `main`. Verify the full release
   tree and its checks. Ask the maintainer to approve the merge.
   Use a two-parent merge commit. Put `Context Workbench vMAJOR.MINOR.PATCH`
   on one line by itself in the **body**, substituting the final version
   from the changelog. Reserve that line for releases. Check the final
   message, including any copied pull request text. Never squash or rebase
   a release. A corrected release merge before tagging supersedes an
   earlier notice for the same version.
3. Verify the merged commit and any guide deployment. Get separate
   approval to [push the tag](#public-tags) and to update any live
   installation.

### Writing a release entry

- **Where to write it**
  - Add one entry per release at the top of [CHANGELOG.md](CHANGELOG.md).
    Keep released instructions as written. Collect proposed steps under
    one `## Unreleased` heading. Once development tools support the next
    minor, you can put `Software minor: v0.6` (with that minor) on
    the first nonblank line below it. Remove that line and draft notes
    when dating the release. Only then can the target change. Keep the released
    entry as the first level-two heading, before any fenced code.
- **How to format the heading**
  - The scripts read level-two release headings outside code fences.
    Use `## vMAJOR.MINOR.PATCH (YYYY-MM-DD)`. Only the newest entry may
    use `## vMAJOR.MINOR.0-rc.N (YYYY-MM-DD)` for a release candidate.
    Start N at 1 and omit leading zeros.
  - For each new entry, put `Project upgrade: required` or
    `Project upgrade: none` on the first nonblank line after the heading.
    A patch always uses `none`. Give every required minor a checklist.
  - Fenced examples don’t count. Keep free-text headings distinct
    from release headings. The checker treats `## Change 5` as an old
    release heading and stops.
  - List versions in descending numeric order. Include a patch-zero
    entry for every minor version since the baseline. Check
    [all three version lines](#which-checks-do-i-need) after editing.
    When the release decision changes, update the independent expected
    values in `tests/run-tests` and `tests/test_install_version.py`.

The oldest entry is the baseline. It lists everything a project needs to do
to record that version. The maintainer may fold old entries into a new
baseline as its own reviewed change. The entry says which versions it replaces
and `BASELINE` in `bin/workbench_changelog.py` changes with it.

### Before tagging

Before each release, check the default for `project_doc_max_bytes` in
[OpenAI’s guide to AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
Compare it with `DEFAULT_BUDGET` in `bin/workbench_scope.py`. Record
the date, source and value in the release checks in `logs/upkeep.md`.
If it changed, review the limit, tests and guides together before tagging.

### Testing a minor release privately

1. **Tag each reviewed candidate on its candidate branch.** Use a
   private annotated tag matching the heading. Keep it fixed. For a fix,
   increment N and replace the heading. Never push candidate tags or
   share candidate markers on a branch.
2. **Update every installation before recording a candidate.**
   [Verify it](skills/workbench-maintain/SKILL.md#verify-a-release)
   on every participating root. After an installation change or rollback,
   compare the full checkout with each record before resuming work.
   If the tools are earlier, stop and update them. A clean lint result
   can’t tell you whether your candidate or patch is current.
   [Compare the exact releases](skills/workbench-maintain/SKILL.md#verify-a-release).
3. **Prepare the final heading in a separate commit.** Change only the
   top release heading in that commit. Compare the full tree with the
   accepted candidate before merging and again at the commit to tag.
   After publication, verify the final release on each root. Update
   collaborators’ tools before sharing the field.

### Public tags

Use an annotated Git tag named `vMAJOR.MINOR.PATCH` on the approved
commit on `main`. Use one release tag per commit. The maintainer
approves each tag push separately.
Use Git tags only. Do not publish GitHub Releases.

From v0.6 on, use the exact notice as the annotation subject. Set `tag`
to the final version and `commit` to the verified release merge. Create
the local tag with `git tag -a "$tag" "$commit" -m "Context Workbench $tag"`.
**Before any tag push**, [check the trusted origin](versioning.md#verify-the-release-on-main).
Stay in the checkout holding the tag. Set `trusted` to the absolute
path of a separate, trusted Workbench copy with the verifier. For the
first v0.6 release use a separately reviewed copy or the command in the
[trusted guide](upgrade-v0.6.md#verify-from-v05) with the same final
arguments. The check fetches main and uses only the local tag.

```bash
python3 -IB "$trusted/bin/verify-release.py" https://github.com/sathabbott/context-workbench.git --local-tag "$tag"
```

Require exit 0, `Local tag only:` and the expected tag and commit.
After the separately approved push, repeat the public check from a
different clean checkout using the same trusted verifier and just the
URL and `"$tag"`. Require `Verified` for that tag and commit. Stop on
any mismatch.

**Keep published tags fixed.** People who fetched the original tag
can keep it even after updating their checkout. A guide correction,
site update or internal cleanup can go on `main` between releases.
If users need a corrected release, give it a new version.
