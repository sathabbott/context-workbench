---
name: workbench-help
description: Explain Context Workbench and answer questions about using it, such as what context files are for, where something belongs (a note, a comparison, a rule, a decision, a result, someone else's document, a personal preference), how a new session picks up, and which Workbench skill or document to use. Use whenever someone asks how the Workbench works or where to put something, even when the always-loaded rules seem to answer it.
---

# Help with the Workbench

Answer in plain words, for someone who may be new to AI coding agents.
Don't change any files while helping unless the user asks; then use the
skill that fits (below).

## Where the answers are

Explain installation and context root choices separately. For home use
[optional home context](../../getting-started.md#optional-home-context)
and [troubleshooting](../../getting-started.md#personal-home-setup-stopped).

Read these files in the installation the project selects. For a personal
installation, use `~/.agents/context-workbench/`. For a project installation,
use the project’s `.agents/context-workbench/` and stay out of the home folder.

- `getting-started.md`, for newcomers: what the tools are, the install
  walkthrough with what you should see, a first project, the daily routine,
  and the manual setup using the same scripts in a terminal (see
  [project installation](../workbench-setup/SKILL.md#personal-and-project-installations)).
- `use-it.md`: one everyday task from first question to finished slide, and what to ask.
- `tutorial/README.md`: short exercises for a second opinion, a handoff and an unattended step.
- `README.md`: what the Workbench is; install, update, check, uninstall.
- `standard.md`: the standard itself. Start with *Principles*, *Layout*
  and *Headers and the index*.
- `make-it-yours.md`: personal rules, including time zone and direct-only decisions.
- `chat-planning.md`: how to choose chats, carry a review back and retire an assignment.
- `models-and-efforts.md`: a starting model and effort for your plan, the presets and settings by chat role.
- `templates/WORKBENCH.md` contains the shared personal installation rules. A project installation puts its managed rules in the project’s `WORKBENCH.md`.
- `scripts.md`: exactly what each script does.
- `versioning.md` explains which version you ran and whether a project needs an upgrade.
- `CHANGELOG.md` lists release notes and project upgrade steps.
- `upgrade-v0.6.md` covers the one-time update from v0.5 and recovery.

Read the section you need before answering, and point the user to it.
When you point to a place in this project (a file or a section), check
that it exists; if it doesn't, say what to create.

## Where does it go?

| You have… | It goes in |
|---|---|
| A rule, prohibition or privacy limit for agents in this project | The root's `AGENTS.md` |
| A standing permission (something agents may do without asking each time) | For a project grant, use the root’s `AGENTS.md`. Keep the user’s words, scope, conditions, grant date if known and ending date or event. For an indefinite grant require explicit confirmation and the [dated marker](../../standard.md#standing-permissions-and-finished-work). Follow that section for unknown dates and settings. |
| Where things stand now, the next step | `context/<area>/state.md` (one current section per task) |
| A decision | The state file of its area (or a decisions file the index lists), as soon as it is made |
| A result (a number, a plot) | The task's current section in the state file, pointing to the file that holds it |
| Reasoning, evidence, a comparison | A file in `context/<area>/` (or its `reference/` folder) with `status: reference` |
| What a session did | `logs/<topic>.md`, appended at the end |
| A finished task | Its section stays in the state file, relabelled as done, with its date; when the file gets crowded, `workbench-maintain` moves it to `old/` |
| A file that is replaced | `status: history` and `superseded-by`; to `old/` with an *Old names* row if it moves |
| Someone else's paper, copied documentation, a checkout of their code | Outside `context/` and `logs/`, unchanged; your notes about it in `context/` with `status: reference` |
| Your own private notes | `notes/` (in a workspace context root only; never in a repository) |
| A preference for all your projects | Your [configured personal instruction files](../../make-it-yours.md#where-things-go), outside the marked Workbench blocks |

## How a new session picks up

The agent reads each required `WORKBENCH.md` separately in full before
requesting task data. Ask [workbench-refresh](../workbench-refresh/SKILL.md)
to save the current task before you stop. A fresh session follows the
project’s startup checks, reads the index and your task’s section,
respects holds and checks recent log entries before naming the next step.

## Other skills

- `workbench-setup`: set up a project's context, or move an existing
  project onto it.
- `workbench-plan`: draft, save or check readiness. A readiness question
  changes no files. Explicit unattended preparation saves even a blocked
  plan where safe. Starting needs its own instruction.
- `workbench-roles`: follow an assigned role. A request to start a named
  step accepts just that step. Check its owner and any open choices.
- `workbench-handoff`: brief another chat or transfer an existing assignment.
  A pending transfer stays paused when the user opens a new session.
- [workbench-check](../workbench-check/SKILL.md) checks the requested
  scope without editing. For files only, check the named projects
  separately and skip installation checks. Required startup checks still
  apply. Check home separately. For a multi-project audit that includes
  installations, use the named folders or the selected private list.
  Explain gaps and return proposed repairs to each owner.
- `workbench-refresh`: save where things stand before stopping or starting
  a fresh session, and pick up in the new one.
- `workbench-maintain`: reorganise, split or slim a project's context,
  retire finished work, end a standing permission, upgrade the project,
  or verify a Workbench release.
