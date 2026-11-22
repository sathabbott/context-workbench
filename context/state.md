---
status: active
topic: where Context Workbench stands and what comes next
as-of: 2026-11-22 · America/Chicago · change 3; project installation, version tags, newest-first CHANGELOG; first testers started
read-when: first, at the start of work in this repository
superseded-by: —
---

# Context Workbench: state

## Now

- **Milestone 1 is done:** the standard, the rules, the scripts and tests,
  install, the guide to personal rules and skills; the maintainer's own
  setup runs on the Workbench.
- **Milestone 2 is done:** ready for close collaborators. Install links
  every skill; the `workbench-setup`, `workbench-plan` and `workbench-help`
  skills, a getting-started guide and a tutorial came first.
  Shaped by the first real project's findings: the `workbench-check` skill
  with a link check in `context-lint --audit`; change 1 (standing
  permissions and finished work, amended to allow a permission to run
  indefinitely when the user explicitly confirms it), which this
  repository adopted (its `AGENTS.md` has no standing permissions, and every prohibition in force
  has its own line); and the `workbench-maintain` skill, which took over
  the rest of `context-files` (now retired).
  The `workbench-refresh` skill saves where things stand before a session
  stops or a long conversation starts fresh, and picks up in the new one.
- **Tutorial runs:** two headless runs as a newcomer, each in both tool
  orders, reached the fit in Claude Code and Codex. The first run's fixes:
  the newcomer makes the Python environment, a plan is shown whole and
  recorded only once agreed (agreeing accepts its recommendations), the
  tidy and help steps ask specific questions, and the guide checks the
  Python that Codex's login shell finds. In the second, every request the
  tutorial ties to a skill used that skill, in both tools; its fix:
  `context-init` counts a `.claude` folder holding only Claude Code's
  settings as a new project, and setup upgrades whenever `context-init`
  says the checkpoint is missing.
- **Milestone 3 is done:** change 2 shipped planning across chats and task
  handoffs. Change 3 retires the prototype plugin, clarifies readiness
  checks and pauses, and adds a guide to
  [models and efforts](../models-and-efforts.md). Try the workflows in the
  [practice project](../tutorial/README.md#try-another-chat-or-a-step-while-youre-away).
- **Checks with the installed clients** passed on November 19 and 20, 2026:
  the tutorial end to end in Codex, and in Claude Code with a switch to
  Codex, and planning across chats in both.
- **Project installation is available** (on `main` since November 21,
  2026): the Workbench can live inside one project folder, or in a checkout
  at a path you choose, and be set up from the terminal or with
  `workbench-setup`. A project installation uses project skills only unless
  a user allows their own skill directories. It is an unnumbered note:
  existing roots have nothing to do, except that anyone who tried an
  earlier project installation reruns project install and its check
  ([CHANGELOG](../CHANGELOG.md#note-installing-inside-a-project-2026-11-20),
  [approved design](project-install-proposal.md)).
- **Versions:** a release is an annotated tag `v0.N.P`, where N is the
  latest numbered change, and `install --version` prints a checkout's
  version and change. An unnumbered note: existing roots have nothing to
  do ([Releases](../CONTRIBUTING.md#releases),
  [the command](../scripts.md#version)).
- **CHANGELOG:** newest first, ending at the baseline, change 3. One
  reader, `bin/workbench_changelog.py`, serves `context-lint`,
  `context-init` and `install`. Projects at change 3 have nothing to do.
- **Next:** the first outside testers are trying the tutorial and using
  the Workbench in their own projects, before wider sharing.

## Milestones

1. **The standard works and its maintainer uses it.** The standard rewritten
   in plain language; the root, init and lint scripts; an install and
   uninstall script; a guide to adding personal rules and skills.
2. **Ready for close collaborators.** Small skills on top of the standard, a
   getting-started guide and a short tutorial for people new to LLM tools.
3. **Work with another chat.** Plan future roles, transfer existing work
   and prepare a bounded task to run while away. Check several named
   projects from one place. The optional plugin prototype was retired in
   change 3.
