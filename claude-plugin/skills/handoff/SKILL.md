---
name: handoff
description: Choose the installed Context Workbench handoff procedure for an existing assignment.
disable-model-invocation: true
---

If the request below is empty, ask which assignment the user wants help
handing off and wait.

Read `~/.agents/context-workbench/skills/workbench-handoff/SKILL.md` in
the current user's home. Follow that skill for the request. Resolve its
relative links from the installed skill's directory. For a brief alone,
use the skill's “Send a brief” section. Ground the brief in the current
task record when available. Sending a brief keeps the current owner.
Finish with the copyable brief and stop there unless the user asks for
a separate action.

If you cannot read the skill, stop and report the reason. For a missing
installation, point to the Install section of the Context Workbench README.
For denied access, let the user decide whether to allow the read.

User request:

$ARGUMENTS
