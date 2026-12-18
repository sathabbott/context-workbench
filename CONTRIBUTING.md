# Contributing

Use this guide to report a problem, check a change and get it reviewed.
If you’re stuck on a step, tell us which step, what you expected and what
you saw. Remove private paths, project names and account details before
sharing an example. If you have access, [open a GitHub issue](https://github.com/sathabbott/context-workbench/issues).

Talk to the maintainer before starting a large change. If your idea
changes a rule or how the Workbench behaves, [start with a proposal](#changing-the-standard).

## Making a change

1. **Work on a task branch.** Never commit directly to `main`. Agree on
   the problem you want to solve and what can wait. Would anyone need
   to update an existing project? Check the [release rules](#releases)
   even if you haven’t picked a release yet.
2. **Keep it shareable.** Before each push, check the diff and commit metadata for
   personal paths, machine names, private project names and email addresses.
3. **[Check your change](#which-checks-do-i-need).** Run the commands
   from the top of your checkout.
4. **Get an independent review.** Give someone who didn’t write the
   change, or a fresh agent session, the requirements, diff and results
   for the commit you want reviewed. Address the findings or explain
   why you disagree.
5. **Return the reviewed change to the maintainer.** Explain what
   changes for users, why and what they need to do. Include any
   trade-offs and checks you couldn’t run. If you have access, you can
   open a pull request. The maintainer merges once the reviewer agrees and
   the applicable checks pass. For guide or site changes,
   [check what will publish](#publishing-on-github-pages) before merging.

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
    and both lines of [`./install --version`](versioning.md#1-check-your-workbench).
    Before tagging, the checkout can still show the previous tag plus
    commits. The project upgrade target should already be correct.

GitHub runs the full suite and lint on Linux and macOS for pull requests.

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
skills and `tutorial/make-data.py` open GitHub’s `main`. Check those
files in the checkout you’re reviewing.

The optional site build needs Python 3.11 or later. From the top of
your checkout, put the build tools and the preview in a temporary folder.
The `doctest` step checks how the build script handles lists and quotes.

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

**Merging a guide change can publish it immediately.** On pull requests
and pushes to `main`, a change to a top-level Markdown file,
`tutorial/README.md`, `tutorial/spectrum.svg`, anything under
`website/` or the workflow itself triggers the build. Editing a skill
alone won’t trigger it.

On a matching pull request, the
[Reader guides workflow](https://github.com/sathabbott/context-workbench/blob/main/.github/workflows/pages.yml)
builds the site without publishing it. On a matching push to public
`main` with publication enabled, it deploys after its own build
passes, independently of the script tests.
Check the preview before merging. Afterward, confirm the deployment
used the intended commit and check the changed pages or assets on the
[live site](https://sathabbott.github.io/context-workbench/).

For initial publication, get the maintainer’s approval. The maintainer
selects **GitHub Actions** in
**Settings → Pages**, sets the repository variable `WORKBENCH_PAGES`
to `true` and runs **Reader guides** on `main`.
Removing the variable stops future deployments.
It leaves the published site in place.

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

- **Major**
  - Stays at zero before 1.0. The rule for later major versions is open.
- **Minor**
  - Increment the minor and start at patch zero when existing projects have
    a required action. A checklist can cover several such actions. A project
    records one verified release after the applicable steps and checks pass.
- **Patch**
  - Increment the patch when no project upgrade or collaborator update
    is required. Successful verification can advance the recorded patch.

[Compare the checkout and the project’s verified release](versioning.md).

### Writing a release entry

- **Where to write it**
  - Add one entry per release at the top of [CHANGELOG.md](CHANGELOG.md).
    Keep released instructions as written. Collect proposed steps under
    one free-text `## Unreleased` heading. When preparing the release,
    remove draft-only notes and replace the heading with a dated release
    heading. That’s when the upgrade target can change.
- **How to format the heading**
  - The scripts read level-two release headings outside code fences.
    Use `## vMAJOR.MINOR.PATCH (YYYY-MM-DD)`. Only the newest entry may
    use `## vMAJOR.MINOR.0-rc.N (YYYY-MM-DD)` for a release candidate.
    Start N at 1 and omit leading zeros.
  - Fenced examples don’t count. Keep free-text headings distinct
    from release headings. The checker treats `## Change 5` as an old
    release heading and stops.
  - List versions in descending numeric order. Include a patch-zero
    entry for every minor version since the baseline. Check
    [both version lines](#which-checks-do-i-need) after editing.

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

**Keep published tags fixed.** People who fetched the original tag
can keep it even after updating their checkout. A guide correction,
site update or internal cleanup can go on `main` between releases.
If users need a corrected release, give it a new version.
