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
  - The tools load [shorter instructions](templates/WORKBENCH.md) that point back
    here. [The scripts](scripts.md) describe what each check can verify.

| To find out how to… | Go to |
|---|---|
| Choose a context root | [Layout](#layout) |
| Check which root and instructions apply | [How an agent finds the root](#how-an-agent-finds-the-root) |
| Write a header, index a file or map an old name | [Headers and the index](#headers-and-the-index) |
| Record current work or add a log entry | [State, logs and tasks](#state-logs-and-tasks) |
| Move a task to a different chat | [Transfer a task](#transfer-a-task) |
| Verify a relayed decision | [Decisions carried between chats](#decisions-carried-between-chats) |
| Record a standing grant or retire rules | [Standing permissions and finished work](#standing-permissions-and-finished-work) |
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
2. **Read in layers.** Start with the always-loaded rules and pointers.
   Read the whole index in one go, then a file’s seven-line header
   and just the section you need. Follow it to the original source
   when you need that too.
3. **Keep one copy of each fact.** Point to it. Copies drift apart.
4. **Say how far to trust a file.** Its header gives the `status`,
   `as-of` date and `superseded-by` field.
5. **Keep state and history separate.** Rewrite the state file as things
   change. Append entries to a log. Keep dated “UPDATE” paragraphs out
   of state files and `AGENTS.md`.
6. **Keep the rules together.** `AGENTS.md` holds rules, prohibitions,
   privacy, standing permissions and pointers. Project state belongs
   in the state file. A prohibition or permission still in force must
   be in the instructions the agent loads. When the user retires
   finished work’s rules, a [short prohibition](#standing-permissions-and-finished-work)
   takes their place.
7. **Check each change while it’s fresh.** The agent runs lint right
   after the change. A clean check exits 0 and prints nothing. There
   are no hooks to run it automatically.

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
  - A plain folder outside Git. It keeps context, decisions, logs and
    notes private. It can contain workspace and repository context roots.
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
It can hold smaller workspaces and Git repositories.

```
my-project/               # workspace context root · personal installation
  AGENTS.md               # project rules and Workbench pointer
  WORKBENCH.md            # first line names the root
  CLAUDE.md               # "@AGENTS.md", plus anything only Claude needs
  context/
    README.md             # the index
    <area>/               # state.md, topic files, subfolders
      reference/          # reasoning and evidence; decisions win where they differ
      old/                # history
    old/
  logs/<topic>.md         # session logs, newest last
  notes/                  # your private writing: never in a repository
  analysis/ ...           # repositories, each with its own tracked AGENTS.md
```

<a id="shared-repository"></a>

### Repository context root

Use the top of a Git repository when the context belongs with the code.
Keep the tracked files suitable for everyone with access.

```
my-repo/                  # repository context root · personal installation
  AGENTS.md               # project rules and Workbench pointer
  WORKBENCH.md            # first line: "Context root: . · standard: …"
  CLAUDE.md
  context/README.md ...
  logs/<topic>.md
```

Use the same folder names in every project. Both kinds of root have
`context/` and `logs/`. Only a workspace context root has `notes/`. Keep private
writing outside the repository.

### Which folder owns the task?

Say you keep private notes in `my-project/`. Your collaborators clone
`my-project/analysis/`, a Git repository with its own context.

| Where the work belongs | Use this state and log |
|---|---|
| The shared analysis | The ones inside `analysis/` |
| The workspace context root | The ones in `my-project/` |

The workspace’s restrictions still apply inside the repository.
A collaborator who clones the repository gets only what you tracked.

- **A workspace context root can hold other roots**
  - It can hold another workspace context root or a Git repository with its own
    root. Initialize them in either order. Keep child roots outside each
    root's `context/`, `logs/` and `notes/`. A repository context root cannot hold
    another root. Each file belongs to the nearest root above it. The
    enclosing workspaces' rules, prohibitions and privacy still apply.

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

The first line of `WORKBENCH.md` names the root and the standard.
Before migration only, look in `AGENTS.md` if there is no pointer or
managed sibling. A broken pair always stops work. Never move it to `CLAUDE.md`. Here’s an
example for a workspace context root with a personal installation.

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
  - Keep the version guidance with the marker. With a project installation keep the
    managed rules here too. Check for a regular `templates/WORKBENCH.md`
    at the trusted checkout before using tools on the new layout.
    A version string alone cannot establish support.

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

You can ask for a plan in chat before a project has a root. The
context-file rules start when it has one. An agent creates `context/`
only when you ask.

A draft or a question about readiness stays in chat. Asking an agent to
[prepare work to run while you’re away](getting-started.md#when-work-spans-sessions)
saves the plan where safe, even if nothing can run. Read-only limits
still apply. Outside a root, use an existing plan or established output
folder for the work. Ask where to save if neither is clear. Saving the
plan leaves the work stopped.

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

1. **Select the source.** A project's marked rules block selects its
   project Workbench for all Workbench operations, even when personal
   instructions name the personal installation. From a Git subdirectory,
   resolve `.agents/context-workbench` relative to the directory of the
   project's instructions. Personal and parent restrictions still apply.
   Check for the installation without executing it. Confirm [project
   placement](#project-placement-and-filesystem-scope) before running
   even the version check with a project installation.
   If you confirm the installation is absent, recommend and offer setup.
   Continue ordinary work under available instructions without Workbench.
   A broken link or denied check cannot establish absence. Never
   switch installations or bypass required rules, placement or a denial.
2. **Find the task's root.** Run the selected source's `bin/context-root`
   once per root. Pass the **absolute path** of the folder holding the
   task's files. A child root owns its own state and logs even when the
   enclosing root's instructions are loaded.
   For a project installation pass `--within DIR` with the physical path
   of the project instructions' directory. Keep the absolute path it
   prints. A linked worktree outside any
   root can resolve to the root of its main checkout when the necessary
   metadata and checkout are available. A failed lookup stops work that
   needs the root.
3. **Read enclosing workspace instructions.** In a personal installation,
   look up enclosing roots from the selected root's parent, or from the
   parent of its main checkout for a repository context root. Repeat for each
   enclosing workspace. In a project installation, use the confirmed
   permitted parent source described below. Read the applicable rules from
   outermost to innermost. Use `AGENTS.override.md` where present, and read
   the selected root’s `AGENTS.md` and its required `WORKBENCH.md`. A
   child may add restrictions. Every applicable parent restriction still
   applies. If a required source is unavailable, report it and pause work
   that needs it.
4. **Repository instructions.** Before working in a repository whose
   instructions it doesn't have, the agent reads that repository's
   `AGENTS.override.md` if there is one, otherwise its `AGENTS.md`.
5. **Compare versions.** With Workbench in place, follow
   [Project upgrades and verification](#project-upgrades-and-verification)
   once per task root per session, after mandatory holds and ownership
   checks. Wait for each required result before the next step. Never
   request task data, even a CSV header, before or alongside a required
   placement or version check. If a required check is missing, pending,
   failed, denied or inconclusive, stop those reads and report it.
   Do not offer to skip it.
   Recheck if the checkout or marker changes and for deferred edits.

`context/` and `logs/` always mean the root's.

### Project placement and filesystem scope

- Before project setup, confirm whether parent rules apply to this location.
  Use `--standalone` if none apply or `--parent-rules RELPATH` to point to
  a readable file inside the project with the current applicable rules.
  The confirmation records the real project path, the Workbench source and
  the parent rules basis. A workspace context root keeps it in its private
  `WORKBENCH.md`. A Git checkout keeps it in the ignored
  `.agents/context-workbench-local.md`.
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

```
---
status: active | reference | history
topic: one line: what the file holds
as-of: YYYY-MM-DD · <time zone> · <what was checked, optional>
read-when: when an agent should read it
superseded-by: — | <where to look instead>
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
    Lint checks paths inside the root’s `context/` and `logs/`.
    A value with a space counts as a description.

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

- The first cell of each row is a path relative to `context/`, alone (in
  backticks or bare): a file, or a folder ending in `/` that covers
  everything below it. The other cells are free.
- Every file in `context/` except `README.md` itself must be covered, by its
  own row or a folder's. (`.DS_Store` files are ignored.)
- An `## Old names` section (the heading may continue, like "Old names
  (before 2026-10-07)") maps old paths to new ones. The lint skips it, and
  skips fenced code blocks.
- Files in `logs/` need a header but never a row.

## State, logs and tasks

| If you want to know… | Look in… |
|---|---|
| What should I do now? | The task’s current section in its state file |
| What happened in a particular session? | `logs/<topic>.md`, newest entry last |
| Who can take over? | The task’s owner and any pending [transfer](#transfer-a-task) |

- **State file**
  - Give each active task one clearly labelled current section in
    the file that owns it. Point there from the index and `AGENTS.md`.
  - Say what the task covers, who owns it, what’s done, what’s
    next (or “nothing”) and what to read before continuing. A heading
    or old plan on its own can’t tell a reader which task is current.
  - Update the section as work changes. When the task finishes,
    relabel old headings that could still look current. Keep their
    contents as dated history.
- **Session log**
  - Append one entry per session. Give the date in the user’s time
    zone with its label, what changed, the decisions and where to
    find them, and any open questions. Use `templates/log.md`.
  - Append a correction if needed. Never rewrite an old entry.
- **Upkeep**
  - Use the project’s existing upkeep log or start one if needed.
    Follow the project’s writer assignments. A check across several
    projects returns proposed repairs to each owner.

### Start a planned step

A task can have an owner even when one step says `Owner: unassigned`.
Use that label for a step another chat will do. Tell one chat to start
it. This accepts just that step. An unanswered choice still holds up
the work that needs it.

- **The step is unassigned**
  - The chat records itself as owner or asks the named coordinator to
    record it. It can start without waiting for that edit. Two chats
    starting together could both see the step as unassigned.
  - The owner updates the task’s section unless the plan names a
    coordinator to do it. If that person or chat is unavailable, ask
    the user who should update it. Wait for the record before overlapping
    edits or irreversible actions.
- **Someone else owns the step or a transfer is pending**
  - Stop on that step. Follow the [transfer procedure](#transfer-a-task)
    to change owners. A proposed title or a copy of the plan can't move
    an assignment.

### Transfer a task

1. **Name a publisher and record the pause.** Name one publisher for the
   task's ownership record. The publisher records the pending transfer in
   the task section with a fresh label for that attempt. The outgoing owner
   stays named and stops work on that scope. Every session honors the stop,
   including a fresh session, until the publisher records the switch or a
   withdrawal.
2. **Get the intended recipient's acknowledgment.** The intended recipient
   checks the saved version and acknowledges it, including the attempt
   label in their reply.
3. **Verify the evidence and switch.** The publisher verifies the evidence
   after the acknowledgment, then changes the owner and clears the pending
   transfer in one edit. Include the attempt label in the record of the
   switch.
4. **Read back the switch.** The recipient reads that edit before acting.
   After a switch, changing the owner again needs a new decision.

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

**Standing permissions.** A standing permission (a *grant*) is one the user
gives beyond the request at hand: "you may force-push to this repository",
"send results to the group's folder without asking". It goes in `AGENTS.md`
in the user's words, with its scope and conditions, the date it was given,
and the date or event that ends it ("until the paper is submitted"), or
*indefinitely* when the user explicitly confirms that. An agent never
chooses the ending for the user.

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
  `context-lint --audit` lists every such line, so these permissions are
  reviewed now and then.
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

**Finished work.** When a piece of work is finished (a campaign, a release,
a migration), the user can retire the rules that applied only to it. A
short prohibition in `AGENTS.md` takes their place, for example:

```markdown
## Finished work

- The 2025 campaign is finished: do nothing for it without a new request
  from the user, and read its record before acting on one. Its retired
  rules are in `context/campaign-2025/record.md`.
```

- Only the rules the user retires move out. Privacy rules and prohibitions
  that still apply stay in `AGENTS.md`.
- The retired rules move verbatim into the record, under a heading that
  marks them as retired, with the date. Changing a rule's wording, here or
  anywhere in `AGENTS.md`, needs the user's approval.
- The record grants nothing. Its old permissions don't come back, and a new
  request covers only what it asks for.
- Where the work ended and its results belong in its state file; the
  prohibition only marks the boundary.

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
- A listed checkout that carries its own context root is a root of its own
  (the nearest root wins). A session started inside it follows the
  checkout's own `AGENTS.md` and never sees your list or the sentence above,
  and the lint checks edits there under the checkout's root. Start sessions
  for it from your workspace, and don't let agents update its context or
  logs.

## Frozen instruction copies

Rarely, a workspace keeps an old `AGENTS.md` or `AGENTS.override.md` as a
record (a snapshot taken before a change). Save new snapshots under another
name. For one that must keep its name, list it in the root's `AGENTS.md` with
the SHA256 of its bytes; the lint then holds it to that hash instead of the
size budget:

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
| `outputs/run-7/AGENTS.md` | `<64 hexadecimal digits>` | Snapshot before the 2026-09-29 change. |
```

A listed copy lies below the root, outside `context/`, `logs/`, `notes/` and
every Git checkout; a repository context root can't have any. A missing file, a bad
row, a duplicate or a changed hash is a problem. The exact rules are in
[scripts.md](scripts.md).

## The size budget

Every Markdown file in `context/` and `logs/`, and every set of instruction
files Codex loads together, stays within Codex's `project_doc_max_bytes`.

- **Why**
  - Codex silently cuts off its loaded instructions at that size. For
    context files, the limit keeps each read small. It doesn't promise a file
    fits in one tool read; when a read comes back truncated, read the rest in
    parts.
- **The value**
  - Both installation modes use [Codex’s default](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
    of 32,768 bytes (32 KiB). Workbench doesn't read your Codex settings.
    If your limit differs, [use your own budget](scripts.md#whats-the-size-budget)
    for the upgrade preview, installation, lint and audit. Pass
    `--budget-bytes N` on each call.
- **What counts**
  - Each Markdown file in `context/` and `logs/`, history
    included. And each set of instruction files Codex loads together, added
    up: in a plain folder, just that folder's file; in a repository, the
    first nonempty file (`AGENTS.override.md` before `AGENTS.md`) of every folder from
    the repository's top down to the working folder. A nested repository
    starts its own set; separate branches are never added together. Data files
    don't count, nor do third-party checkouts or matching frozen copies.
- The lint fails anything over the budget; `--audit` lists what is over 75%
  of it.
- **How to split**
  - Split a topic file by topic in the same area. Give each new file a
    header and index coverage, and list the old name under *Old names*.
  - For a log, move the oldest entries to `context/old/<topic>-log-<YYYY-MM>.md`.
  - For an `AGENTS.md`, move procedures and background into context files.
    Keep rules, prohibitions, privacy, standing permissions in force, and
    pointers in the instructions. A prohibition in force keeps its own line
    there even when its procedure moves.

## What the Workbench installs

The Workbench runs from the checkout selected at setup. Use
`workbench-setup` for help setting up or migrating, or run the same
installer, scaffold and check scripts from a terminal. [Getting started](getting-started.md)

- **Personal installation (default)**
  - Run `./install` in the checkout you chose. Both tools use your
    personal setup. `~/.agents/context-workbench` is the checkout
    or a link to it.
- **Project installation**
  - Run `./install --project DIR` in the checkout you chose. Both
    tools use the project’s setup. The project’s
    `.agents/context-workbench` is the checkout or a link to it.
  - The link is relative when the checkout is inside the project.
    If you share a checkout outside the project, make sure the agent
    has permission to read its files and run its scripts.

What changes in each case?

- **The rules**
  - Both personal clients point to [one file](templates/WORKBENCH.md)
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
    [Examples of what to ask](README.md#use-it)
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

Before a task calls for a personal lookup, the agent asks the project
installer for that user's effective directories. It reads only within
those directories under the tool's current permissions. An empty or
unverifiable choice means project skills only. Project skills take
precedence. When looking up a name across several selections, check
each eligible directory for that name before opening a match. If several
match, ask the user privately which one to use. A refusal that interrupts
this check leaves the unresolved step blocked. Keep names, paths and
contents private. Reading a skill permits no code execution.
A selected directory can be outside the project. It never becomes a
`--within` root for a script.

Check selected directories in their saved order. Use a separate tool
call for one path in one selected directory. List directories without
recursion. Keep errors visible and wait for the full result. Continue
only after a successful lookup or a clear file-not-found result.
Never batch personal lookups, run them in parallel or combine them with
project checks. Skip known exclusions and links or references that
leave the selection. An access denial, an approval requirement or an
unclassifiable error ends personal lookup for the session, even when
the command reports success.
Report what was unavailable and unchecked privately. Never retry or seek
wider access. When reporting an access denial, name any steps it blocks.
In that report, do not suggest changing permissions, trying the lookup
again or using another source for the missing guidance.
Continue independently permitted checks with their original
scope and exit status. A required project input that is unavailable blocks
its step and dependents. The same applies to a required personal skill or
guidance file when lookup is off or unavailable. Never recreate unavailable guidance
from its name, startup description or memory.
[Project wiring](scripts.md#project-wiring)

### What travels with a clone

In Git, track portable project instructions. Keep the local placement
record, user-specific skill settings, checkout or source link, and generated
skill links ignored. The
installer can add narrow ignore entries for its standard paths. For a
custom internal checkout, set up an applicable ignore rule or local Git
exclude first. Keep private checkout paths out of tracked files.

To [update a shared checkout](README.md#update), preview every affected
project before the first installer refresh. Run install and its check
for each project that uses the checkout. If either file is tracked or the managed
rules block differs from the selected checkout, use a matching checkout or
update the block explicitly through the project's review process. To stop
using project wiring on this machine, uninstall the local links and
Git placement record. Uninstall preserves tracked instructions and
initialized pairs, including plain-workspace placement.
To switch the whole project to personal wiring, review removal of the
tracked block and restore the personal standard field. Keep the checkout,
context and version field. [Project wiring](scripts.md#project-wiring)

### Private lists and preferences

Personal setup can register a root in the private known-roots list.
You can save a different list for each installation and account.
Scoped setup and audit use a list only when you explicitly select a
permitted private file. A named audit bypasses the list. Each entry in the
list is a path to check, so it grants neither permission to inspect a
folder nor trust in the code inside it. [The list of known roots](scripts.md#the-list-of-known-roots)

Your own rules and skills are your **personal layer**: they add to the
shared rules. You may choose another value when the standard names a
configurable default, such as your time zone or how chats receive decisions. Keep them in your own
`~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` (outside the Workbench's
managed blocks) and your own skill folders. [Make it yours](make-it-yours.md)
shows where each piece goes, with worked examples.

<a id="changes-and-adoption"></a>

## Project upgrades and verification

The [version field](versioning.md#2-check-your-project) marked `verified`
records the latest Workbench release the project has been verified
against. The installation and project structure passed checks at that
point. It makes no claim about the accuracy of the files or any
collaborator’s installation.
Keep the template’s *Workbench version* section in the project’s own
`WORKBENCH.md` so it works even without installed skills.

- **Compatibility**
  - Compare the major and minor numbers with the selected installation’s
    [project upgrade target](versioning.md). Stop project work on an
    older installed minor and offer to update it. For a newer minor,
    offer the owner [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project).
    Continue work independent of the upgrade. No change of major is defined.
- **Same minor**
  - If either version is a release candidate, explicitly
    [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release)
    before advancing the record. Keep candidate markers private.
  - For final releases, compare patches numerically. An
    older patch is compatible. Recommend an optional update here or in
    another thread and let the user keep it. Continue work either way.
    Matching versions need no action. On a newer patch automatically
    [verify the release](skills/workbench-maintain/SKILL.md#verify-a-release).
    No migration or separate log entry is needed for a patch.
- **Before an upgrade**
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
  - Require a clean, exact, trusted release, a passing installation
    check and plain lint of the entire root. Advance only on success
    within the assignment and the project’s editing and review rules.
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
    the baseline. Audit reports older, missing and legacy records.
    Preserve and resolve malformed or conflicting fields with the owner.

## Not part of the standard

- **Hooks**
  - Agents run the lint right after each change; nothing runs it for them.
- **A bootstrap file at each repository's top**
  - The only untracked file
    that could do it in a repository that tracks an `AGENTS.md` is an
    `AGENTS.override.md`, which would replace the tracked file. One global rule
    and `context-root` cover every repository and worktree instead.
- **Locks**
  - In a workspace, worktrees don't isolate the shared context:
    edits to the same shared file must not overlap. Rereading and targeted
    edits reduce conflicts; they don't prevent them. In a repository context root each
    branch carries its own copy, so state files and logs merge like code;
    entries appended to a log on two branches conflict at the end of the file
    (a `.gitattributes` line `logs/*.md merge=union` keeps both; leave the
    log's `as-of` alone when appending, or union keeps both header lines and
    the lint fails it).
- **General permission rules**
  - Both tools have their own rules for sensitive reads and documents that grant
    permissions. Project privacy rules and
    standing permissions live in each root's `AGENTS.md`; recording a
    permission there doesn't change what a tool allows.
- **Tool memory as a source of facts**
  - Memory is optional. Project facts and
    decisions live in context files, and the standard works with memory off.
