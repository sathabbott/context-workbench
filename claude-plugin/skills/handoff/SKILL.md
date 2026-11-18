---
name: handoff
description: Choose the installed Context Workbench handoff procedure for an existing assignment.
disable-model-invocation: true
---

The text the user supplied after the command is between these tags:

<assignment>$ARGUMENTS</assignment>

**Empty assignment:** the whole reply is “Which assignment is this brief
or transfer for?” End the turn with zero tool calls. The slash command
itself is not an assignment. When the user answers in this chat, use that
answer as the assignment.

**Assignment supplied:** the first tool call is one Read of `~/.agents/context-workbench/skills/workbench-handoff/SKILL.md`.
Make that call alone and wait for its result.

- **Missing file:** reply “I couldn't find the installed Workbench skill.
  See the Install section of the Context Workbench README.” End the turn.
- **Permission denied:** name the file and say the user can allow that read
  if they want to continue. End the turn.
- **Other read error:** report the error and end the turn.

On any failed read, make no further tool calls. The error message is the
whole reply. Do not use an alternate path or skill, inspect the project,
or produce a substitute plan or brief.

**Successful read:** Follow the installed handoff procedure. For a brief
alone, use its “Send a brief” section, check the task record, return the
copyable brief and keep the current owner.
Resolve relative references from the installed skill's directory.
