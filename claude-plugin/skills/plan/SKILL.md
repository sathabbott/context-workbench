---
name: plan
description: Choose the installed Context Workbench planner to draft a plan.
disable-model-invocation: true
---

If the request is empty, ask the user what they want to plan and end the turn
without tools. When they supply the assignment, resume this command here.

**First tool call:** use Read once on `~/.agents/context-workbench/skills/workbench-plan/SKILL.md`.
Make that call alone and wait for its result.

- **Missing file:** reply “I couldn't find the installed Workbench skill.
  See the Install section of the Context Workbench README.” End the turn.
- **Permission denied:** name the file and say the user can allow that read
  if they want to continue. End the turn.
- **Other read error:** report the error and end the turn.

On any failed read, make no further tool calls. The error message is the
whole reply. Do not use an alternate path or skill, inspect the project,
or produce a substitute plan or brief.

**Successful read:** Follow the installed planner. For several chats, include
its `◆ <owning chat title> — return here` line in the draft and use the same
title in the reviewer’s return instructions.
Resolve relative references from the installed skill's directory.

User request:

$ARGUMENTS
