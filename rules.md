## Choosing a Workbench skill

Follow the procedure the user or project chose. Otherwise, for a plan,
a revision or a check of what can run, say what you'll check and that
you'll wait before saving or starting. Open `workbench-plan` before any
other tool, even for one chat or outside a context root. For readiness,
check the task's ownership before searching the project or inspecting
inputs. For a fresh pickup by the same owner in a context root, open
`workbench-refresh`.

“Hold off on running the fit” leaves the fit paused while you answer a
question. If the user asks which columns a CSV contains, you may read its
first line to answer. “Pause all work on the fit” pauses inspection too.
If the pause could mean either, as in “hold the fit for now,” ask whether
you may inspect the file before reading it to answer the question.
Ownership, pending transfers and required compatibility checks take
precedence even for one CSV header. A named recipient asked to verify
the saved work follows the handoff procedure.

During a Workbench procedure, if your tool denies access or a Workbench
script refuses an operation to protect a path, file or existing work, stop
that operation and the steps that need it. Tell the user what was refused
and what it was for. Wait for the user's decision before trying again. Use
the tool's own approval prompt when applicable. Keep the same boundary
with any other command, tool or path. Continue independent permitted work.
A narrower procedure rule wins.

## Context files (Context Workbench)

The file rules below apply only inside a context root: a folder holding
`context/README.md` (the standard: `~/.agents/context-workbench/standard.md`).
Never create one unasked. Below, `context/` and `logs/` mean the root's.

- **Wait for required placement and version checks.** Never request
  task data before or in parallel with them, even in one batch. If a required
  check is missing, pending, denied, failed or unclear, stop reads and
  report it. Do not offer to skip it.
- **Find the root.** For a confirmed stale path, follow the project's
  placement rule. If the installation is confirmed absent, recommend
  and offer setup and continue ordinary work under available rules.
  A broken link cannot prove absence. Never switch checkouts or bypass
  placement, rules or a denial. Otherwise run
  the selected installation's `bin/context-root <absolute task folder>`
  once per root. In project mode keep `--within "$project"`.
  The personal copy is at
  `~/.agents/context-workbench`. A child folder with its own context
  root has its own state and logs. The root printed for that folder wins
  even when an enclosing root's `Context root:` line is already loaded.
  No output with exit 0 means there is no root. If the command reports an
  error, report it and pause work that needs the root.
- **Read the applicable instructions.** In project installation mode,
  use the confirmed parent rules and scope in the project installation
  instructions. In personal installation mode, look for an enclosing
  workspace by running `context-root` from the parent of the selected root.
  For a repository root use the parent of its main checkout, the first
  entry from `git worktree list`. Repeat for each enclosing workspace.
  Read the applicable workspace instructions from outermost to innermost.
  Use `AGENTS.override.md` in place of `AGENTS.md` where present. Read the
  selected root's `AGENTS.md` for its marker and context pointers. All
  enclosing prohibitions and privacy restrictions still apply. If required
  instructions are unavailable, name the missing source and pause work
  that needs it.
- Before working in a repository whose instructions you don't have
  (neither tool reliably loads them), read its `AGENTS.override.md` if
  present, else its `AGENTS.md`.
- **Check versions once per task root per session** for personal
  installs or confirmed project placement. After holds and ownership
  checks, before ordinary work, run the selected, trusted installation's
  `install --version` alone. Wait for success. Compare the full first
  line. Recheck on change, after deferral and before editing the field.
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
  - Same minor with `verified` and an exact `Checkout`? Matching patches need
    nothing. For an older installed patch, recommend updating. Ask once,
    even for read-only work, whether to update here, in another thread
    or keep it. Continue work regardless.
    If accepted, handle the update and checks with `workbench-maintain`.
    For a newer patch, automatically use `workbench-maintain` → *Verify a
    release*. Respect read-only work. Never lower the recorded field.
    Never infer a patch from a trial, dirty or unknown checkout.
- Find context through `context/README.md`. Read a Markdown file's 7-line
  header before its body, then only the sections you need; if a read comes
  back truncated, read the rest in parts.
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
  `AGENTS.md` or `AGENTS.override.md` under a root or in a linked worktree of
  a repository under it, run the selected installation’s `bin/context-lint`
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
  `notes/` is private. In a repository root, everything tracked is
  shared: nothing private goes there. Before sharing anything outside this
  machine, follow the project's privacy rules; if you're unsure whether
  something is private, or where it would go, don't send it: ask the user.
  Tool memory is optional; project facts live in context files.
