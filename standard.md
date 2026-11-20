# The Context Workbench standard

AI coding agents like Claude Code and Codex forget. A long conversation gets
compacted and loses detail; a new session starts from nothing. This standard
keeps what a project knows in plain files instead: what was decided, where
the work stands, what happened, and how far to trust each file. Any session,
in either tool, can read them and pick up where the last one stopped.

This file is the reference: you, or an agent, read the parts you need. What
agents load in every session is much shorter: the rules
([rules.md](rules.md)), which point back here. The scripts that check the
files are described in [scripts.md](scripts.md).

If you're new, read [Principles](#principles), [Layout](#layout) and
[Headers and the index](#headers-and-the-index).

| To find out how to… | Go to |
|---|---|
| Choose a workspace or repository root | [Layout](#layout) |
| Check which root and instructions apply | [How an agent finds the root](#how-an-agent-finds-the-root) |
| Write a header, index a file or map an old name | [Headers and the index](#headers-and-the-index) |
| Record current work or add a log entry | [State, logs and tasks](#state-logs-and-tasks) |
| Move a task to a different chat | [Transfer a task](#transfer-a-task) |
| Verify a relayed decision | [Decisions carried between chats](#decisions-carried-between-chats) |
| Record a standing grant or retire rules | [Standing permissions and finished work](#standing-permissions-and-finished-work) |
| Keep a source, checkout or snapshot of instructions | [Other people's material](#other-peoples-material) and [Frozen instruction copies](#frozen-instruction-copies) |
| Check or split files near Codex's size limit | [The size budget](#the-size-budget) |
| Find what an update installed or what a project needs to adopt | [What the Workbench installs](#what-the-workbench-installs) and [Changes and adoption](#changes-and-adoption) |

## Principles

1. **The conversation is temporary; files last.** Compaction shortens a
   conversation and can drop details, whether it happens automatically or on
   request. So settled decisions, state and lessons go into their file as
   soon as they're settled, kept apart from guesses. After compaction or a
   handoff, an agent rereads the relevant state file instead of trusting the
   summary.
2. **Read in layers, and stop as early as possible.** Always loaded: a few
   lines of rules and pointers. Then the index, in one read. Then a file's
   7-line header. Then only the section needed. Then the original source.
3. **One copy of each fact.** Point to it; don't copy it. Copies drift apart.
4. **Every file says how far to trust it**, in its header: `status`,
   `as-of` and `superseded-by`.
5. **State and history are separate.** A state file is rewritten to say what
   is true now. A log is only appended to. Dated "UPDATE:" paragraphs never
   pile up in a state file or an `AGENTS.md`.
6. **The always-loaded layer is small, but complete on rules.** `AGENTS.md`
   holds rules, prohibitions, privacy, standing permissions and pointers,
   never project state: it takes up room in every session. A prohibition or
   permission in force never lives only in a context file, which an agent
   might not read. When the user retires finished work's rules, a short
   prohibition takes their place
   ([Standing permissions and finished work](#standing-permissions-and-finished-work)).
7. **Checks are cheap, immediate and silent.** An agent runs the lint right
   after the change it checks, while it still knows what the change meant.
   A clean run prints nothing. The lint is a check agents run, not
   enforcement: there are no hooks.

## Layout

A **context root** is the folder that holds a project's context. It comes in
two kinds.

**A workspace**: a plain folder that holds the project's repositories. Its
context is untracked, so it can hold machine paths and private rules.

```
my-project/               # the context root: a plain folder, not a Git checkout
  AGENTS.md               # rules for agents; its first line names the root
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

**A repository**: the top folder of a Git repository, with its context
tracked and shared with everyone who can read the repository. Use it when
the context belongs with the code and contains nothing private.

```
my-repo/                  # the top of a Git repository
  AGENTS.md               # first line: "Context root: . · standard: …"
  CLAUDE.md
  context/README.md ...
  logs/<topic>.md
```

A repository root has no `notes/`: private writing never goes into a
repository. Everything tracked there must be fine for every reader to see.

- The folder names are the same in every project: `context/`, `logs/`,
  `notes/`.
- **Roots don't nest, with one exception:** a repository root may sit inside
  a workspace root (say, a shared repository with its own context, checked
  out in your private workspace). Each file belongs to the nearest root
  above it, so when you work on the repository's files, its `context/` is
  the context. The workspace's rules, prohibitions and privacy still apply
  there. Neither tool reliably loads the workspace's `AGENTS.md` in a
  session started inside the repository, so the rules tell an agent working
  there to read it.
- **The root's `AGENTS.md`** starts with one line naming the root:

  ```
  Context root: <absolute path> · standard: ~/.agents/context-workbench/standard.md · change N
  ```

  A repository root writes `.` instead of the absolute path, because the
  path is different on every clone (and often private). ` · change N` is the
  root's adoption checkpoint ([Changes](#changes-and-adoption)); a line
  without it is still valid. The rest of `AGENTS.md` holds the project's
  rules, prohibitions, privacy, standing permissions and pointers.
  Procedures and background go into context files.
- **`CLAUDE.md`** is `@AGENTS.md` (Claude Code's import line) plus anything
  only Claude needs. The first line stays in `AGENTS.md`, never `CLAUDE.md`,
  because Codex reads only `AGENTS.md`. Recent Claude Code can read
  `AGENTS.md` by itself, but by default only when there is no `CLAUDE.md`
  in the working folder or above. So keep a `CLAUDE.md` in every root: a
  root without one, inside a workspace that has one (a repository root,
  say), would have its `AGENTS.md` skipped; and a workspace's own
  `CLAUDE.md` keeps its rules loading the same way in every session.
- In a project without a context root, you can still ask for a plan in
  chat. The context-file rules start when the project has a root. An
  agent creates `context/` only when you ask.

## How an agent finds the root

The two tools load instructions differently:

- **Claude Code** loads every `CLAUDE.md` from the working folder upwards,
  and ones in subfolders when it works there. It loads the Workbench rules
  through an import line in `~/.claude/CLAUDE.md`. In a session started
  below the root, the root's `CLAUDE.md` import of `@AGENTS.md` points
  outside the working folder: Claude Code asks once per project before
  loading such imports, and if you decline, they stay off.
- **Codex** loads `AGENTS.md` files from the top of the Git repository down
  to the working folder; in a plain folder, only the working folder's. An
  `AGENTS.override.md` replaces the `AGENTS.md` in its folder. The Workbench
  rules live in a marked block in Codex's own `AGENTS.md` (`~/.codex/AGENTS.md`,
  or in `$CODEX_HOME`). Codex doesn't reliably tell the model which folder
  each file came from.

So a Codex session started in `my-project/analysis` never sees
`my-project/AGENTS.md`. The rules cover this:

1. **The first line.** If an agent's instructions contain
   `Context root: <absolute path>` and the files it works on are inside that
   path, that is the root, and its `AGENTS.md` is loaded. The exception: files
   inside a repository below it that is a context root of its own belong to
   that repository's root.
2. **Otherwise, `context-root`.** The agent runs
   `~/.agents/context-workbench/bin/context-root <folder>`, with the folder
   of the files it works on, once per root. It keeps the absolute path it
   prints and reads `<path>/AGENTS.md`. This includes a repository root,
   whose first line says only `.`. From a linked worktree outside any root,
   `context-root` answers with the root of the worktree's main checkout.
3. **A repository root inside a workspace.** When the repository's main
   checkout sits inside a workspace root, the agent also reads the
   workspace's `AGENTS.md`: its rules, prohibitions and privacy still apply.
   Running `context-root` on the main checkout's parent folder finds it (in a
   linked worktree, `git worktree list` shows the main checkout first).
4. **Repository instructions.** Before working in a repository whose
   instructions it doesn't have, the agent reads that repository's
   `AGENTS.override.md` if there is one, otherwise its `AGENTS.md`.

`context/` and `logs/` always mean the root's.

## Headers and the index

### The header

Every Markdown file in `context/` and `logs/` starts with exactly these seven
lines (the keys can be in any order):

```
---
status: active | reference | history
topic: one line: what the file holds
as-of: YYYY-MM-DD · <time zone> · <what was checked, optional>
read-when: when an agent should read it
superseded-by: — | <where to look instead>
---
```

- It's a flat `key: value` format, not YAML: the value is the rest of the
  line. No key is empty, and there are no other lines.
- **`status`:** `active` is current: act on it. `reference` is reasoning and
  evidence: where it differs from a decision, the decision wins. `history`
  is only for questions about the past, never for current facts.
- **`as-of`** is the date of the latest change or recheck of the file's
  claims. Use the user's calendar day and label the time zone, for example
  `as-of: 2026-11-17 · America/Chicago`. A new root's index uses the local
  UTC offset. You can add another ` · ` and the commit or version checked.
  If the user's zone is unknown, label the zone you used. Older headers
  remain valid. Change it when you change or recheck claims, not for formatting, and never
  just to quiet the lint.
- **`superseded-by`** is `—`, or paths, or a short description. A value
  without spaces is read as paths: separated by commas (no spaces), relative
  to `context/` or starting with `~/`, a `#section` allowed. A value with a
  space is a description. The lint checks paths inside the root's `context/`
  and `logs/`. A finished `history` file may have no successor.
- Other files in `context/` (data, scripts) need no header, only index
  coverage (their own row or a folder's). Template: `templates/header.md`.

**Optional evidence notes.** When a claim's evidence isn't clear from the
text, links or records around it, you can add a short note beside it:
*Source* (a link, with the version or date seen), *Checked* (what was checked,
how, and when) or *Recheck* (the event or date after which to check it again
before relying on it). They're optional and ask nothing of anyone else: no
new header fields, no backfilling.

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

- **A state file** says what is true now and is rewritten as that changes.
  Give each active task one clearly labelled current section in the state
  file that owns it: what the task is, its scope, who is doing it, what is
  done, what's next (or "nothing"), and what to read before continuing. The
  index and `AGENTS.md` point there. A heading or an old plan by itself
  doesn't say what the current task is.
- **A log** (`logs/<topic>.md`) gets one entry per session, appended at the
  end: the date in the user's time zone with its label, what changed,
  decisions and where they're recorded, open
  questions (template: `templates/log.md`). Never rewrite an old entry;
  append a correction instead.
- When a task finishes, update its current section, and relabel old
  headings that could look current. Keep their content as dated history.

For upkeep, use the project's existing upkeep log, or start one if needed.
Follow the project's writer assignments. A check across several projects
returns proposed repairs to each owner.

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
  `Covered grants: summary exports and report uploads.` If report uploads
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

- **They're theirs.** Never change their instruction or context files, and
  never ask their owners to change them for you. Keep the contents of copied
  sources and where they came from intact: no headers of ours, no splitting,
  no rewriting. Moving one is fine when a migration plan agrees it.
- **Keep them outside `context/` and `logs/`**, whatever their extension.
- **Read what you rely on in full.** Choose the source files or documents a
  task needs, then read each of those completely, in parts if needed. (Our
  own context files are different: there you read only the sections you
  need.) If you only have an extract, say so. For a source that isn't text
  (a PDF of a paper, an image), look at the file itself rather than
  extracted text.
- **Notes about them are ours**, in `context/`: `status: reference`, with an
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
every Git checkout; a repository root can't have any. A missing file, a bad
row, a duplicate or a changed hash is a problem. The exact rules are in
[scripts.md](scripts.md).

## The size budget

Every Markdown file in `context/` and `logs/`, and every set of instruction
files Codex loads together, stays within Codex's `project_doc_max_bytes`.

- **Why:** Codex silently cuts off its loaded instructions at that size. For
  context files, the limit keeps each read small. It doesn't promise a file
  fits in one tool read; when a read comes back truncated, read the rest in
  parts.
- **The value** is `project_doc_max_bytes` in Codex's `config.toml` (a
  top-level key; `~/.codex/config.toml`, or in `$CODEX_HOME`) when you have
  set it, otherwise Codex's default: 32768 bytes (32 KiB), checked in Codex
  0.166.
- **What counts:** each Markdown file in `context/` and `logs/`, history
  included. And each set of instruction files Codex loads together, added
  up: in a plain folder, just that folder's file; in a repository, the
  selected file (`AGENTS.override.md` over `AGENTS.md`) of every folder from
  the repository's top down to the working folder. A nested repository
  starts its own set; separate branches are never added together. Data files
  don't count, nor do third-party checkouts or matching frozen copies.
- The lint fails anything over the budget; `--audit` lists what is over 75%
  of it.
- **How to split:** a topic file into several files by topic in the same
  area, each with a header and index coverage, the old name under *Old
  names*; a log, by moving its oldest entries to
  `context/old/<topic>-log-<YYYY-MM>.md`; an `AGENTS.md`, by moving
  procedures and background into context files and keeping rules,
  prohibitions, privacy, standing permissions in force, and pointers. A
  prohibition in force keeps its own line there even when its procedure
  moves.

## What the Workbench installs

The Workbench lives in a clone at `~/.agents/context-workbench/`. Its
`install` script wires it into both tools (the [README](README.md) has the
steps); nothing in the clone is edited locally. Updating is `git pull`, then
`install` again to refresh the copy Codex reads.

- **The rules** ([rules.md](rules.md)), the text both tools load in every
  session: Claude Code through an import line in `~/.claude/CLAUDE.md`, Codex
  through a marked block in its own `AGENTS.md`. These rules direct planning
  requests to the planner, including outside a context root. The context-file
  procedures apply inside a root.
- **The scripts** in `bin/`: `context-root`, `context-init`,
  `context-lint`, and `context-audit` ([scripts.md](scripts.md)).
- **The skills** in `skills/`, each linked into `~/.claude/skills/` and
  `~/.agents/skills/` (where Codex finds personal skills):
  `workbench-setup` (set up or migrate a project), `workbench-plan` (plan a
  task for one or more chats, or prepare work to start later),
  `workbench-handoff` (pass an existing assignment to another chat),
  `workbench-check` (check named projects, or all known roots, and the
  installation), `workbench-maintain` (reorganise, slim,
  retire finished work, upgrade), `workbench-refresh` (save where things
  stand before stopping or starting fresh, and pick up) and `workbench-help`
  (explain the Workbench).
- **The templates** in `templates/`. They aren't named `AGENTS.md` or
  `CLAUDE.md`, so no tool loads them as instructions.

Your own rules and skills are your **personal layer**: they add to the
shared rules. You may choose another value when the standard names a
configurable default, such as your time zone or how chats receive decisions. Keep them in your own
`~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` (outside the Workbench's
line and block) and your own skill folders. [Make it yours](make-it-yours.md)
shows where each piece goes, with worked examples.

## Changes and adoption

The [CHANGELOG](CHANGELOG.md) numbers the changes that existing roots have to
act on, each with what they must do. A root records the last change it has
taken on at the end of its `AGENTS.md` first line: ` · change N`. That number
never pins anything: every root runs the current Workbench. No number means
adoption is unrecorded. `context-init` writes the latest number in a new,
empty root, never in a migration. The `workbench-maintain` skill's *Upgrade a
project* takes a root through the changes since its number, and
`context-lint --audit` reports a missing or older one.


In a repository root the number is shared with everyone through Git. If the
lint says it is later than your CHANGELOG's latest change, your Workbench is
behind: update it (`git pull`, then `install`). Update yours before upgrading
a shared root.

## Not part of the standard

- **Hooks.** Agents run the lint right after each change; nothing runs it
  for them.
- **A bootstrap file at each repository's top.** The only untracked file
  that could do it in a repository that tracks an `AGENTS.md` is an
  `AGENTS.override.md`, which would replace the tracked file. One global rule
  and `context-root` cover every repository and worktree instead.
- **Locks.** In a workspace, worktrees don't isolate the shared context:
  edits to the same shared file must not overlap. Rereading and targeted
  edits reduce conflicts; they don't prevent them. In a repository root each
  branch carries its own copy, so state files and logs merge like code;
  entries appended to a log on two branches conflict at the end of the file
  (a `.gitattributes` line `logs/*.md merge=union` keeps both; leave the
  log's `as-of` alone when appending, or union keeps both header lines and
  the lint fails it).
- **General permission rules** (sensitive reads, documents that grant
  permissions): both tools have their own. Project privacy rules and
  standing permissions live in each root's `AGENTS.md`; recording a
  permission there doesn't change what a tool allows.
- **Tool memory as a source of facts.** Memory is optional. Project facts and
  decisions live in context files, and the standard works with memory off.
