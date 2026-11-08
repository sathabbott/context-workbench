# Contributing

Context Workbench is pre-release (0.x). Anything may change, so talk to the
maintainer before starting something large.

## Making a change

1. Work on a task branch, never directly on `main`.
2. Keep tracked files shareable: no personal paths, machine names, private
   project names or email addresses, in files or in commit metadata.
3. Run the checks that cover your change.
4. Ask for an independent review: someone (or a fresh agent session) who
   didn't write the change gets the requirements, the diff and the test
   evidence. Fix what it finds, or say why not.
5. Merge into `main` once the review agrees. Small, clear changes get
   proportionate checks.

## Changing the standard

A change to the standard's rules or behaviour starts as a written proposal:
what changes, why, and what existing users must do. The other tool (Codex
for a Claude-written proposal, Claude for a Codex-written one) reviews it
until it agrees, and the maintainer decides. The build is reviewed the same
way before release.
