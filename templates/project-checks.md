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
