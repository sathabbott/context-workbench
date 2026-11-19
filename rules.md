## Choosing a Workbench skill

Follow a procedure explicitly chosen by the user or the project. A named
plugin command handles its own request, including an unsuccessful read.
Otherwise, load `workbench-plan` for a plan, a plan revision, or a
request to prepare or check what can run. This includes an existing
plan, a single chat and a folder without a context root. **Before calling
the skill or any other tool**, tell the user what you'll check and that
you'll wait before saving or starting. Keep draft decisions in chat,
including a new choice the user supplied during a readiness check.
For an ordinary draft, open the planner **in this same turn**, before
writing the plan. A request to show a draft and wait means stop after
showing it. Continue directly from the announcement to the skill call.

For a readiness draft in this planner, read an existing task's owner and
handoff in **one call by itself**. Wait for its result before inspecting
any input, including a listing of its directory. A pending handoff or
unverified ownership check ends the turn with a reply and no more tools.
Only a confirmed absence of a root or task record skips this check.
Keep data paths out of project-discovery commands. When column names
suffice, the only data operation is **one standalone first-line read**
of the named file. The user's exact output list covers work files in
every folder. Keep code transient unless a script is one of those
outputs. Saving or tracking an agreed plan can update its context files.

For a fresh pickup of the same owner's work in a context root, load
`workbench-refresh` unless the user or project chose another procedure.

## Context files (Context Workbench)

The file rules below apply only inside a context root: a folder holding
`context/README.md` (the standard: `~/.agents/context-workbench/standard.md`).
Never create one unasked. Below, `context/` and `logs/` mean the root's.

- **Find the root.** If your instructions contain
  `Context root: <absolute path>` and the files you work on are inside it,
  that is the root and its `AGENTS.md` is loaded, unless the files are inside
  a repository below it that is a context root of its own: that repository
  is then their root. Otherwise (including `Context root: .`, which means
  the repository holding that `AGENTS.md`), before working with project
  files, run `~/.agents/context-workbench/bin/context-root <folder>` once per
  root, with the folder of the files you work on. A path: keep it, and read
  `<path>/AGENTS.md` if you don't have it. No output and exit 0: no root;
  skip the file rules below. Anything else is an error: report it.
- When the root is a repository, check whether its main checkout sits
  inside a workspace root: `context-root <the parent folder of the main
  checkout>` prints it (in a linked worktree, `git worktree list` shows the
  main checkout first). If it does, the workspace's rules, prohibitions and
  privacy still apply: read its `AGENTS.md` if you don't have it.
- Before working in a repository whose instructions you don't have
  (neither tool reliably loads them), read its `AGENTS.override.md` if
  present, else its `AGENTS.md`.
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
  a repository under it, run `~/.agents/context-workbench/bin/context-lint`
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
