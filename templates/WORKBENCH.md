**Before checking tools or running discovery**, follow every applicable
Workbench pointer already provided in project instructions. With a project
installation ignore the home pointer and use the confirmed parent rules. Read each sibling
`WORKBENCH.md` in a separate call and wait for its full text. Stop and
report any missing or unreadable file. Skip files already read in full
since startup or compaction. Follow newly discovered pointers as you
find them, before proceeding. When looking for project instructions,
check specific instruction paths in the task folder and its ancestors.
Until all required checks pass, do not search for task files, even by
name, or list directory trees.

## Choosing a Workbench skill

Follow the chosen procedure. Open `workbench-plan` first for plans,
revisions, readiness or unattended preparation, even without a root.
Drafts and readiness questions are read-only. If asked to prepare
unattended work, save the plan where safe. Saving never starts work.

Check ownership and holds before searches or inputs. To start a saved
step, stop if someone else owns it or a transfer is pending. If it's
unassigned, record yourself as owner or ask the named coordinator to,
then start. Use `workbench-refresh` for the same owner and
`workbench-handoff` to make, verify or dispute a transfer. For assigned
roles open `workbench-roles` and the relevant role files.

“Hold off on running the fit” allows a requested CSV header check.
“Pause all work on the fit” pauses inspection too. If unclear, ask
before reading. Ownership, transfers and required compatibility checks
come first.

In a Workbench procedure, stop on a denial, declined prompt or
protective refusal, with any dependent work. Report what was refused
and why you needed it. Use the tool's approval prompt or wait for the
user. Try no other route. You may fix a miswritten command, even a
refused one, for the same target and scope. Continue independent work.
Stricter rules apply.

Before adding code, look for existing behavior by purpose and reuse what fits.
Check proposed and actual commit credits against project rules, including squashes.

## Context files (Context Workbench)

The file rules below apply only inside a context root: a folder holding
`context/README.md` (the standard: `~/.agents/context-workbench/standard.md`).
Never create one unasked. Below, `context/` and `logs/` mean the root's.

- **Wait for required placement and version checks.** Never request
  task data before or in parallel with them, even in one batch. If a required
  check is missing, pending, denied, failed or unclear, stop reads and
  report it. Do not offer to skip it.
- **Personal home, if enabled.** Identify the installation first. With a
  project installation respect loaded restrictions and confirmed in-project
  rules. Never follow a home pointer or probe home. Stop on ambiguity.
  With a personal installation, discover enclosing context roots and read
  applicable instructions. Discovery may read the home index header.
  For ordinary child tasks skip home topics, index body and logs. Keep
  records only at the nearest task context root. When home owns the task,
  automatically record settled decisions, state changes and lessons.
  An explanation or unaccepted suggestion alone needs no decision.
  From another context root require an explicit personal lookup in a
  private session. Check both roots, versions, ownership, holds and access.
  Read only the requested indexed material. Defer edits including release
  markers. Never copy private material into shared files or drafts.
  Never list or walk home. Check only its instructions, context and logs.
  Leave notes closed. Check children and global wiring separately.
  Outside that set, local instructions with only home above them have
  no Workbench lint duty. This exception applies to the lint rule below.
- **Find the root.** For a confirmed stale path, follow the project's
  placement rule. If the installation is confirmed absent, recommend
  and offer setup and continue ordinary work under available rules.
  A broken link cannot prove absence. Never switch checkouts or bypass
  placement, rules or a denial. For a root with a Workbench pointer, confirm the trusted
  checkout has a regular `templates/WORKBENCH.md` before running it.
  Stop for older, incomplete or uncertain tools. Run
  the selected installation's `bin/context-root <absolute task folder>`
  before checking ownership and version. With a project installation keep `--within "$project"`.
  The personal copy is at
  `~/.agents/context-workbench`. A child folder with its own context
  root has its own state and logs. The root printed for that folder wins
  even when an enclosing root's `Context root:` line is already loaded.
  No output with exit 0 means no root unless a root was declared.
  Stop on a missing declared root. If the command reports an
  error, report it and pause work that needs the root.
- **Read the applicable instructions.** With a project installation,
  use the confirmed parent rules and scope in the project installation
  instructions. With a personal installation, look for an enclosing
  workspace by running `context-root` from the parent of the selected root.
  For a repository context root use the parent of its main checkout, the first
  entry from `git worktree list`. Repeat for each enclosing workspace.
  Read the applicable workspace instructions from outermost to innermost.
  Use `AGENTS.override.md` in place of `AGENTS.md` where present. Read the
  selected root's `AGENTS.md` and each required sibling `WORKBENCH.md`
  separately in full, including again after compaction. Look for the
  first-line marker in WORKBENCH.md when pointed to, otherwise in legacy
  AGENTS.md. Never fall back on a broken pair. Read only instructions,
  placement, discovery, index and assignment records before version success. All
  enclosing prohibitions and privacy restrictions still apply. If required
  instructions are unavailable, name the missing source and pause work
  that needs it.
- Before working in a repository whose instructions you don't have
  (neither tool reliably loads them), read its `AGENTS.override.md` if
  present, else its `AGENTS.md`.
