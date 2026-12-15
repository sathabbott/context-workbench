Context root: {{ROOT}} · standard: {{STANDARD}}

# {{NAME}}: instructions for agents

<What this workspace is, in two or three sentences.>

## Workbench version

**Wait for required placement and version checks.** Never request
task data, even a CSV header, before them, in parallel with them or
in the same batch. If a required check is missing, pending, denied, failed
or unclear, stop reads and report it. Do not offer to skip it.

After required holds and ownership checks, look for the installation
named by `standard:` without running it. If confirmed absent, recommend
and offer [setup](https://github.com/sathabbott/context-workbench#install)
and continue ordinary work under available rules. A broken link
or denial cannot establish absence. Never switch installations or
bypass placement, required rules or a denial.

In project mode, match `pwd -P` and the checkout to the private record.
If Workbench is present but the saved project path is confirmed stale,
pause Workbench until fixed. Confirm and read current parent rules or
confirm none apply here. The old record alone cannot prove this.
If unsure, pause and ask. Once confirmed, independent work like a
permitted CSV row count needs no Workbench command or version result.
Respect holds, privacy and known incompatibilities.

For personal installs or confirmed project placement, run the trusted
checkout’s `install --version` alone by absolute path.
Wait for success. Compare **Project upgrade target** with the major and
minor on line one before work. `verified` records the last release checked.
Check once per root per session and again if either input changes.

- Unknown major, invalid field or conflict → stop. Preserve the line
  for the owner.
- Older installed minor (including single-line v0.3 output) → stop
  project work. Explain and offer to update this checkout to the
  project’s minor, reinstall in the same mode and run its check.
  Keep the field even if old tools reject it. Resume once checks pass.
- Trial or dirty checkout with a reliable matching target → continue
  ordinary work. Never infer a patch.
- Same minor with `verified` and an exact release → compare patches
  numerically.
  Equal needs no action. Older installed patch → recommend updating.
  Ask once, even on read-only tasks, whether to update here, update
  in another thread or keep it. Continue work either way. Handle any
  approved update and checks within scope.
  Newer patch → automatically run `workbench-maintain` → *Verify a
  release*. Keep the field until the release is confirmed. Failure pauses
  only verification and work that needs it.
- Newer installed minor → continue ordinary work. Offer the owner the
  required `workbench-maintain` upgrade. Wait for approval before
  starting it or any work that needs it.
- Missing or recognized legacy field → with compatible or newer tools,
  continue independent work. Use *Upgrade a project* except at proven
  fresh setup for this target.

With permission to edit this file for the task, this rule authorizes
updating an existing `verified` field after successful patch checks.
The owner must approve the first `verified` entry during setup or
upgrade. For tracked files, use normal review on an authorized branch.
If permission is missing, give the owner the proposed line and defer.

**After any deferral**, even waiting for approval here, restart *Verify
a release*. Rerun `install --version`, the installer’s `--check` and plain
`context-lint` on the whole root. On failure keep the field. Just before
editing, reread the file and run `install --version` again. Never lower
the field or record a trial.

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
