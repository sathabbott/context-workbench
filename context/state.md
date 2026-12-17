---
status: active
topic: where Context Workbench stands and what comes next
as-of: 2026-12-16 · America/Chicago · separate Workbench instructions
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
  Shaped by the first real project's findings, it added the `workbench-check` skill
  with a link check in `context-lint --audit`; tightened rules for standing
  permissions and finished work (amended to allow a permission to run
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
- **Milestone 3 is done:** shipped planning across chats and task
  handoffs. It retired the prototype plugin, clarified readiness
  checks and pauses, and added a guide to
  [models and efforts](../models-and-efforts.md). Try the workflows in the
  [practice project](../tutorial/README.md#try-another-chat-or-a-step-while-youre-away).
- **Checks with the installed clients** passed on November 19 and 20, 2026:
  the tutorial end to end in Codex, and in Claude Code with a switch to
  Codex, and planning across chats in both.
- **Project installation is available** (on `main` since November 21,
  2026): the Workbench can live inside one project folder, or in a checkout
  at a path you choose, and be set up from the terminal or with
  `workbench-setup`. A project installation uses project skills only unless
  a user allows their own skill directories. Anyone using an earlier project installation reruns project install and
  its check. [Approved design](project-install-proposal.md)
- **v0.4.0** adds nested workspaces, private roots-list choices and
  [versioned upgrades](../versioning.md). A child root keeps its own state
  and log and follows the enclosing workspace's restrictions.
- **[v0.4.1](../CHANGELOG.md#v041-2026-12-14)** keeps the project upgrade
  target at v0.4.0. The scripts accept Python 3.9.25 or later. Pass any
  custom limit to [lint and audit](../scripts.md#whats-the-size-budget).
- **[v0.4.2](../CHANGELOG.md#v042-2026-12-14)** adds content review to
  comprehensive cleanup and a check of the saved copy before replacing
  a section in state. The project upgrade target stays at v0.4.0.
- **v0.5 candidate** · The [draft upgrade](../CHANGELOG.md#upgrade-to-v05)
  introduces a verified release on the first line of `WORKBENCH.md`.
  Both personal clients and each project use separate-read pointers.
  Until release, keep this repository's v0.4.0 record. Test migration
  and patch changes on disposable copies.
- The [reader guides](https://sathabbott.github.io/context-workbench/) are live.
  [Preview changes locally](../CONTRIBUTING.md#preview-the-guides). Updates
  to the guides on `main` deploy automatically.
- **Next** · Existing testers can [switch to main](../tester-migration.md)
  after the release announcement. Verify the published branch and tag
  before switching. Keep the tester branch available during migration.

## Milestones

1. **The standard works and its maintainer uses it.** The standard rewritten
   in plain language; the root, init and lint scripts; an install and
   uninstall script; a guide to adding personal rules and skills.
2. **Ready for close collaborators.** Small skills on top of the standard, a
   getting-started guide and a short tutorial for people new to LLM tools.
3. **Work with another chat.** Plan future roles, transfer existing work
   and prepare a bounded task to run while away. Check several named
   projects from one place. The optional plugin prototype was retired.
