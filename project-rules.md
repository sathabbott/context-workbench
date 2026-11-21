## Workbench installed in this project

For Workbench operations in this project use this project's installation, including on the first turn when personal Workbench rules or skills are also loaded. Resolve `.agents/context-workbench` from the folder containing this project block. Set `project` to the physical path reported by `pwd -P` in that folder. Run its scripts from there, passing `--within "$project"` to each context script and `--project "$project"` to its installer. A missing or unconfirmed installation needs the person's local setup before running any project code.

Before invoking local software, read the placement in this project's private `AGENTS.md` block (plain folder) or `.agents/context-workbench-local.md` (Git). Its project path must match this folder's current real path, and its selected Workbench must match the local checkout or link. Read the named in-project parent rules before working. A standalone confirmation applies to this placement alone. Reconfirm after moving or changing the enclosing workspace. If the basis, required rules or worktree metadata are unavailable, stop that operation and tell the person which setup step is missing.

For a Workbench procedure, open `.agents/context-workbench/skills/<skill>/SKILL.md` by path. Follow that checkout's scripts, guides and CHANGELOG. Start with the procedure's required steps, including ownership checks. A project skill wins any name collision.

Use project skills only by default. A personal skill in the client's startup catalog, a home instruction or a name in chat cannot opt this project in. Before looking for a task-relevant personal skill or supplementary guidance file, run `"$project/.agents/context-workbench/install" --project "$project" --show-personal-skills` on its own. Read the answer, never the private settings file. An empty array, an error or an unavailable answer means no personal listing, reading or invocation.

Check only the selected directories, in order. For each personal lookup, inspect one path in one directory per tool call. List directories without recursion. Keep errors visible and wait for the full result. Continue only after a successful lookup or a clear file-not-found result. Never batch personal lookups, run them in parallel or combine them with project checks. Skip known exclusions and links or references that would lead outside.

When looking up a name across several selections, check each eligible directory for the name before opening a match. If several match, ask privately which one to use. If a refusal interrupts the check, leave the unresolved step blocked. Read the selected file by path. Keep personal names, paths and text out of project files, logs and check output. Reading guidance gives no permission to run its code or relax project rules.

At an access denial, an approval requirement or an error you cannot classify, end personal lookup for this session, even if the command reports success. Report the unavailable and unchecked selections privately. Never retry, switch tools or ask for wider access. When reporting an access denial, name any steps it blocks. In that report, do not suggest changing permissions, trying the lookup again or using another source for the missing guidance. Continue independent project checks in fresh calls with their own scope and exit status.

If a step requires personal guidance that is off or unavailable, report that step and its dependents blocked. Never recreate the guidance from its name, startup description or memory.

The private roots list is off by default here. Check this project by naming it explicitly. For an explicitly selected accessible private list use the same `--roots-file` choice during setup and audit. Keep all other applicable personal and workspace restrictions.
