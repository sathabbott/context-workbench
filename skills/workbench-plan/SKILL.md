---
name: workbench-plan
description: Plan a piece of work in a project that uses Context Workbench, and record the plan where later sessions will find it. Use when someone asks to plan a task, break work into steps, map out what to do, or decide what comes next in a project with context files. For one person's work, not for coordinating several agents.
---

# Plan a piece of work

A plan here is short: what the work is for, how you'll know it's done, and
the steps to get there, written into the project's state file so that the
next session (in either tool) can carry on from it. The standard is
`~/.agents/context-workbench/standard.md` (*State, logs and tasks*); the
always-loaded rules still apply.

## Before planning

1. Find the context root and read its index, the state file of the area the
   work belongs to, and the last entries of its log.
2. Ask the user only what the plan depends on: the goal, what "done" looks
   like, limits (time, data, tools, what must not change), and what is out
   of scope. Use what the context files already say instead of asking again.

## Draft the plan

- **Goal:** one or two sentences.
- **Done when:** something you can check: a result, a file, a test that
  passes, a number within a range.
- **Steps:** numbered, each small enough for one session, each ending in
  something you can see (a command's output, a plot, a file). Put steps
  that need a decision from the user before the work that depends on them.
- **Open questions:** decisions only the user can make, each with your
  recommendation.
- **Risks:** what could change the plan, briefly.

Show the draft to the user and adjust it until they agree. Don't start the
work as part of planning unless they ask.

## Record it

1. In the area's `state.md`, add (or replace) one clearly labelled current
   section for the task, such as `## Current: fit the signal peak`, holding
   the goal, done-when, the steps with their status (`[ ]`, `[x]`), the next
   step and the open questions. If the plan is long (more than about forty
   lines), put it in `context/<area>/plan-<task>.md` with a header and an
   index row, and point to it from the state section.
2. Update the state file's `as-of`, and lint the paths you changed:
   `~/.agents/context-workbench/bin/context-lint <paths>`.
3. Note in the session log that the plan was made and where it is.

## While the work goes on

- Tick steps as they finish; record decisions where they belong as soon as
  they are made.
- When the plan changes, rewrite the current section so it says what is
  true now, and note the change and its reason in the log. The state file
  never collects dated updates.
- When the task is done, say so in the section and relabel it (for example
  `## Done: fit the signal peak (2026-11-12)`), or move it to the area's
  `old/` with an *Old names* row if it clutters the state file.
