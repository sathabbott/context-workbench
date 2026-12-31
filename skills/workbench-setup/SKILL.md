---
name: workbench-setup
description: Set up a project's context files under Context Workbench, or move an existing project onto them. Use when someone asks to set up context files, start using the Workbench in a folder or repository, make it a context root, migrate an existing project's notes and agent instructions onto the standard, or plan such a migration.
---

# Set up a project's context

A *context root* is the folder with the project’s instructions
(`AGENTS.md`, `WORKBENCH.md` and `CLAUDE.md`), `context/` for saved
work and `logs/` for session records.

First [choose the installation](#personal-and-project-installations)
and check its scope. Read *Layout* and *Headers and the index* in that
checkout’s `standard.md` before starting. The shared rules still apply.
Use its `templates/`, [script reference](../../scripts.md) and full
paths to `bin/context-init` and `bin/context-lint`. Pass the absolute
root path to lint to check the whole root.

If setup reports development software, leave verification and home
registration pending. Never record a trial as a release.

If the requested folder is home, use only [Offer home during personal installation](#offer-home-during-personal-installation).
Stop on collisions. Never inventory or migrate home, including its notes.

For other folders, [plan a migration](#migrate-an-existing-project) if
there are notes, logs or agent instructions to keep beyond a short
`CLAUDE.md`. A folder with just the unchanged project installer starter
files still uses [new root setup](#set-up-a-new-context-root). Use the
successful setup output to decide whether upgrade steps apply.

<a id="personal-mode-and-project-mode"></a>

## Personal and project installations

Use the checkout selected by the project’s instructions. Resolve skill
links there. If no installation is selected, confirm the choice with the
owner before using either one.

- **Personal installation**
  - Use `~/.agents/context-workbench`.
- **Project installation**
  - Run `pwd -P` alone at the project root. Set `project` to that
    physical path. Before running local software, check
    [placement](../../standard.md#project-placement-and-filesystem-scope).
    Match the project folder and checkout to the private record and read
    any required parent rules. For authorized first setup,
    [confirm which parent rules apply](../../getting-started.md#install-inside-one-project).
    If init comes first, pass the same `--standalone` or
    `--parent-rules RELPATH` choice to init and install.
  - Use `"$project/.agents/context-workbench"` from the project folder.
    Pass `--within "$project"` to each context script. Keep any extra
    approved `--within` options on the scripts and project installer.
    Run `--version` alone. Once wired, check with
    `"$project/.agents/context-workbench/install" --project "$project" --check`
    and those extra options.

For project wiring, tell a new user that the default is project skills only.
They can keep going without choosing directories. After wiring, use
this project’s installer with `--project "$project"` and one settings action.

- `--show-personal-skills` shows the effective list. With `[]` use project
  skills only. If you see `personal skill settings unavailable`, even
  on exit 0, the saved choice is unknown. Report that privately. Keep
  the saved settings. Stop personal lookup on a denial.
- At the user’s request, repeat `--personal-skill-dir "/absolute/directory"`
  for each directory they choose or clear the list with `--no-personal-skills`.
  Keep paths private. Never inspect a personal directory to suggest or
  validate it.

With a project installation the roots list defaults to off. If the user
chooses a private list, save it with the project installer and
`--roots-file PATH` using a permitted absolute path. Show or reset it
with `--show-roots-file` or `--reset-roots-file`.

Personal setup normally adds the absolute project path to the
[private list of known roots](../../scripts.md#the-list-of-known-roots).
Respect any saved choice. For a one-time opt-out, use `--roots-file none`
on init. A custom personal checkout can suggest a private sibling file.
Check named project folders if the list is unavailable. Only inspect
settings, memory and parent rules within the confirmed scope.

Read the registration result separately. An existing entry needs no
write. For an authorized registration retry, use the same list and scope.
If registration was disabled, denied or unavailable, keep the local
result and report the omission. Never switch lists or hand-edit one
after a denial.

If the owner’s [size budget](../../standard.md#the-size-budget) differs
from 32,768 bytes, pass `--budget-bytes N` on installation writes,
upgrade previews, lint and audit. Leave it off init, installer settings,
`--check` and `--version`.
People can also follow [Custom setup from your terminal](../../getting-started.md#custom-setup-from-your-terminal)
without a chat. Both routes call the same scripts.

Use the user's calendar day and label the time zone in new headers and
log entries. If the user chose a time zone in their personal instructions,
use it for this run of `context-init` or correct the generated date and
zone to match. Apply the choice to this project without editing the
global instructions.

## Offer home during personal installation

Offer once during the personal walkthrough. Silence or a decline leaves
home alone. Never offer it for a project installation. Use the
[home guide](../../getting-started.md#optional-home-context) and
[home checks](../../scripts.md#home-checks) before any writes.

1. Explain inheritance, possible client imports, access limits, the cost of
   upkeep and how damage can block child tasks or work without a closer
   context root. Ask about dotfile managers, sharing, external Git and
   syncing. Check only the named destinations, account identity and
   selected installation. Confirm parent rules, affected placements,
   local versions, lists, scheduled checks and both client locations.
   Defer if any reader could walk home or a path is in doubt.
2. Preview the exact files from `home_templates` in `bin/workbench_scope.py`,
   [recovery](../../getting-started.md#personal-home-setup-stopped) and
   optional registration. Keep global agent files intact. Never copy
   private settings, grants, credentials, memory or histories into home.
   Get approval for the writes. Avoid concurrent sessions or edits.
3. Run `~/.agents/context-workbench/bin/context-init --home "$HOME"`.
   Stop on failure. Never run ordinary setup or migration to recover.
   Keep the fresh setup output. Review the generated patch permission
   with the owner before the first entry. Keep the generated guidance
   intact and append any approved stricter rule after it.
   Follow [Verify a release](../workbench-maintain/SKILL.md#verify-a-release)
   with owner approval for the first entry. Without current proof,
   complete outstanding checks instead. Confirm fresh client startup.
4. Review list consumers again. Register only if safe and requested.
   Report activation, verification and registration separately.
   Stop here. The ordinary setup steps below apply to other folders.

## Set up a new context root

Only when the user asks for one. First decide with the user which kind
(standard, *Layout*):

- **a workspace context root**: a plain folder that can hold other workspaces or repositories;
  its context stays private on this machine;
- **a repository context root**: the top folder of a Git repository; its context is
  tracked and shared with everyone who can read it, so nothing private goes
  in it.

1. Run `context-init <folder>` unless it already succeeded for this setup.
   Check for exit 0 and read the `to do:` lines. Init preserves user text.
   It can complete the installer’s unchanged project starter files and
   list them under `created:`. Keep the `context root:`, `created:` and
   any `to do: Fresh setup:` lines for step 6.
   A workspace context root and its child roots can be initialized in either
   order. Keep child roots outside the workspace's `context/`, `logs/` and
   `notes/`. A repository context root must be at the top of its Git checkout and
   cannot hold another root.
2. With the user, fill in `AGENTS.md`: what the project is, its rules and
   prohibitions, any standing permissions (in the user's words, each with
   the date given and the date or event that ends it, or "indefinitely"
   only if the user explicitly confirms it), privacy (what is
   private, and where it must never go), and what is where. Keep it to
   rules and pointers; state goes into context files. For a grant enforced
   by a tool setting, record the owning entry and its scope in the
   appropriate project or global instructions, with the grant's date and
   source. Bring any needed global edit to the user.
3. Keep the exact Workbench pointer outside other managed blocks.
   If AGENTS.md already exists, [preview project setup](../../scripts.md#preview-an-upgrade)
   and install first in project mode. In personal mode, init creates
   the sibling. Have the owner review the printed pointer. Add it
   exactly as shown, preserve existing rules and rerun init to finish.
   For inline Workbench instructions check [recovery](../workbench-maintain/SKILL.md#move-to-workbenchmd)
   before any change. Keep the marker and field.
   If a `CLAUDE.md` already existed, make it `@AGENTS.md` plus Claude-only
   notes, moving everything both tools need into `AGENTS.md`.
   - **Review the version guidance.** Open *Workbench version* in the
     sibling `WORKBENCH.md` with the owner before recording the first
     release. Ask whether to allow automatic patch edits within the task and project review rules if the owner hasn’t decided.
     If the owner wants proposals instead, replace just that permission
     with approved wording, for example “Show the owner the proposed first
     line. Do not edit the version field until the owner approves that
     exact line. General permission for routine edits does not count.”
     Leave the field unrecorded until the choice is in place.
4. If there is content for it, create the first area:
   `context/<area>/state.md` from `templates/header.md`, and a table for the
   area in `context/README.md`. Use [current work](../../standard.md#current-work)
   for live records only. Leave an empty root empty.
   A session log, when one is needed:
   `logs/<topic>.md` from `templates/log.md`.
5. Lint the whole root with `context-lint <root>`. Require no output and exit 0.
6. If successful `context-init` created this root's `AGENTS.md` and `WORKBENCH.md` and
   its `Fresh setup:` target matches the current **Project upgrade
   target**, finish with [Verify a release](../workbench-maintain/SKILL.md#verify-a-release).
   Otherwise use [Upgrade a project](../workbench-maintain/SKILL.md#upgrade-a-project).
   A missing field by itself never proves a fresh start. Tell the user
   what was created, the check result and how a session will find it.

## Migrate an existing project

1. **Take stock first, change nothing.** List the instruction files
   (`AGENTS.md`, `AGENTS.override.md`, `CLAUDE.md`, nested ones), the notes
   and documents agents use, the logs, and their sizes (standard, *The size
   budget*). Note which parts of each are rules, prohibitions, standing
   permissions, state, history, and what is private. Check any relevant
   setting-backed grants and identify tool-memory locations that belong
   to this project, including any old folder it's moving from. Follow
   [Check settings and memory](../workbench-check/settings-and-memory.md)
   for the evidence and path checks. If a location looks stale or its
   project is unclear, bring it to the user before opening or moving any
   memory files. Offer to preserve useful material with its owner.
2. **Write a migration plan and agree it with the user** before moving
   anything. It says: the kind of root and its folder; the areas; where each
   existing file or section goes, under which name and status; what stays in
   `AGENTS.md`; what gets split and how; what happens to large data files;
   the *Old names* rows. Include any memory the user wants you to read or
   preserve, along with where it can go.
   Include [all live work](../../upgrade-v0.6.md#plan-the-conversion)
   and restrictions, even in finished items. Check the saved records
   with [private status](../../scripts.md#current-work) before verification.
3. **Follow the agreed plan in small steps. Lint each one.** For an
   existing Workbench root, start
   [Upgrade a project](../workbench-maintain/SKILL.md#upgrade-a-project)
   before upgrade edits. Follow
   [Move to WORKBENCH.md](../workbench-maintain/SKILL.md#move-to-workbenchmd)
   for an inline root before switching. For a new root, use `context-init`
   for missing files and follow [new root setup](#set-up-a-new-context-root)
   steps 2–3 for the instructions and import. Keep any existing version
   field until final verification. Then move state out of
   `AGENTS.md` into `context/<area>/state.md`. Give Markdown files in
   `context/` and `logs/` a header. Use the date their claims were last
   checked for `as-of`. In the index, cover every file under `context/`
   except the index itself. Keep logs out of the index. Split oversized
   files, add *Old names* rows and update references. Search for old paths
   in the authorized parts of the root and the repositories’ approved
   untracked notes. Include only the tool-memory files the user
   authorized in the plan.
4. Rules, prohibitions, privacy and standing permissions in force stay in
   `AGENTS.md`, never only in context files; every prohibition in force
   keeps its own line. A permission that covers more than this project
   belongs in the user's global instructions, never in a shared
   repository's `AGENTS.md`: bring it to the user. Keep the user's wording where it carries a decision.
   For each standing permission, the user confirms its wording and the date
   or event that ends it, or explicitly confirms that it runs indefinitely
   (standard, *Standing permissions and finished work*).
5. Lint the whole root with `context-lint <root>`. Require exit 0 and
   no output. With the user’s agreement, list an oversized checkout
   under [Third-party checkouts](../../standard.md#third-party-checkouts)
   only if it belongs to someone else and the project never changes it.
   Keep the required sentence and table. Report any other unresolved
   lint finding to the user.
6. Record the migration in the session log. Use *Upgrade a project* in
   `workbench-maintain` to complete the applicable steps and record the
   verified release. Start from the version or legacy number the root kept,
   or from the changelog baseline if it had neither. Use the migration as
   evidence. Tell the user what moved.
7. **Check registration.** If the approved list is enabled and the
   migrated root is missing, run `context-init` with the same list and
   scope. It can create missing files, so check that the migration plan
   covers them first. Read the registration result and lint any changes.
   An existing entry needs no write. If registration was disabled,
   denied or unavailable, keep the migration and report the omission.
   Never switch lists or hand-edit one after a denial.
