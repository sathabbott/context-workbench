---
name: plan
description: Choose the installed Context Workbench planner to draft a plan.
disable-model-invocation: true
---

If the request below is empty, ask what the user wants to plan and wait.

Read `~/.agents/context-workbench/skills/workbench-plan/SKILL.md` in the
current user's home. Follow that skill for the request. Resolve its
relative links from the installed skill's directory. For a multi-chat
draft, include the planner's `◆ <accountable chat title> — return here`
line in the reply. Use the same title in the plan and the reviewer's return
instructions. If a task record already names the owner and the user wants
that chat to keep the work, use its recorded name throughout.

If you cannot read the skill, stop and report the reason. For a missing
installation, point to the Install section of the Context Workbench README.
For denied access, let the user decide whether to allow the read.

User request:

$ARGUMENTS
