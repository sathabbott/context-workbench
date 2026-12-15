Context root: {{ROOT}} · standard: {{STANDARD}}

# {{NAME}}: instructions for agents

<What this workspace is, in two or three sentences.>

## Workbench version

`verified` on line one is the latest Workbench release this project
passed checks with. After required holds and ownership checks, look for
the installation named by `standard:` without running it. If absent,
recommend and offer
[setup](https://github.com/sathabbott/context-workbench#install).
Continue ordinary work without Workbench under available rules. Never
switch installations or bypass placement, required rules or a denial.

For a project installation first match `pwd -P` and the checkout to the
private placement record, even for a version check. If stale, pause
Workbench. Independent work can continue only after confirming and
reading the current parent rules or confirming none apply. If unsure,
pause and ask the owner.

With trusted tools in place, run `install --version` locally before
ordinary work, once per session. Recheck on change and before editing
the version field.

- Older installed minor (including single-line v0.3 output) → stop
  project work. Give update instructions (update the selected checkout
  to the project’s minor, reinstall in the same mode, run its check)
  and offer to do it. Keep the version field even if old tools reject it.
  Resume project work only after the update passes its checks.
- Same minor → compare exact patches numerically. Equal needs no action.
  Older installed patch → recommend updating and ask once, even on a
  read-only task. Offer to update here, update in another thread or
  keep it. Continue ordinary work either way. Handle an accepted
  update and its checks in the authorized scope.
  Newer patch → run `workbench-maintain` → *Verify a release*
  automatically. Keep the field until the release is confirmed.
- Newer installed minor → continue ordinary work such as reading data.
  Offer the owner the required `workbench-maintain` project upgrade.
  Only the upgrade and work that needs it wait for approval.
- Missing or legacy field → use *Upgrade a project* unless finishing
  a proven fresh setup at the current project upgrade target.

With permission to edit this file for the task, this rule authorizes
updating an existing `verified` field after successful patch checks.
The owner must approve the first `verified` entry during setup or
upgrade. For tracked files, use normal review on an authorized branch.
If permission is missing, give the owner the proposed line and defer.
Just before editing, reread the file and rerun `install --version`.
Never downgrade or record a trial.
On an unknown major, invalid field or conflict, stop and preserve the
line for the owner.

## Finding context

- `context/README.md` indexes the context files. Read a file's 7-line header
  before its body.
- `logs/<topic>.md`: session logs, newest last. Read the last few entries at
  the start; append an entry at the end of every session.
- `notes/` is private writing: never in a repository, never shared.

## What is where

| Path | What |
|---|---|
| `context/` | Context files (index: `context/README.md`). |
| `logs/` | Session logs. |
| `notes/` | Private notes. |

## Rules

<Prohibitions and project rules. They live here, never only in context files.>

## Standing permissions

<Permissions the user gave beyond a single request, in their words: what each
covers, the date given, and the date or event that ends it (or
"indefinitely", only if the user explicitly confirms it, with the marker
line the standard gives). Leave this section out if there are none.>

## Privacy

<What is private, and where it must never go.>
