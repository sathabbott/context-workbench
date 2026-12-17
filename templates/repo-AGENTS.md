## Context Workbench

Read and follow [WORKBENCH.md](WORKBENCH.md) in a separate tool call.
Wait for the full result before requesting any task data. Never combine
these reads or run them in parallel. If you cannot read the file, stop
and report it. After compaction, read it again before continuing.

# {{NAME}}: instructions for agents

<What this repository context root shares with collaborators.>

## Finding context

- `context/README.md` indexes the context files. Read a file's 7-line header
  before its body.
- `logs/<topic>.md`: session logs, newest last. Read the last few entries at
  the start; append an entry at the end of every session.

## Rules

<Prohibitions and project rules. They live here, never only in context files.>

## Standing permissions

<Permissions the user gave beyond a single request, in their words: what each
covers, the date given, and the date or event that ends it (or
"indefinitely", only if the user explicitly confirms it, with the marker
line the standard gives). Leave this section out if there are none.>

## Privacy

Everything tracked here is visible to everyone who can read the repository.
Private writing stays outside it. `<What else must never be committed.>`
