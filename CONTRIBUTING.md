# Contributing

Context Workbench is pre-release: anything may change. Talk to the
maintainer before starting something large. If you have repository access,
you can open a GitHub issue.

## Making a change

1. Work on a task branch, never directly on `main`.
2. Keep tracked files shareable: no personal paths, machine names, private
   project names or email addresses, in files or in commit metadata.
3. Run the checks that cover your change: `tests/run-tests` for the
   scripts and the install script, and `bin/context-lint` (from the
   repository's top) for context files. GitHub runs both on Linux and
   macOS for every pull request; run them on your own machine first.
4. Get an independent review: someone (or a fresh agent session) who didn't
   write the change gets the requirements, the diff and the evidence from
   the checks. Fix what it finds, or say why not.
5. Once the review agrees, the change is merged into `main`; contributors
   with access can open a pull request for the maintainer to merge. Small,
   clear changes get proportionate checks.

## Changing the standard

A change to the standard's rules or behaviour starts as a written proposal:
what changes, why, and what existing users must do. The other tool (Codex
for a proposal written with Claude Code, and the other way round), or
another independent reviewer the maintainer chooses, reviews it until it
agrees, and the maintainer decides.
The finished change is reviewed the same way before release. Write the
upgrade checklist with the change whenever existing projects need to act.
Several changes can share the same checklist. Each needs its review. Add
the release entry at the top of [CHANGELOG.md](CHANGELOG.md) and keep released
upgrade instructions as written.

The oldest entry is the baseline. It lists everything a project needs to do
to record that version. The maintainer may fold old entries into a new
baseline as its own reviewed change. The entry says which versions it replaces
and `BASELINE` in `bin/workbench_changelog.py` changes with it.

## Releases

A release uses an annotated Git tag named `vMAJOR.MINOR.PATCH` on the
approved commit on `main`. There is one release tag per commit.

- **Major**
  - Stays at zero before 1.0. The rule for later major versions is open.
- **Minor**
  - Increment the minor and start at patch zero when existing projects have
    a required action. A checklist can cover several such actions. A project
    records one adoption after all applicable actions pass.
- **Patch**
  - Increment the patch when a release asks nothing new of existing projects.
    They keep their adopted version.

Add one changelog entry for each new release. The maintainer approves each
tag push in a separate step. Use Git tags only. Do not publish GitHub Releases.

[Find the checkout release and project adoption](versioning.md).