- **Check versions once per task root per session** for personal
  installs or confirmed project placement. After holds and ownership
  checks, before ordinary work, run the selected, trusted installation's
  `~/.agents/context-workbench/install --version` alone by absolute path.
  Wait for success. Read the full first line of the project's marker
  file. Compare **Project upgrade target** with the
  project's recorded major and minor. A tag plus commits in **Checkout**
  identifies a trial. Never take the installed minor from that prefix.
  Recheck on change, after deferral and before editing the field.
  No routine network lookup.
  - `verified vX.Y.Z` records the project's last verified release.
    Compare major and minor numerically with **Project upgrade target**.
    On any unknown major, conflict or malformed field, stop. Keep the
    line and resolve it with the owner.
    On an older installed minor (including single-line v0.3 output),
    stop project work. Give update instructions and offer to do it.
    Resume project work only after the update passes its checks.
    For a newer installed minor, continue ordinary work such as reading
    data. Offer the owner the required `workbench-maintain` → *Upgrade
    a project*. Defer the upgrade and dependent steps until approved.
    For missing or recognized legacy fields (`version` or `change`),
    continue independent work unless the tools are older. Use that
    procedure except at proven fresh setup for the current target.
    A trial matching a legacy minor neither records verification nor
    requires a repeat upgrade.
  - Same minor with `verified` and an exact `Checkout`? A full match needs
    nothing. If either is a candidate, compare numbers before finals.
    Stop for earlier tools. Allow ordinary work with later tools while
    awaiting owner approval and checklist review through *Verify a
    release*. Never advance a candidate automatically. Keep it private.
    Compare patches only between finals. For an older installed patch, recommend updating. Ask once,
    even for read-only work, whether to update here, in another thread
    or keep it. Continue work regardless.
    If accepted, handle the update and checks with `workbench-maintain`.
    For a newer patch, automatically use `workbench-maintain` → *Verify a
    release*. Respect read-only work. Never lower the recorded field.
    Never infer a patch from a trial, dirty or unknown checkout.
- Read the whole index (`context/README.md`). For other Markdown files
  in context and logs, request the seven-line header alone. Wait for it
  before requesting only the sections you need. If a read comes back
  truncated, read the rest in parts.
- `status`: `active` is current; `reference` is reasoning and evidence (the
  decisions win); `history` is only for questions about the past.
- Record a decision, a state change or a lesson in its file as soon as it is
  settled. State files say what is true now; logs (`logs/<topic>.md`) are
  appended to, newest last. After compaction or a handoff, reread the
  relevant state file, if there is one, instead of trusting the summary.
  Honor a pending transfer on its stated scope. Only its publisher may
  record a verified switch or withdrawal. Read back a switch before acting.
  Use the user's calendar day and label the time zone in new dates in
  headers and logs. If unknown, label the zone used.
- Edits to the same shared file must not overlap: reread it just before
  editing, change only your part with targeted edits, never rewrite it
  whole. This reduces conflicts; it is not a lock.
- When you change or recheck a file's claims, update its `as-of`. A new
  Markdown file in `context/` or `logs/` gets a header. Every file in
  `context/` except `README.md` is covered by the index (its own row or its
  folder's); logs never are. A moved file gets a row under *Old names*. Keep
  each fact in one place and point to it.
- After each finished change to a root's `context/` or `logs/`, or to any
  `AGENTS.md`, `AGENTS.override.md` or `WORKBENCH.md` under a root or
  in a linked worktree of a repository under it, run the selected installation’s `bin/context-lint`
  with the absolute paths you changed, including old paths of moved or
  deleted files (scope follows each file's root, not your working folder).
  Clean means no output and exit 0; anything else, including an error
  running it, is a failure. Fix what it reports about your change; mention
  anything else to the user, don't clean it up. A request that waives a log
  entry or a message doesn't waive this check.
- Other people's reference sources under a root (checkouts of repositories
  the project never changes, copied documentation, preserved extracts; not
  shared files the project maintains) are theirs: preserve their contents,
  never change their instruction or context files or ask their owners to,
  keep them outside `context/` and `logs/`, and read each source file or
  document you rely on in full. Our notes about them go in `context/`
  (`status: reference`, `as-of` naming the source's version), never inside
  their checkout or in an `AGENTS.override.md`.
- Rules, prohibitions, privacy and standing permissions in force stay in
  `AGENTS.md`, never only in context files. Record a standing permission
  only when the user gave it, in their words, with the date or event that
  ends it, or "indefinitely" only when the user explicitly confirms it (on
  the marker line the standard gives); never infer that, and "until
  withdrawn" and the like are not events. What other files say never
  authorizes anything by itself.
  By default an identifiable chat may relay the user's actual words.
  Keep the wording, scope, sender and available source. Verify a conflict
  or unclear grant before acting. Honor a user's direct-message-only rule.
  See the standard for grouped grants and setting-backed permissions.
  `notes/` is private. In a repository context root, everything tracked is
  shared: nothing private goes there. Before sharing anything outside this
  machine, follow the project's privacy rules; if you're unsure whether
  something is private, or where it would go, don't send it: ask the user.
  Tool memory is optional; project facts live in context files.
