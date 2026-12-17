# Check settings and memory

Use this page for the global part of a multi-project check, for a named
setting in one project, or for the memory check during setup.

**Project installation.** When project instructions name the Workbench, use the
installed copies they name and add `--within <project folder>` to
`context-lint` and `context-audit` below (paths here are for a personal installation).
Check only the instruction files, settings and memory folders the project
or user names; don't probe the home folders listed below, even if a
registry or memory is missing. Say which checks weren't run. Reading, not
changing, is yours to do; changing global instructions or settings needs
the user. See
[Personal and project installations](../workbench-setup/SKILL.md#personal-and-project-installations).

## Check standing permissions in the global instructions

1. **Find the instructions each tool uses.** Start with `AGENTS.md` and
   `AGENTS.override.md` in the active Codex home (`$CODEX_HOME` or
   `~/.codex`) and `CLAUDE.md` in the active Claude Code home
   (`$CLAUDE_CONFIG_DIR` or `~/.claude`). Check the precedence for the
   installed client. Report an instruction file that is hidden by an
   override or whose use you couldn't confirm.
2. **List the standing grants and their terms.** Check each instruction
   source once. To find indefinite markers, run
   `~/.agents/context-workbench/bin/context-lint --audit-permissions <absolute instruction file>`.
   Read the relevant records for the names covered by each marker, dates
   or events that end other grants, and the source of the user's decision.
   Flag missing or unclear evidence. Keep exact wording and sources in
   the user's private report where appropriate.
3. **Follow named setting pointers** in these instructions and the
   selected projects' permission records. A pointer should identify the
   owning setting and scope and carry the user's actual grant or a
   permitted reference to it. If you know of a setting-backed grant that
   lacks a pointer, flag it for the user to review.

## Check a setting

Check only the named file and entry, such as a configuration key or a
rule inside a managed setting. Keep the value out of tool output and
reports when a safe summary will do. Leave authentication stores,
credentials and unrelated settings alone. If access is restricted,
report where the check stopped.

If the installed client offers a supported read-only configuration view
or diagnostic, inspect the part that covers this setting. Use the
installed client's help to check what the command reads. For example,
check whether the open Codex session offers `/debug-config`, or whether
the Claude Code CLI's `claude doctor` offers relevant settings
diagnostics for the trusted folder you're checking. Use a local view
that can be read without showing credentials, starting a new model
session or changing settings. If the diagnostic can contact a service,
write files or apply fixes, use an existing relevant result or report
that the diagnostic is unavailable for this check.

If there's authorized evidence from a particular prior session, check
the setting in that session's configuration report or tool-produced
startup metadata. Read only the pertinent metadata for the session the
user identified. Leave conversation messages and other sessions alone.
Check the client version, profile and scope before using the evidence.
For example, a saved review session can show policy input that its
reviewer actually received, while a configuration display can show
current declarations. Report each observation where it applies.

| Say this | When you have this evidence |
|---|---|
| Declared | The named entry is present in the identified file. Say if the entry is missing from that file. |
| Warned about | A supported diagnostic reports a warning about the entry. Summarize the warning. |
| Reflected in a prior session | Relevant tool-produced evidence shows what that particular session received. Give its scope without exposing identifiers in shared output. |
| Unknown | The available evidence leaves the answer open. For example, a view may omit a managed key. |
| Unavailable | The relevant access, client diagnostic or session evidence was unavailable. Say which and why. |

Report a declaration, warnings and session evidence separately when all
are available. Confirm the user's grant from its own source. Evaluate
any claim that the setting is enforced now using evidence for the
current client, session and scope.

## Check a tool-memory location

1. **Identify a memory directory in scope.** Use a path the user supplied
   or the installed tool's own path display or documented metadata for
   the project. For example, a Claude Code session may show its
   auto-memory location in `/memory`. Use that view only to read the
   path. For a setup or migration, include old locations the user is
   bringing into the new project.
2. **Verify the original project path.** Use a tool-produced mapping
   that identifies both paths or ask the user to confirm the pair. A
   folder name with separators replaced can match more than one path.
   Leave the mapping open if you have only the folder name, conflicting
   records, or several plausible projects.
3. **Check the paths without opening the memory files.** Run
   `~/.agents/context-workbench/bin/context-audit --memory <directory> --original-project <project>`.
   Omit `--original-project` if you couldn't verify it. Use absolute
   paths. A missing final folder under a present parent is evidence that
   the recorded path is absent. An absent parent, symlink, denied access
   or known offline mount needs confirmation.
4. **Report any stale or ambiguous locations to the user.** Offer to
   preserve useful material with the responsible project owner. Get a
   separate request before reading memory contents for that work,
   moving them or removing them. Keep memory contents, transcript
   details and account information out of shared reports.
