---
name: workbench-setup
description: Set up a project's context files under Context Workbench, or move an existing project onto them. Use when someone asks to set up context files, start using the Workbench in a folder or repository, make it a context root, migrate an existing project's notes and agent instructions onto the standard, or plan such a migration.
---

# Set up a project's context

A context root is the folder that holds a project's context: `AGENTS.md`
(rules for agents), `context/` (state, decisions, reference) and `logs/`
(what each session did). The standard is
`~/.agents/context-workbench/standard.md`; read its *Layout* and *Headers
and the index* before starting. The always-loaded rules still apply.

Scripts (always by their full path; `bin/` isn't on your PATH):
`~/.agents/context-workbench/bin/context-init <folder>` and
`~/.agents/context-workbench/bin/context-lint <absolute path>...` (a root's
folder checks the whole root). What they do and refuse, exactly:
`~/.agents/context-workbench/scripts.md`. Templates:
`~/.agents/context-workbench/templates/`. These paths assume a personal installation.
For a project installation see *Personal and project installations* below.

If the requested folder is home, use only [Offer home during personal installation](#offer-home-during-personal-installation).
Stop on collisions. Never inventory or migrate home, including its notes.

For other folders, if there are notes, logs or agent instructions beyond a short
`CLAUDE.md`, it is a migration: use *Migrate an existing project* below.

<a id="personal-mode-and-project-mode"></a>

## Personal and project installations

Use the checkout selected by the project’s instructions. Resolve links in a
skill from that checkout. The historical paths in the examples are for a
personal installation. With a project installation, run helpers from the project folder
using its own `.agents/context-workbench/bin/` and pass `--within "$project"`
to each helper. Set `project` with `pwd -P` at the root. Check the wiring
with `"$project/.agents/context-workbench/install" --project "$project" --check`.

For project wiring, tell a new user that the default is project skills only.
They can keep going without choosing directories. After wiring, use this project's installer with `--project "$project"` and exactly
one settings action. Use `--show-personal-skills` for the effective list
(`[]` means off), repeat `--personal-skill-dir "/absolute/directory"` for
every directory the person chooses, or use `--no-personal-skills` to clear
it. Replacing the list requires the user's choice. Keep its paths in
private chat. Never inspect a personal directory to suggest or validate it.

With a project installation the roots list defaults to off. If the user chooses a
private list, save it with the project installer and `--roots-file PATH`
using a permitted absolute path. Show or reset it with `--show-roots-file`
or `--reset-roots-file`. Personal installs keep their existing default
and may save a different private location. A custom personal checkout
can suggest a private sibling file. Check named project folders if the
list is unavailable and report omitted registration separately. Only
inspect settings, memory and parent rules within the confirmed scope.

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
   Keep the fresh setup output. Follow *Verify a release* including
   owner approval for the first verified field. Without current proof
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

1. Run `context-init <folder>`. It never overwrites; read its "to do" lines.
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
   - Review *Workbench version* in the sibling `WORKBENCH.md` with the owner before recording the
     first release. Ask whether to allow automatic patch edits within
     the task and project review rules if the owner hasn’t decided.
     If the owner wants proposals instead, replace just that permission
     with approved wording, for example “Show the owner the proposed first
     line. Do not edit the version field until the owner approves that
     exact line. General permission for routine edits does not count.”
     Leave the field unrecorded until the choice is in place.
3. Keep the exact Workbench pointer outside other managed blocks.
   If project init came first and kept an existing AGENTS.md, follow
   its printed marker and installer steps with the owner. In personal
   mode, if init left AGENTS.md alone, review the pair with the
   owner. Use the matching AGENTS template for the pointer and
   root-WORKBENCH.md for the sibling. Keep only the matching installation
   section and all shared checks. Preserve the original marker
   and field if present. For existing roots follow the migration in
   [workbench-maintain](../workbench-maintain/SKILL.md#move-to-workbenchmd).
   If a `CLAUDE.md` already existed, make it `@AGENTS.md` plus Claude-only
   notes, moving everything both tools need into `AGENTS.md`.
4. If there is content for it, create the first area:
   `context/<area>/state.md` from `templates/header.md`, and a table for the
   area in `context/README.md`. A session log, when one is needed:
   `logs/<topic>.md` from `templates/log.md`.
5. `context-lint <root>` must print nothing.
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
3. **Do it in small steps, linting each:** `context-init` for the missing
   pieces. Leave any existing version field in place and wait until
   the end to record a new one. Then move state out of
   `AGENTS.md` into `context/<area>/state.md`; give every Markdown file in
   `context/` and `logs/` a header (`as-of`: when its claims were last
   checked, not today unless you checked them); index every file; split what
   is over the budget; add *Old names* rows; update references to moved
   files. Search the root, the repositories' untracked notes, and any
   tool-memory files included in the agreed plan for the old paths.
4. Rules, prohibitions, privacy and standing permissions in force stay in
   `AGENTS.md`, never only in context files; every prohibition in force
   keeps its own line. A permission that covers more than this project
   belongs in the user's global instructions, never in a shared
   repository's `AGENTS.md`: bring it to the user. Keep the user's wording where it carries a decision.
   For each standing permission, the user confirms its wording and the date
   or event that ends it, or explicitly confirms that it runs indefinitely
   (standard, *Standing permissions and finished work*).
5. `context-lint <root>` prints nothing. A checkout of someone
   else's repository whose instructions are over the budget can be listed
   under *Third-party checkouts* with the user's agreement (standard,
   *Third-party checkouts*). Any other problem you can't fix goes to the
   user, never around the lint.
6. Record the migration in the session log. Use *Upgrade a project* in
   `workbench-maintain` to complete the applicable steps and record the
   verified release. Start from the version or legacy number the root kept,
   or from the changelog baseline if it had neither. Use the migration as
   evidence. Tell the user what moved.
7. If registration is enabled, let `context-init` register the root with
   the same list and scope used at setup. An existing entry needs no write.
   If the list was disabled, denied or unreadable, keep the migration
   result and report registration separately. Never fall back to another
   list or hand-edit one after a denial.
