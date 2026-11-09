---
status: active
topic: where Context Workbench stands and what comes next
as-of: 2026-11-09
read-when: first, at the start of work in this repository
superseded-by: —
---

# Context Workbench: state

## Now

- **Milestone 1 is done:** the standard, the rules, the scripts and tests,
  install, the guide to personal rules and skills; the maintainer's own
  setup runs on the Workbench.
- **Working on:** milestone 2, ready for close collaborators. Done: install
  handling several skills, the `workbench-setup`, `workbench-plan` and
  `workbench-help` skills, a getting-started guide and a tutorial skeleton.
  Shaped by the first real project's findings: the `workbench-check` skill
  with a link check in `context-lint --audit`; change 1 (standing
  permissions and finished work), which this repository adopted (its
  `AGENTS.md` has no standing permissions, and every prohibition in force
  has its own line); and the `workbench-maintain` skill, which took over
  the rest of `context-files` (now retired).
  The `workbench-refresh` skill saves where things stand before a session
  stops or a long conversation starts fresh, and picks up in the new one.
- **Tutorial run:** a first headless run as a newcomer reached the fit in
  Claude Code and Codex, switching tools halfway. Its fixes: the newcomer
  makes the Python environment, a plan is shown whole and recorded only
  once agreed (agreeing accepts its recommendations), the tidy and help
  steps ask specific questions, and the guide checks the Python that
  Codex's login shell finds.
- **Next:** a second run through the tutorial in both tools, then
  milestone 2's handback.

## Milestones

1. **The standard works and its maintainer uses it.** The standard rewritten
   in plain language; the root, init and lint scripts; an install and
   uninstall script; a guide to adding personal rules and skills.
2. **Ready for close collaborators.** Small skills on top of the standard, a
   getting-started guide and a short tutorial for people new to LLM tools.
3. **Later.** Several agents working together (owners, succession), an
   optional Claude Code plugin, broader sharing.
