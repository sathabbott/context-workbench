---
name: workbench-plan
description: Plan one person's piece of work in a project that already has Context Workbench context files, and record the plan in the project's state file so later sessions can follow it. Use when someone asks to plan a task or break a piece of work into steps. Not for setting up a project or planning its move onto the Workbench (that is workbench-setup), and not for coordinating several agents.
---

# Plan a piece of work

A plan here is short: what the work is for, how you'll know it's done, and
the steps to get there, written into the project's state file so that the
next session (in either tool) can carry on from it. The standard is
`~/.agents/context-workbench/standard.md` (*State, logs and tasks*); the
always-loaded rules still apply.

## Before planning

1. Find the context root. If there is none, say so: plan in the
   conversation only, or offer to set one up with `workbench-setup`. Never
   create context files unasked.
2. Read the root's `AGENTS.md`, the index, the state file of the area the
   work belongs to, and the last entries of the log for that topic. If the
   state file already has a current plan for this task, build on it rather
   than replacing what the user agreed.
3. Ask the user only what the plan depends on: the goal, what "done" looks
   like, limits (time, data, tools, what must not change), and what is out
   of scope. Use what the context files already say instead of asking again.

## Draft the plan

- **Goal:** one or two sentences.
- **Scope:** what is in, and what is explicitly out.
- **Done when:** something you can check: a result, a file, a test that
  passes, a number within a range.
- **Steps:** numbered, each small enough for one session, each ending in
  something you can see (a command's output, a plot, a file). Choices the
  plan depends on are open questions, not steps; a decision gets a step of
  its own only when it has to wait for a result. A plan that needs more
  than about ten steps is more than one piece of work: split it, and plan
  the first part.
- **Open questions:** decisions only the user can make, each with your
  recommendation.
- **Risks:** what could change the plan, briefly.

Show the whole draft in the conversation, every part above, and write
nothing to the project yet. Say that agreeing to it accepts your
recommendations. Adjust it until the user agrees. Don't start the work as
part of planning unless they ask.

## Record it, once the user agrees

1. If the area has no `state.md` yet, create it from
   `~/.agents/context-workbench/templates/header.md` and add a row for it in
   `context/README.md`.
2. In the area's `state.md`, add (or replace) one clearly labelled current
   section for the task, such as `## Current: fit the signal peak`, holding
   what the standard asks of a current section: the task (goal and done
   when), its scope, who is doing it, the steps with their status (`[ ]`,
   `[x]`), what is next, the open questions and risks, and what to read
   before continuing. Record each open question the user accepted or
   answered as a decision with its reason (in the state file, or a
   decisions file the index lists); keep open only what they left open.
   Update the file's `as-of`.
3. Note in the topic's session log that the plan was made and where it is.
   If there is no log yet, create `logs/<topic>.md` from
   `~/.agents/context-workbench/templates/log.md`.
4. Lint the absolute paths you changed:
   `~/.agents/context-workbench/bin/context-lint <absolute paths>`. No
   output means clean.

## While the work goes on

- Tick steps as they finish; record decisions where they belong as soon as
  they are made.
- When the plan changes, rewrite the current section so it says what is
  true now, and note the change and its reason in the log. The state file
  never collects dated updates.
- When the task is done, say so in the section and relabel its heading (for
  example `## Done: fit the signal peak (2026-11-12)`), keeping its content
  as dated history. To move finished sections out of a crowded state file,
  use the `workbench-maintain` skill.
