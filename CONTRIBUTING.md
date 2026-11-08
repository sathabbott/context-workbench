# Contributing

Context Workbench is pre-release: anything may change. Talk to the
maintainer before starting something large; an issue on GitHub works.

## Making a change

1. Work on a task branch, never directly on `main`.
2. Keep tracked files shareable: no personal paths, machine names, private
   project names or email addresses, in files or in commit metadata.
3. Run the checks that cover your change: `tests/run-tests` for the
   scripts and the install script, and `bin/context-lint` (from the
   repository's top) for context files.
4. Get an independent review: someone (or a fresh agent session) who didn't
   write the change gets the requirements, the diff and the evidence from
   the checks. Fix what it finds, or say why not.
5. Once the review agrees, the change is merged into `main`; outside
   contributors open a pull request, which the maintainer merges. Small,
   clear changes get proportionate checks.

## Changing the standard

A change to the standard's rules or behaviour starts as a written proposal:
what changes, why, and what existing users must do. The other tool (Codex
for a proposal written with Claude Code, and the other way round), or
another independent reviewer the maintainer chooses, reviews it until it
agrees, and the maintainer decides.
The finished change is reviewed the same way before release. If existing
roots must act on it, its numbered `CHANGELOG.md` entry, with what they must
do, is written as part of the change and reviewed with it, and never edited
after release.
