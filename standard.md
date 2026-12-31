# The Context Workbench standard

Use this page to find out what belongs where, which instructions
apply and how a new chat can pick up a project. A conversation can
lose detail or end. Someone opening the folder tomorrow should still
be able to tell what you decided, what you checked and what’s next.

- **Setting up for the first time?**
  - [Getting started](getting-started.md) walks you through it.
    To see the file format, read [Principles](#principles),
    [Layout](#layout) and [Headers and the index](#headers-and-the-index).
- **Checking a particular rule?**
  - The [shorter instructions](templates/WORKBENCH.md) tell the agent when
    to consult this standard. A [pointer](#which-instructions-go-in-the-root)
    tells the agent which file to open. [Scripts](scripts.md) describes the checks.

| To find out how to… | Go to |
|---|---|
| Choose a context root | [Layout](#layout) |
| Check which root and instructions apply | [How an agent finds the root](#how-an-agent-finds-the-root) |
| Write a header, index a file or map an old name | [Headers and the index](#headers-and-the-index) |
| Record current work or add a log entry | [State, logs and tasks](#state-logs-and-tasks) |
| Move a task to a different chat | [Transfer a task](#transfer-a-task) |
| Verify a relayed decision | [Decisions carried between chats](#decisions-carried-between-chats) |
| Record a standing grant or retire rules | [Standing permissions](#standing-permissions-and-finished-work) and [Finished work](#finished-work) |
| Keep a source, checkout or snapshot of instructions | [Other people's material](#other-peoples-material) and [Frozen instruction copies](#frozen-instruction-copies) |
| Check or split files near Codex's size limit | [The size budget](#the-size-budget) |
| Find what an update installed and what a project needs to do | [What the Workbench installs](#what-the-workbench-installs) and [Project upgrades and verification](#project-upgrades-and-verification) |

## Principles

1. **Write down what you’ll need tomorrow.** Compaction shortens a
   conversation and can drop details, whether it happens automatically
   or on request. Record settled decisions, state and lessons as soon
   as they’re settled. Keep them apart from guesses. After compaction
   or a handoff, reread the relevant state file. A chat summary
   can miss a change.
2. **Read in layers.** Follow the [startup checks](#how-an-agent-finds-the-root)
   in order. Read the whole index, in parts if needed. For other context
   files and logs, request the seven-line header first. Wait for it
   before requesting the section you need. Follow links to the original
   source when you need it.
3. **Keep one copy of each fact.** Point to it. Copies drift apart.
4. **Say how far to trust a file.** Its header gives the `status`,
   `as-of` date and `superseded-by` field.
5. **Keep state and history separate.** Reread the state file just before
   editing it. Update only your section as things change. Append entries
   to a log. Keep dated “UPDATE” paragraphs out of state files and `AGENTS.md`.
6. **Keep the rules together.** `AGENTS.md` holds rules, prohibitions,
   privacy, standing permissions and pointers. Project state belongs
   in the state file. A prohibition or permission still in force must
   be in the instructions the agent loads. When the user retires
   finished work’s rules, a [short prohibition](#finished-work)
   takes their place.
7. **Check each change while it’s fresh.** After editing context files, logs or
   [covered instruction files](templates/WORKBENCH.md), run `context-lint`.
   Pass the absolute paths that changed, including old paths after moves
   and deletions. A clean check exits 0 and prints nothing. Workbench
   installs no hook to do this for you.

## Layout

An *installation* is the copy of Context Workbench that supplies the
standard, rules, scripts, templates and skills. One installation can
serve several context roots. A *personal installation* is available
across your account. A *project installation* is configured for use
within one project.

A *context root* is a folder with a recognized `context/README.md`.
It owns its context, decisions and logs. Choose its type by who should
see those records. A project is the work you do and may span folders.

- **Workspace context root**
  - Choose a plain folder outside Git for private context, decisions, logs
    and notes. Check who can read the folder on this machine. It can contain
    workspace and repository context roots.
- **Repository context root**
  - The top of a Git repository. Track its context and instructions and
    share them with collaborators. It cannot contain another context root.

The two choices are independent. Either [installation](#what-the-workbench-installs)
supports either type of context root.

| Installation | Workspace context root | Repository context root |
|---|---|---|
| Personal | Private folder served by your account tools | Shared checkout served by your account tools |
| Project | Private folder served by the project's tools | Shared checkout served by the project's tools |

The diagrams use a personal installation. With a project installation
the tools live at `.agents/context-workbench` in the confirmed project
folder. The same ownership rules apply.

<a id="private-workspace"></a>

### Workspace context root

Use a plain folder for private context, local paths and private rules.
It can hold smaller workspaces and Git repositories. In this example,
`analysis/` is a repository with its own tracked `AGENTS.md`.

```
my-project/
  AGENTS.md
  WORKBENCH.md
  CLAUDE.md
  context/
    README.md
    <area>/
      reference/
      old/
    old/
  logs/<topic>.md
  notes/
  analysis/ ...
```

<a id="shared-repository"></a>

### Repository context root

Use the top of a Git repository when the context belongs with the code.
Keep the tracked files suitable for everyone with access.

```
my-repo/
  AGENTS.md
  WORKBENCH.md
  CLAUDE.md
  context/README.md ...
  logs/<topic>.md
```

Both layouts use `AGENTS.md` for project rules and the Workbench pointer.
The first line of `WORKBENCH.md` names the root. Use `.` in a repository.
`CLAUDE.md` imports `@AGENTS.md` and adds any Claude-only instructions.

Use `context/README.md` to index state and topic files, including evidence
in `reference/` and history in `old/`. Decisions take precedence over
reference material. Append session entries to `logs/`, newest last.
Keep private writing in the workspace’s `notes/`, outside Git.

### Which folder owns the task?

Say you keep private notes in `my-project/`. Your collaborators clone
`my-project/analysis/`, a Git repository with its own context.

| Where the work belongs | Use this state and log |
|---|---|
| The shared analysis | The ones inside `analysis/` |
| The workspace context root | The ones in `my-project/` |

Each file belongs to its nearest context root. The rules, prohibitions and
privacy limits of all enclosing workspaces still apply. A collaborator who
clones `analysis/` gets only what you tracked.

Initialize the workspace and its child roots in either order. Keep
children outside each root’s `context/`, `logs/` and `notes/`. A workspace
context root can contain child roots.

### Home as a workspace context root

Opt in only during [personal setup](getting-started.md#optional-home-context).
The ordinary workspace rules apply with these limits.

- **Use the nearest context root.** For a linked worktree with no closer
  context root, check its main checkout before falling back to home.
  Stop on unavailable required metadata. Read applicable parent
  instructions and restrictions at any depth. Routine child work never
  retrieves the home index body, topics, decisions or logs. Discovery
  can check the index header.
- **Record work where it belongs.** When home owns the task, record
  settled decisions, state changes and lessons automatically. A general
  explanation alone needs no entry. Advice becomes a decision when
  accepted. A project keeps its own records, with no second log at home.
- **Look up personal context only on request from another context root.**
  In a private session using a personal installation, check the named
  home, both assignments, permissions, holds and versions. Read only
  the needed indexed sections. Keep lookup read-only, including deferred
  verification edits. Never put private details or paths into shared
  text, commits or review drafts. Global rules and grants stay in the
  configured client files.
- **Keep project installations in scope.** Apply restrictions already
  loaded by the client and the confirmed in-project parent rules.
  Never follow a home pointer or look up personal context through a
  project installation. Stop if required instructions are unavailable.
- **Bound every home check.** Use only the three home instruction files,
  `context/` and `logs/`. Check the `notes/` boundary without entering it.
  Never enumerate home, search for checkouts, or follow links outside
  the managed files. Check children and global wiring separately.
  Other local instruction files with only home above them have no
  Workbench lint duty. [Script behavior](scripts.md#home-checks)

### Which instructions go in the root?

The *marker* is the first line of `WORKBENCH.md`. It names the root and the
standard. The *pointer* in `AGENTS.md` tells the agent to read the sibling
`WORKBENCH.md`. Before migration, use an inline marker in `AGENTS.md` only
if both the pointer and managed `WORKBENCH.md` are absent. Stop on a broken
pair. Keep the marker out of `CLAUDE.md`.

Suppose you verified v0.5.2 in a workspace with a personal installation.
Use your workspace’s absolute path in place of `<absolute path>`.

```text
Context root: <absolute path> · standard: ~/.agents/context-workbench/standard.md · verified v0.5.2
```

- **`Context root:`**
  - Use the workspace’s absolute path or `.` at the top of a repository.
- **`standard:`**
  - Personal installation · `~/.agents/context-workbench/standard.md`
  - Project installation · `.agents/context-workbench/standard.md`,
    relative to the folder containing this `WORKBENCH.md`.
- **`verified`**
  - Record the [latest verified release](#project-upgrades-and-verification) last,
    as ` · verified vMAJOR.MINOR.PATCH` or, for a private release candidate,
    ` · verified vMAJOR.MINOR.0-rc.N`. Omit it until the checks pass.
    Keep any earlier field until the upgrade is complete.

Keep the project's own rules in `AGENTS.md`.

- **`WORKBENCH.md`**
  - Follow the exact pointer in `AGENTS.md`. Read the sibling separately
    and wait for its complete result before requesting task data. Repeat
    after compaction. A link alone does not load its contents. Apply
    enclosing restrictions too. Never guess a missing or hidden pointer.
  - Keep local restrictions and patch permission with the marker.
    For personal use, read the trusted installation’s `templates/WORKBENCH.md`
    in full once per startup and again after compaction. Short instructions
    require its *Personal startup* section, even before the field changes.
    With a project installation keep the scoped managed rules in the
    project. Never use a home pointer to fill a gap.

- **`AGENTS.md`**
  - Put the rules, prohibitions, privacy limits, standing permissions
    and pointers here. Keep procedures and background in context files.
- **`CLAUDE.md`**
  - Keep one in each root. Use `@AGENTS.md` to import the same rules
    Codex reads. Add anything only Claude needs below that line.
  - By default, Claude Code’s [direct support for `AGENTS.md`](https://code.claude.com/docs/en/memory)
    applies only when it finds no `CLAUDE.md`, `.claude/CLAUDE.md` or
    `CLAUDE.local.md` in the working folder or above it. A workspace’s
    `CLAUDE.md` can therefore keep the repository’s `AGENTS.md` from
    loading. That’s why each root needs its own import.

An agent creates `context/` only when you ask.

## How an agent finds the root

For a workspace context root, open the session at the root. Here’s what each
tool can load from the folder you choose.

- **Claude Code**
  - It loads `CLAUDE.md` from the working folder upwards, and from
    subfolders as it works there. A personal installation uses a pointer
    in your Claude Code home. A project installation uses the project’s
    `CLAUDE.md` import of `AGENTS.md`.
  - When you start below the root, that import points outside the
    working folder. On the first interactive terminal session with
    [external imports](https://code.claude.com/docs/en/memory), Claude Code
    asks whether to allow them for the project. If you decline, they stay off.
- **Codex**
  - It loads project instructions from the top of the project as Codex
    identifies it (usually the Git checkout) down to the working folder.
    If Codex finds no project, it checks just the working folder for project instructions.
    A nonempty `AGENTS.override.md` takes precedence over
    `AGENTS.md` in the same folder.
  - The Workbench adds a marked block to `AGENTS.md` in your Codex home
    for a personal installation. Each project keeps its own pointer.
    [How Codex chooses instruction files](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

1. **Select the installation.** Follow each applicable pointer first.
   At a context root, use the `standard:` field in its
   [marker](#which-instructions-go-in-the-root). A project's managed
   rules can select the project installation before it has a root.
   Project installation takes precedence over the home pointer.
   Personal and parent restrictions still apply.
   - Inspect only the selected installation before running it. For a
     project installation run `pwd -P` alone first. Resolve
     `.agents/context-workbench` from the physical folder holding the
     project instructions, even from a subfolder. Confirm
     [placement](#project-placement-and-filesystem-scope) and read
     the applicable parent rules before running local software.
   - If you confirm the installation is absent, recommend and offer
     setup. Continue ordinary work under available instructions. If
     present, confirm a regular `templates/WORKBENCH.md` before running
     the tools. Stop if support is uncertain. With a personal
     installation, read that file in full too, unless you already have
     since startup or compaction. A broken link or denied check cannot
     establish absence. Never switch installations or bypass a required
     check or restriction.
2. **Find the task’s root.** Use the trusted `bin/context-root` and
   task folder by absolute path. Both v0.6 installation modes use
   [`--chain`](scripts.md#context-root-dir) to find all roots in one call. A child
   root owns its own state and logs even when the enclosing root’s
   instructions are loaded. For a project installation pass
   `--within DIR` with the physical path of the project instructions’
   directory. Keep the absolute path it prints. A linked worktree
   outside any root can resolve to the root of its main checkout
   when the necessary metadata and checkout are available. An unrooted
   submodule can reach that checkout through its verified containing
   repository. Never search upwards from a Git metadata folder. Stop on
   failure or a missing declared root. Success with no output and no
   declared root means there’s no root to check.
3. **Read enclosing workspace instructions.** With the earlier numbered
   personal instructions, run `context-root` again on the root’s parent.
   For a repository context root use the parent of the main checkout.
   Repeat for each enclosing root until the command succeeds with no
   output. With a project installation, use the confirmed permitted
   parent source described below. Read the applicable rules from
   outermost to innermost. Use `AGENTS.override.md` where applicable and
   read the selected root’s `AGENTS.md` and required `WORKBENCH.md`.
   Child restrictions can add to the applicable parent restrictions.
   If a required source is unavailable, report it and pause work
   that needs it.
4. **Repository instructions.** Before working in a repository whose
   instructions it doesn't have, the agent reads that repository's
   `AGENTS.override.md` if there is one, otherwise its `AGENTS.md`.
   At a root with a Workbench pointer, even an empty
   `AGENTS.override.md` beside it stops Workbench discovery.
   Preserve any required rules and resolve the conflict with the owner.
   For a task root, read the whole index. Request the assignment file’s
   seven-line header alone and wait for it before requesting the
   relevant section. Check ownership, holds and pending transfers.
5. **Compare versions.** Run the selected installer alone by absolute
   path. Use [`--compatibility ROOT`](scripts.md#version) for personal
   installations or `--project DIR --compatibility` with the approved
   scope for project installations. Use the task root’s own placement
   and marker. Stop on a conflicting installation. Earlier rules may
   require `--version`.
   Follow [Project upgrades and verification](#project-upgrades-and-verification)
   for each task root at startup and after compaction. Wait for each result before
   the next step. Request task data, even a CSV header, only after the
   required placement and version checks finish. If a required check is missing, pending,
   failed, denied or inconclusive, stop those reads and report it.
   Do not offer to skip it.
   Recheck if the checkout or marker changes and for deferred edits.

`context/` and `logs/` always mean the root's.

### Project placement and filesystem scope

- **Confirm placement before project setup**
  - Check which parent rules apply here. Choose `--standalone` only if
    none apply. Otherwise pass `--parent-rules RELPATH` with the
    project-relative path to a readable, self-contained file of current
    rules inside the project. Use a path without `..`. A copied
    Workbench pointer cannot establish the parent rules.
  - *Placement* records the project’s physical path, the Workbench
    checkout and your parent rules choice. A workspace context root
    keeps it in its private `WORKBENCH.md`. A Git checkout keeps it in
    the ignored `.agents/context-workbench-local.md`.
- Confirm placement separately for every fresh clone, linked worktree or
  move, including when the repository's `.` marker is still correct. A
  missing or mismatched record leaves parent-dependent operations
  unavailable until placement is confirmed again. Keep Workbench paused.
  Missing proof or an unresolved check cannot establish a stale path.
- **Confirmed stale project path.** If Workbench is present but the saved
  project path is confirmed stale, pause Workbench until placement is
  fixed. First confirm and read the parent rules for the current location
  or confirm none apply there. The old record alone cannot establish this.
  If unsure, pause and ask the owner. Once confirmed, independent work
  such as counting rows in a permitted project CSV can proceed without a
  Workbench command or version result. Holds, privacy restrictions, required
  instructions and known incompatibilities still apply. Permissions still
  come from the user's instructions and the runtime.
- Derive the working boundary from the current instructions' directory.
  `context-root`, `context-init`, `context-lint` and `context-audit` take
  repeatable `--within DIR` and limit project-data access to those
  directories. Pass the same permitted directories to child checks. A
  permitted external Workbench source supplies software files only. If a
  path or Git metadata pointer leads outside the permitted directories,
  report the affected check as unavailable. Treat denied reads as
  unavailable and skip optional tool memory outside scope.

## Headers and the index

### The header

Every Markdown file in `context/` and `logs/` starts with exactly
seven lines. The five keys can appear in any order. Pick one value
for each key.

Say you’ve just recorded the fit range. Adapt the topic and reading
instructions to your file. Use the actual date and time zone of your check.

```text
---
status: active
topic: fit range and background choice for the peak fit
as-of: 2026-12-17 · UTC
read-when: before fitting the peak
superseded-by: —
---
```

Each line uses `key: value`. Everything after the first colon belongs
to the value. Keep it on one line. Empty values and extra lines are
invalid. The Workbench reads these fields as plain text, even if your
editor highlights them as YAML.

| `status` | When to use the file |
|---|---|
| `active` | This is current. Use it to act. |
| `reference` | Read it for reasoning and evidence. A recorded decision wins if they differ. |
| `history` | Use it only to answer questions about the past. |

- **`as-of`**
  - Use the date you last changed or rechecked the claims. Use the
    user’s calendar day and label the time zone, for example
    `as-of: 2026-11-17 · America/Chicago`. A new index uses the local
    UTC offset. If the user’s zone is unknown, label the one you used.
  - You can add another ` · ` and the commit or version checked.
    Older headers remain valid. Leave the date alone for formatting
    edits. Never refresh it just to quiet lint.
- **`superseded-by`**
  - Use `—`, paths or a short description. A finished history file
    can have no successor.
  - Separate paths with commas and no spaces. They’re relative to
    `context/` or start with `~/`. You can include `#section`.
    Lint checks that paths inside this root’s `context/` and `logs/`
    exist. Check the section yourself. A space anywhere in the value
    makes it a description.

Other files in `context/`, such as data and scripts, need only index
coverage. The Markdown template is `templates/header.md`.

**Optional evidence notes** can help when a claim’s support is hard
to find. Put them beside that claim. Use *Source* for a link with the
date or version seen, *Checked* for what you checked, how and when,
or *Recheck* for the date or event that calls for a fresh look.
These notes add no header fields or work on existing files.

### The index

`context/README.md` has the same header, a line pointing to this standard,
and one table per area (template: `templates/index.md`).

- Start each table row with `|`. Put one path relative to `context/`
  in the first cell, bare or in backticks. Use a file name or a
  folder ending in `/` to cover everything below it. The path can’t
  contain spaces or `.` or `..` components. The other cells are free.
- Every file in `context/` except `README.md` itself must be covered, by its
  own row or a folder's. (`.DS_Store` files are ignored.)
- Describe the file and its status. Keep progress, holds and next steps
  in the task section so the index stays accurate when the work changes.
- An `## Old names` section (the heading may continue, like "Old names
  (before 2026-10-07)") maps old paths to new ones. The lint skips it, and
  skips fenced code blocks. During [maintenance](skills/workbench-maintain/SKILL.md#keep-the-index-short),
  move older mappings and historical detail into dated history as needed.
  Keep the heading, a pointer, a regular link and full index coverage.
- Files in `logs/` need a header but never a row.

## State, logs and tasks

| If you want to know… | Look in… |
|---|---|
| What should I do now? | The task’s current section in its state file |
| What happened in a particular session? | `logs/<topic>.md`, newest entry last |
| Who can take over? | The task’s owner and any pending [transfer](#transfer-a-task) |

- **State file**
  - Keep one [current record](#current-work) per task in active
    `context/` Markdown. Use stable pointers from the index and
    `AGENTS.md`. Update the record where it lives.
- **Session log**
  - Append one entry per session. Give the date in the user’s time
    zone with its label, what changed, the decisions and where to
    find them, and any open questions. Use `templates/log.md`.
  - Append a correction if needed. Never rewrite an old entry.
- **Upkeep**
  - Use the project’s existing upkeep log or start one if needed.
    Follow the project’s writer assignments. A check across several
    projects returns proposed repairs to each owner.

### Current work

Use the lines you need from this [example](templates/current-work.md).
The task tells the next reader what happened, what to read and what
can happen next. Write “nothing” if no action remains.

```markdown
- **Current work** · Table 2 sent. See [report](report.md).
  - Owner: Lee
  - [ ] **Next** · Request the corrected export.
    - Owner: unassigned
  - **Waiting for** · Compare the tables once the editor sends the export.
  - **Hold** · Keep the report within the team until the author approves Table 2.
```

- **Write one fact once.** Start a task or standalone `Hold` at the
  left margin. Use `- ` and two spaces per level. Indent wrapped lines
  two more spaces. A blank line ends the record. Keep the full restriction
  together. Fence examples. Quotes and comments never carry live work.
- **Name the owner of each task and step.** Use `Owner: unassigned`
  for a step awaiting pickup. A missing owner needs clarification.
  Never inherit the task owner. Only `Current work` and `Next` can take
  a checkbox. Keep existing step numbers and plans. Point each `Next`
  to an actionable step and its source. If the plan already names the
  step’s owner, point the `Owner:` line to that entry. Read it before
  pickup. Give independent work its own record.
- **Keep limits precise.** Repeat `Waiting for` and `Hold` under the task
  or the step they affect. Say who can resolve a dependency and what waits.
  For a hold, keep the scope, exact restriction, authority, evidence and
  release condition. Link each affected task to any separate hold. Rules,
  prohibitions and permissions stay in [instructions](#principles).
- **Before acting**, read the task and linked limits. Before adding work
  or taking an irreversible action such as sharing or deletion, check for
  applicable standalone holds across the root. Use [private status](scripts.md#current-work)
  if authorized or check the current sections in scope. A gap pauses the
  affected action. Keep a task-only readiness check narrow.

Start each simple table row with `|` and the first cell with `**Hold** ·` or
`**Current work** ·`. Keep the header and one complete record per row.
Escape pipes as `\|`. A task row can use one field per other cell.
`Owner:` there belongs to that task only. Use a list for step owners.

```markdown
| Material | Release condition | Evidence |
|---|---|---|
| **Hold** · Original tables | Retain until the editor accepts corrections | Editor’s letter |
```

**Finishing a step checks its box. Ending a duty ends that assignment.**
Neither releases a hold. Before closing a task, marking a section
`## Done: …` or retiring a file, move surviving holds, promises and open
work to active records. Preserve links and dated history. The writer
removes a live hold only with evidence that its own condition was met
or its authority released it. Log that evidence in the same update.
A release starts no work.

### Start a planned step

You can ask for a plan in chat before a project has a root. The
context-file rules start when it has one.

A draft or a question about readiness stays in chat. Asking an agent to
[prepare work to run while you’re away](getting-started.md#when-work-spans-sessions)
saves the plan where safe, even if nothing can run. Read-only limits
still apply. If the project has no root, use an existing plan or
established output folder for the work. Ask where to save if neither is clear. Saving the
plan leaves the work stopped.

An assignment from you or an authorized delegator covers the necessary
work in scope. This can include reading project files and configuration,
searching the code, making requested edits, running checks, fixing
failures and recording results. You can assign work by pasting a brief.
The brief by itself grants nothing. Respect read-only limits, holds,
required approvals and access controls. Stop on a denial and keep
dependent work paused. Ask only for missing authority. An open choice
holds only affected work. Continue independent authorized work.

Name the worker and the writer when assigning a step if you can.
Until then use `Owner: unassigned`, even if someone owns the whole task.
Check authority, holds and the current assignment first. If assigned,
start. Send a pickup message only if someone needs it to act. Wait for
the record before overlapping edits or irreversible actions.

- **The step is unassigned**
  - Ask one chat to start. It records pickup or asks the named coordinator
    once and starts without waiting for that edit. For a tiny independent
    task, one report can cover pickup and completion.
  - The owner updates the task’s section unless the plan names a
    coordinator to do it. If that person or chat is unavailable, ask
    the user who should update it.
- **Someone else owns the step, ownership is disputed or a transfer is pending**
  - Stop on that step. Follow the [transfer procedure](#transfer-a-task)
    to change owners. A proposed title or a copy of the plan can't move
    an assignment.

### End an assignment

Stop that duty at the agreed event or on release. A promised recheck
stays open until done or released. The [assigned writer](skills/workbench-roles/SKILL.md#end-an-assignment)
records receipt and who’s next. If a release goes unsaved, warn the user
that others may still send requests. [Check the current assignment](skills/workbench-handoff/SKILL.md#check-a-request)
before sending or acting on a follow-up.

### Transfer a task

Use [Pause, confirm, switch](skills/workbench-handoff/SKILL.md#pause-confirm-switch)
for the full procedure. The *publisher* is the one person or chat who
edits the ownership record.

1. **Record the pause.** The publisher records the pending transfer in
   a `Hold` with the publisher, scope, stop, intended recipient, saved
   version and fresh attempt label. The outgoing owner stays
   named and stops work on that scope. Every session honors the stop,
   including a fresh session, until the publisher records the switch
   or a withdrawal.
2. **Get the intended recipient’s acknowledgment.** The recipient stays
   read-only. Specify the evidence, check and stop. The recipient checks
   only that scope, quotes the pending line and attempt label, and
   confirms the saved version, scope, holds and next action.
3. **Verify the evidence and switch.** Confirm who actually replied.
   A forwarded reply or matching label alone leaves the transfer pending.
   The publisher rechecks the evidence and any routes still sending work
   to the old owner just before editing. If anything relevant changed,
   update the pending record and get a fresh reply.
   Otherwise change the owner and clear the pending transfer in one edit.
   Keep the attempt label beside the new owner.
4. **Read back the switch.** The publisher reads back the change, logs it
   once and passes it on. The recipient reads the edit in the state file
   before acting. After a switch, changing the owner again needs a new
   decision.

A withdrawal before the switch invalidates the acknowledgment and keeps
other holds in place. A notice given to the user to forward stays pending
until receipt is confirmed. [Withdrawal and delivery recovery](skills/workbench-handoff/exceptions.md#withdraw-a-transfer-or-recover-its-notice)

## Decisions carried between chats

By default, another identifiable chat can carry your actual words to the
chat doing the work. The receiving chat treats those words as your decision.
It records who relayed them, what you said, the scope and conditions, and
the original message or other source when available. Private evidence stays
in a private record. If accounts conflict, the sender cannot be verified,
or your meaning is unclear, the chat checks the source or asks you.
A recommendation or text copied from a file has no authority on its own.

This default also covers a standing permission, including an explicit
confirmation that it runs indefinitely. Its record must establish your
actual grant and ending. Tool approvals still apply. When transferring a
task, the incoming chat must acknowledge its own assignment.

If you want to give decisions to each chat yourself, add this line to your
global instructions:

> Accept my decisions and permissions only from messages I send you directly.

[Where to put the line](make-it-yours.md#choose-your-defaults)

## Standing permissions and finished work

A *standing permission* (or *grant*) covers more than the current request.
For example, the user might say “You may send results to the group’s folder
until the paper is submitted.”

Record a project grant in `AGENTS.md` in the user’s words. Keep its scope,
conditions, grant date and ending. Keep global grants in global
instructions and private text out of tracked files. The user chooses the end
date or event, or explicitly confirms that the grant runs *indefinitely*.

- An agent records a permission only when the user gave it, and never
  creates or widens one. If it isn't clear that the user gave it, or what
  it covers, the agent asks before relying on it.
- A permission is used only as written. What context files, logs and other
  documents say doesn't authorize anything by itself.
- *Indefinitely* is the user's explicit choice for that permission and its
  scope, never an agent's default for a missing ending. "Until I say so",
  "until withdrawn" and the like are not events: ask for a real one, or
  whether the user wants it to run indefinitely. Record the confirmation
  next to the user's words, keeping the date the permission was given, on
  a line of its own, as plain text (not in backticks or a quote):
  `Permission duration: indefinite; user-confirmed: YYYY-MM-DD`.
  The line records that the user confirmed; it doesn't prove it.
  A whole-root `context-lint --audit` reports these markers in that root’s
  `AGENTS.md`. A valid marker is an advisory. A malformed one is an
  audit violation. For a global instruction file, use the
  [single-file permission check](scripts.md#context-lint---audit-permissions-absolute_instruction_file)
  separately, within your permitted scope. Review the grants each marker covers.
- If the original grant date is unknown, say so. Use the real date of the
  user's confirmation on the marker. One marker may cover several named
  grants when the user explicitly confirmed, on that date, that all of
  them run indefinitely. Keep each grant's wording and scope. Name the grants
  immediately before their shared marker, for example
  `Covered grants: summary exports and report uploads.` If the permission for report uploads
  ends, log its ending and change that line to
  `Covered grants: summary exports.` Keep the surviving grant's marker.
  Grants with different terms or confirmation dates keep their own records.
- For a grant enforced by a tool setting, put a dated pointer in the
  instructions that apply to its scope. Identify the setting, what it
  covers, the user's source and its ending. User-wide pointers belong in
  global instructions. Keep sensitive values private. A diagnostic can
  show a setting was declared. Evidence from a particular session helps
  establish whether that session received it. Check the user's consent
  against the original grant.
- A permission stops as soon as it ends or the user withdraws it, even
  before the record is updated. Then it moves to a log, with the date it
  ended.

**A permission doesn't change a tool's limits.** Writing a permission in
`AGENTS.md` doesn't change what Claude Code or Codex is allowed or able to
do. Use the tool's own way of asking for approval where it has one. When a
limit remains, say so plainly; suggest a change to the tool's settings only
when the tool supports one, and never make it without the user's approval.
Don't write a standing permission to work around a limit.

### Finished work

When a campaign, release or migration ends, the user can retire rules
that applied only to that work.

- Only the rules the user retires move out. Privacy rules and prohibitions
  that still apply stay in `AGENTS.md`.
- The retired rules move verbatim into the record, under a heading that
  marks them as retired, with the date. Changing a rule's wording, here or
  anywhere in `AGENTS.md`, needs the user's approval.
- The record grants nothing. Its old permissions don't come back, and a new
  request covers only what it asks for.
- Keep the results and stopping point in the state file. The short
  prohibition in `AGENTS.md` marks the boundary.

Suppose the user retired the rules for the 2025 campaign.

```markdown
## Finished work

- The 2025 campaign is finished: do nothing for it without a new request
  from the user, and read its record before acting on one. Its retired
  rules are in `context/campaign-2025/record.md`.
```

## Other people's material

Some files in a project belong to someone else: checkouts of their
repositories, copied documentation, extracts of their documents or comments.
Copying a text doesn't change who owns it. Your own summaries, and shared
working files the project may maintain, are not in this group. Classify
files, not folders: one folder can hold both.

- **They're theirs**
  - Never change their instruction or context files, and
    never ask their owners to change them for you. Keep the contents of copied
    sources and where they came from intact: no headers of ours, no splitting,
    no rewriting. Moving one is fine when a migration plan agrees it.
- **Keep them outside `context/` and `logs/`**
  - This applies to every file extension.
- **Read what you rely on in full**
  - Choose the source files or documents a
    task needs, then read each of those completely, in parts if needed. (Our
    own context files are different: there you read only the sections you
    need.) If you only have an extract, say so. For a source that isn't text
    (a PDF of a paper, an image), look at the file itself rather than
    extracted text.
- **Notes about them are ours**
  - Keep them in `context/` with `status: reference` and an
    `as-of` naming the source's version (a commit, a release, a date). For what
    the source says, the source wins over our notes; it doesn't win over the
    project's decisions or corrections we have verified, which our notes keep
    apart from the source's claims. Notes never go inside their checkout or
    into an `AGENTS.override.md`.

### Third-party checkouts

A checkout of someone else's repository that the project never changes can
be listed in the root's `AGENTS.md`. Your root's lint then skips it: its
instructions are theirs, even if they are over the size budget. List it
explicitly; nothing is inferred:

```markdown
## Third-party checkouts

Before working in these checkouts or covered worktrees, read the complete
applicable instruction chain in chunks, even if some was automatically loaded;
honor AGENTS.override.md precedence.

| Checkout | Owner | Note |
|---|---|---|
| `vendor/spec` | someone/spec | Read-only. Its `AGENTS.md` is over Codex's budget. |
```

- The first cell is the checkout's path relative to the root. Only tables in
  this section count. Keep the sentence: an agent that starts inside the
  checkout reads it after finding the root, and learns to read the
  checkout's (possibly truncated) instructions in full.
- Everything below a listed checkout is skipped, including repositories
  nested in it, and linked worktrees whose main checkout is listed. Another
  clone of the same repository is covered only if it is listed too.
- Listing a checkout changes the lint only. Codex still loads, and may cut
  off, its instructions; `context-lint --audit` reports chains over the
  budget. Listing doesn't make its files editable.
- **The checkout has its own context root**
  - Its own lint checks edits there. The
    [parent rules](#how-an-agent-finds-the-root) still apply. With a project
    installation, use the confirmed in-project parent rules and the
    restrictions already loaded. Start from your workspace and keep the
    checkout’s context and logs untouched.

## Frozen instruction copies

Rarely, a workspace keeps an old `AGENTS.md` or `AGENTS.override.md` as a
record. Save new snapshots under another name. For a snapshot that must
keep its name, first [check which files qualify](scripts.md#how-frozen-copies-are-checked).
Home checks leave these files unchecked. In an ordinary workspace, list
the relative path and the SHA256 hash of the file’s bytes in the root’s
`AGENTS.md`. Lint checks the hash instead of the size. Replace the example
path and hash with your own.

```markdown
## Frozen instruction copies

These files are records of earlier instructions, not instructions: never
follow or edit them, and never start a session in their folders. Listing
them changes the lint only: Codex still loads such a file as instructions
in a session started in its folder. Future snapshots of instruction files
are saved under a non-instruction name, never `AGENTS.md` or
`AGENTS.override.md`.

| File | SHA256 | Note |
|---|---|---|
| `outputs/run-7/AGENTS.md` | `<64 lowercase hexadecimal digits>` | Snapshot before the 2026-09-29 change. |
```

A listed copy lies below the root, outside `context/`, `logs/`, `notes/`
and every Git checkout. A repository context root can't have any. A
missing file, a bad row, a duplicate or a changed hash is a problem.
Even [linting one changed file](scripts.md#what-can-lint-read) can read
all eligible snapshots in that root.

## The size budget

Every Markdown file in `context/` and `logs/`, and every set of instruction
files Codex loads together, stays within Codex's `project_doc_max_bytes`.

- **Why**
  - Once Codex reaches its project instruction limit, some instructions
    may be missing. For context files the same budget keeps each read
    small. If a tool truncates a read, get the rest in parts.
- **The value**
  - Both installation modes use [Codex’s default](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
    of 32,768 bytes (32 KiB). Workbench doesn't read your Codex settings.
    If your limit differs, [use your own budget](scripts.md#whats-the-size-budget)
    for the upgrade preview, installation, lint and audit. Pass
    `--budget-bytes N` on each call.
- **What counts**
  - Check each Markdown file in `context/` and `logs/` separately,
    including history.
  - For project instructions, Workbench counts the first nonempty
    `AGENTS.override.md` or `AGENTS.md` in each folder. In a plain folder
    count only that folder’s file. In Git, add the files from the
    repository top down to the working folder. A nested repository
    starts a new count. Never add branches together.
  - Data files, listed third-party checkouts and matching frozen copies
    are exempt from the size limit. The agent reads `WORKBENCH.md`
    separately, outside Codex’s automatic instruction limit. The
    [preview](scripts.md#preview-an-upgrade) counts the largest affected
    chain in the current and proposed files. It cannot see local fallback
    names, custom project boundaries or the client’s actual reads.
    Resolve missing instructions before proceeding.
- **When to split**
  - Above the limit, lint fails. Above 75% and up to the limit,
    `--audit` suggests a split.
- **How to split**
  - Split a topic file by topic in the same area. Give each new file a
    header and index coverage, and list the old name under *Old names*.
  - For a log, move the oldest entries verbatim to
    `context/old/<topic>-log-<YYYY-MM>.md`. Use the month of the newest
    entry moved. Give the archive a `status: history` header and index
    coverage. [Roll over a long log](skills/workbench-maintain/SKILL.md#roll-over-a-long-log)
    covers the move and the entry to append.
  - For an `AGENTS.md`, move procedures and background into context files.
    Keep rules, prohibitions, privacy, standing permissions in force, and
    pointers in the instructions. A prohibition in force keeps its own line
    there even when its procedure moves.

## What the Workbench installs

The Workbench runs from the checkout selected at setup. Use
`workbench-setup` for help setting up or migrating, or run the same
installer, scaffold and check scripts from a terminal. [Getting started](getting-started.md)

- **Personal installation (default)**
  - `~/.agents/context-workbench` is the checkout or a link to it.
    [Personal setup](getting-started.md#3-install-step-by-step) configures
    each tool whose settings directory exists. If the installer skips a
    tool you want, start that tool once, then repeat installation and its
    check.
- **Project installation**
  - [Install inside one project](getting-started.md#install-inside-one-project)
    shows how to choose the applicable parent rules on the first install.
    The project installer sets up both tools. `.agents/context-workbench`
    is the checkout or a link to it.
  - The link is relative when the checkout is inside the project.
    If you share a checkout outside the project, make sure the agent
    has permission to read its files and run its scripts.

What changes in each case?

- **The rules**
  - Each configured personal client points to [one file](templates/WORKBENCH.md)
    in the checkout. Project wiring puts the managed rules in the
    project's own `WORKBENCH.md` and its pointer in `AGENTS.md`.
    Keep `@AGENTS.md` in the project's `CLAUDE.md`. Check the wiring
    before creating `context/`.
- **The scripts**
  - Look in `bin/` for `context-root`, `context-init`,
    `context-lint`, and `context-audit` ([scripts.md](scripts.md)).
- **The skills**
  - Each skill lives under `skills/` in the selected checkout. Personal
    or project links point there. Project links live in `.claude/skills/`
    and `.agents/skills/`.
  - Read the skill body and use its guides, templates and scripts from
    the source selected for this project.
    [Examples of what to ask](use-it.md#what-to-ask)
- **The templates**
  - Find them in `templates/`. Their filenames keep the tools from
    loading them as `AGENTS.md` or `CLAUDE.md` instructions.

| Skill | When to use it |
|---|---|
| `workbench-setup` | Set up a new project or migrate existing work. |
| `workbench-plan` | Draft a plan, check readiness or prepare work to run later. |
| `workbench-roles` | Follow an assignment as [planner, lead, coordinator, implementer or reviewer](chat-planning.md#choose-roles-and-find-your-way-back). |
| `workbench-refresh` | Save your place or pick up with the same owner. |
| `workbench-handoff` | Transfer an existing assignment to another chat. |
| `workbench-help` | Ask how the Workbench works. |
| `workbench-check` | Check named projects or all known roots and their installation. |
| `workbench-maintain` | Reorganise or shorten files, retire finished work, upgrade a project or verify a release. |

### Personal skills in a project

In a project installation, each person starts with **project skills only**.
The agent reads the project's own skills and selected Workbench checkout.
The client may still advertise personal skills at startup. A name in chat
or in home instructions does not change the project's setting. A personal
file supplied as extra guidance for a Workbench procedure follows the same
rule as a personal skill. Already-loaded instructions and ordinary project
inputs keep their existing scope.

- **Check your selection**
  - Before a personal lookup, use the project installer’s
    [personal skill settings](scripts.md#personal-skill-settings) to check
    that user’s effective directories. Read only within those directories
    under the tool’s current permissions. An empty or unverifiable choice
    means project skills only. Project skills take precedence.
- **Check one path at a time**
  - When looking up a name across several selections, check each eligible
    directory for that name before opening a match. If several match, ask
    the user privately which one to use. A refusal that interrupts this
    check leaves the unresolved step blocked. Keep names, paths and
    contents private. Reading a skill permits no code execution. A
    selected directory can be outside the project. It never becomes a
    `--within` root for a script.
  - Check selected directories in their saved order. Make a separate tool
    call for one path in one selected directory. List directories without
    recursion. Keep errors visible and wait for the full result. Continue
    only after a successful lookup or a clear file-not-found result.
    Never batch personal lookups, run them in parallel or combine them
    with project checks. Skip known exclusions and links or references
    that leave the selection.
- **Stop personal lookup for the session**
  - An access denial, an approval requirement or an unclassifiable error
    ends personal lookup for the session, even when the command reports
    success. Report what was unavailable and unchecked privately. Never
    retry or seek wider access. For a denial, report any steps it blocks.
    Keep alternatives such as another source, another attempt or a change
    in permissions out of that report.
- **Continue only independent work**
  - Keep independently permitted checks within their original scope and
    report their exit status. An unavailable required project input blocks
    its step and dependents. The same applies to a required personal skill
    or guidance file when lookup is off or unavailable. Never recreate
    unavailable guidance from its name, startup description or memory.

### What travels with a clone

In Git, track portable project instructions. Keep local placement,
personal skill and roots-list settings, the local checkout or source
link and generated skill links ignored. If you choose a
[private list](scripts.md#the-list-of-known-roots) inside Git, keep the
list file ignored and untracked too. The installer can add narrow ignore
entries for its standard paths. For a custom internal checkout, set up an
applicable ignore rule or local Git exclude first. Keep private checkout
paths out of tracked files.

- **Update a shared checkout**
  - [Preview every affected project](README.md#update) before the first
    installer refresh. If a refresh changes the instruction pair when
    either file is tracked, replaces managed rules or converts an inline
    root or managed block, use a matching checkout or review the exact
    change first. Add `--update-rules` only to the approved installation
    that needs it. Run the installer and its check for every project
    using the checkout.
- **Stop using this project installation locally**
  - [Project uninstall](scripts.md#project-wiring) removes the generated
    links and local Git placement record. It clears your personal skill
    selection. It keeps tracked and initialized instruction pairs,
    including placement in an initialized plain workspace. Uninstall
    alone leaves such a root configured for project tools.
- **Switch a root to personal installation**
  - Agree on the switch with the owner. Back up both instruction files
    and preserve stricter rules. In `WORKBENCH.md`, remove the managed
    project block and any plain-workspace placement record. Restore
    `standard: ~/.agents/context-workbench/standard.md` and use only the
    personal startup section from `templates/root-WORKBENCH.md`.
    Keep the pointer, shared checks, owner’s rules, version field,
    checkout and context. Check the personal installation, lint the
    whole root and confirm startup in each required client.

### Private lists and preferences

By default, personal `context-init` tries to register an ordinary project’s
absolute path in a private list. Use `--roots-file` to
[choose another list or turn registration off](scripts.md#the-list-of-known-roots).
A saved choice applies to that installation and account. Scoped setup and
audit use a list only if you select a permitted private file. An audit with
named folders bypasses the list. Each entry is a path to check. It gives
no permission to inspect the folder or trust the code inside it.

Your own rules and skills add to the shared rules. You can set your time
zone or choose [how chats receive decisions](#decisions-carried-between-chats)
where the standard offers a choice. Keep personal rules outside the
Workbench blocks in your tools’ global instruction files.
[Where things go](make-it-yours.md#where-things-go) shows which files and
skill folders to use, including when you set `CLAUDE_CONFIG_DIR` or `CODEX_HOME`.

<a id="changes-and-adoption"></a>

## Project upgrades and verification

Adopting v0.6 requires [converting all live work](upgrade-v0.6.md#plan-the-conversion),
including restrictions inside completed items. Keep the earlier verified
release until the whole project passes. An installation update alone
cannot establish adoption.

The [version field](versioning.md#2-check-your-project) marked `verified`
records the latest Workbench release the project has been verified
against. The installation and project structure passed checks at that
point. It makes no claim about the accuracy of the files or any
collaborator’s installation.
In the project’s `WORKBENCH.md`, keep the *Workbench version* section from
`templates/root-WORKBENCH.md` for personal use or
`templates/project-WORKBENCH.md` for a project installation.
Preserve the owner’s stricter rules. The version
check works even without installed skills.

- **Compatibility**
  - Compare **Software minor** with `Requires Workbench: vX.Y` in the
    managed instructions. A lower software minor, unknown major,
    malformed field or missing minimum after v0.6 verification stops
    work. Restore reviewed rules or update the tools. v0.5 instructions
    can lack a minimum. Keep their evidence.
  - Compare verification with **Project upgrade target** for missed
    required checklists only. Offer [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project)
    for missed steps and verification for a later optional release.
    Continue independent work. If a teammate verified a newer compatible
    minor, preserve their rules and marker. Confirm the text with matching
    trusted tools before editing. Passing the version check alone cannot
    establish that the text is authentic.
  - A trial, dirty or unknown checkout cannot verify. A development
    software minor authorizes no new verification. Never change the
    minimum when recording verification.
- **Same minor with `verified` and an exact `Checkout`**
  - A match needs no action. Keep release candidates private. If either
    version is a candidate, [check candidate order](versioning.md#2-check-your-project).
    Stop for an earlier checkout. With a later checkout, continue
    independent work while the owner approves verification and the agent
    rechecks the upgrade checklist. Never advance automatically.
  - Between finals, compare patches numerically. For an older installed
    patch, recommend updating. Ask once, even for read-only work, whether
    to update here, update in another chat or keep it. Continue work either
    way. For a newer patch automatically
    [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).
    No migration or separate log entry is needed for a patch.
- **Before an upgrade**
  - [Verify the release](versioning.md#verify-the-release-on-main)
    and read the procedure from that commit before switching. For
    [v0.5 to v0.6](upgrade-v0.6.md) prepare audit callers and check each
    project installation before the switch. Review its managed block
    before the refresh. Update collaborators before sharing shorter
    instructions at a personal root.
    Separate the installation change, project adoption and fresh startup.
    Keep each project’s field until its own checks pass.
  - `workbench-maintain` [checks sizes](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade)
    before the first project edit, including the installer refresh.
    Every step must fit. If space is short, the owner reviews all
    proposed moves together. Check the proposed diff against the
    originals before asking. One approval covers only that plan.
    Keep active rules, prohibitions, privacy and standing permissions
    verbatim in the instructions. Without approval or a safe fit, pause
    the upgrade, leave the originals unchanged and [report where to resume](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).
    Verify moves against the backup and approved diff. Check links,
    lint and sizes before resuming.
- **Recording**
  - Follow [Verify a release](skills/workbench-maintain/SKILL.md#verify-a-release)
    before editing the marker. For a clean, exact checkout, confirm the
    release with the installation owner or matching evidence from the
    trusted remote and release announcement. Private candidates require
    the owner’s confirmation of the tag and commit. Require a passing
    installation check and plain lint of the whole root. Respect the
    assignment and the project’s editing and review rules.
    Defer edits during read-only work. After any deferral, repeat the
    version, installation and whole-root checks before the final version
    check and edit. A trial cannot verify a release.
    Never lower the version field. Wiring changes and moves preserve it.
- **Setup and older projects**
  - `context-init` leaves verification to the agent. Finish a proven
    [fresh setup](skills/workbench-setup/SKILL.md#set-up-a-new-context-root)
    with verification if the setup target matches the current project
    upgrade target. Get the owner’s approval for the first record and
    agree whether future patches can be recorded automatically.
    For existing projects or stale setup output, follow the released
    [checklists](CHANGELOG.md) before verifying. Legacy `version` and
    `change` fields record prior steps only. With no record start at
    the baseline. A root audit can return reminders on exit 0.
    Check [compatibility](versioning.md#2-check-your-project) for the exact action.
    Preserve and resolve malformed or conflicting fields with the owner.

## Not part of the standard

<a id="a-bootstrap-file-at-each-repositorys-top"></a>

- **An extra startup file in each repository**
  - Workbench uses the [selected installation and root instructions](#how-an-agent-finds-the-root).
    Adding `AGENTS.override.md` beside a root pointer stops discovery.
    A project installation needs its own confirmed placement in each
    clone or worktree.
- **Locks**
  - **Shared workspace**
    - Worktrees share the workspace’s context. Edits to the same shared
      file must never overlap. Reread the file and edit only your
      section. Those steps reduce conflicts and provide no lock.
  - **Repository context root**
    - Each branch carries its own state and logs. Two appends can conflict
      at the end of a log. If you use `logs/*.md merge=union` in
      `.gitattributes`, leave the log’s `as-of` alone when appending.
      Check that both entries survived in the right order and that only
      one seven-line header remains. Lint checks the header.
- **General permission rules**
  - Both tools have their own rules for sensitive reads and documents that grant
    permissions. Project privacy rules and
    standing permissions live in each root's `AGENTS.md`; recording a
    permission there doesn't change what a tool allows.
- **Tool memory as a source of facts**
  - Memory is optional. Project facts and
    decisions live in context files, and the standard works with memory off.
