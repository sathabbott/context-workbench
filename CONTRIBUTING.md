# Contributing

Context Workbench is pre-release: anything may change. Talk to the
maintainer before starting something large; an issue on GitHub works.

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
after release. A new entry goes at the top of the file.

The oldest numbered entry is the baseline: it lists everything a project
must do to record that number. The maintainer may fold the oldest changes
into a new baseline, as its own reviewed change. The baseline entry then
says what it replaces, and `BASELINE` in `bin/workbench_changelog.py`
changes with it.

## Releases

A version is an annotated Git tag on `main`, named `vMAJOR.MINOR.PATCH`.
It names what someone ran. It makes no compatibility promise.

- **Major**
  - It stays `0` before 1.0. The rule for 1.0 and later is open until a 1.0 is planned.
- **Minor**
  - Use the latest numbered change in `CHANGELOG.md` at the tagged
    commit. Change 3 gives `v0.3.x`; change 4 will give `v0.4.0`.
- **Patch**
  - Count the tags since that change: unnumbered notes, optional
    features, fixes and documentation. It restarts at 0 with each numbered
    change.
- One tag per released commit. A merge that brings in several numbered
  changes gets one tag with the highest number: changes 4 and 5 together
  give `v0.5.0`, and there is no `v0.4.0`.
- A merge that adds a numbered change is tagged when it lands. Other merges
  are tagged when the maintainer wants people to pick them up.
- The first tag is `v0.3.0`, on the reviewed commit on `main` that ships
  `install --version`, if change 3 is still the latest then. Only this tag
  lands after its numbered change instead of with it.
- Creating a tag and pushing it are two steps, and the maintainer approves
  every push.
- Tags only for now: no GitHub Releases.

`install --version` shows a checkout's version
([scripts.md](scripts.md#version)).
