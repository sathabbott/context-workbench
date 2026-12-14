# Contributing

Context Workbench is still in early development. If you’re stuck on a
step in a guide, please tell us which step, what you expected and what
you saw. Remove private paths, project names and account details before
sharing an example. With repository access you can open a GitHub issue.

Talk to the maintainer before starting a large change. If your idea
changes a rule or how the Workbench behaves, [start with a proposal](#changing-the-standard).

## Making a change

1. **Work on a task branch.** Never commit directly to `main`.
2. **Keep it shareable.** Check the diff and commit metadata for
   personal paths, machine names, private project names and email addresses.
3. **Run the checks** from the top of your checkout.

   ```bash
   tests/run-tests
   bin/context-lint
   ```

   The first command tests the installer and scripts. The second checks
   this repository’s context files and should finish silently with exit 0.
   GitHub runs both on Linux and macOS for pull requests.
4. **Get an independent review.** Give someone who didn’t write the
   change, or a fresh agent session, the requirements, diff and evidence
   from your checks. Address the findings or explain why you disagree.
   Small changes get proportionate checks.
5. **Return the reviewed change to the maintainer.** Contributors with
   access can open a pull request for the maintainer to merge once
   the review agrees.

## Preview the guides

Edit the Markdown in the checkout. The site uses the same files you
read on GitHub. To add a guide, put it in the sidebar in
`website/zensical.toml`. Only those guides and the assets selected in
`website/build.py` go into the site.

The optional site build needs Python 3.11 or later. From the top of
your checkout, put the build tools and the preview in a temporary folder.

```bash
preview="$(mktemp -d)"
python3 -m venv "$preview/venv"
"$preview/venv/bin/python" -m pip install -r website/requirements.txt
"$preview/venv/bin/python" website/build.py "$preview/site/context-workbench"
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$preview/site"
```

Open `http://127.0.0.1:8000/context-workbench/`. Check your links,
lists and command examples on a narrow screen too. Press **Ctrl+C** in
the terminal to stop the server. Use a fresh output folder for each build.

### Publishing on GitHub Pages

The **Reader guides** workflow checks changes to the guides and the
site build. Publication needs separate approval from the maintainer.
Making the repository public alone won’t publish the site.

After approval, the maintainer selects **GitHub Actions** in
**Settings → Pages**, sets the repository variable `WORKBENCH_PAGES`
to `true` and runs **Reader guides** on `main`. With those settings,
changes to the guides on public `main` deploy automatically. Pull requests
only build the site. Removing the variable stops future deployments.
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

### Writing a release entry

- Add one entry per release at the top of [CHANGELOG.md](CHANGELOG.md).
  Keep released instructions as written.
- The scripts read level-two release headings outside code fences.
  Use exactly `## vMAJOR.MINOR.PATCH (YYYY-MM-DD)`. A heading that
  looks like a release but breaks that pattern stops the check.
  Free-text headings and fenced examples are ignored.
- List versions in descending numeric order. Include a patch-zero entry
  for every minor version since the baseline.

The oldest entry is the baseline. It lists everything a project needs to do
to record that version. The maintainer may fold old entries into a new
baseline as its own reviewed change. The entry says which versions it replaces
and `BASELINE` in `bin/workbench_changelog.py` changes with it.

## Releases

Before each release, check the default for `project_doc_max_bytes` in
[OpenAI’s guide to AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
Compare it with `DEFAULT_BUDGET` in `bin/workbench_scope.py`. Record
the date, source and value in the release checks in `logs/upkeep.md`.
If it changed, review the limit, tests and guides together before tagging.

Use an annotated Git tag named `vMAJOR.MINOR.PATCH` on the approved
commit on `main`. Use one release tag per commit. The maintainer
approves each tag push separately.
Use Git tags only. Do not publish GitHub Releases.

- **Major**
  - Stays at zero before 1.0. The rule for later major versions is open.
- **Minor**
  - Increment the minor and start at patch zero when existing projects have
    a required action. A checklist can cover several such actions. A project
    records one adoption after all applicable actions pass.
- **Patch**
  - Increment the patch when a release asks nothing new of existing projects.
    They keep their adopted version.

[Find the checkout release and project adoption](versioning.md).
