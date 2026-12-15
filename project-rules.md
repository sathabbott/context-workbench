## Workbench installed in this project

Start in this block's folder. Use only this project's Workbench even with personal rules or skills loaded. **Wait for required checks before requesting task data.**

1. Set `project` from `pwd -P`. Inspect `.agents/context-workbench` without running it. If confirmed absent, recommend and offer setup and continue ordinary work under available rules without Workbench. A broken link or denial cannot prove absence. Never substitute a home copy.
2. **Before running local software**, match `pwd -P` and the checkout or link to the private record in `AGENTS.md` (plain folder) or `.agents/context-workbench-local.md` (Git). Read the named in-project parent rules. Standalone applies only here. Reconfirm after moves or enclosing workspace changes. Stop and report missing placement, required rules or worktree metadata.
   - If Workbench is present but the saved project path is confirmed stale, pause Workbench until fixed. Confirm and read current parent rules or confirm none apply here. The old record alone cannot prove this. If unsure, pause and ask. Once confirmed, independent work like a permitted CSV row count needs no Workbench command or version result.
3. Only after confirming placement, run `"$project/.agents/context-workbench/install" --version` alone. Wait for success and compare versions as below. Pass `--within "$project"` to each context script and `--project "$project"` to other installer commands. Repeat any original `--within` options on installer commands. Confirm any extra scope with the person who set up the project.

For a Workbench procedure, open `.agents/context-workbench/skills/<skill>/SKILL.md` by path. Follow that checkout's scripts, guides and CHANGELOG. Start with the procedure's required steps, including ownership checks. A project skill wins any name collision.

Use project skills only by default. A personal skill in the client's startup catalog, a home instruction or a name in chat cannot opt this project in. Before looking for a task-relevant personal skill or supplementary guidance file, run `"$project/.agents/context-workbench/install" --project "$project" --show-personal-skills` on its own. Read the answer, never the private settings file. An empty array, an error or an unavailable answer means no personal listing, reading or invocation.

Check only the selected directories, in order. For each personal lookup, inspect one path in one directory per tool call. List directories without recursion. Keep errors visible and wait for the full result. Continue only after a successful lookup or a clear file-not-found result. Never batch personal lookups, run them in parallel or combine them with project checks. Skip known exclusions and links or references that would lead outside.

When looking up a name across several selections, check each eligible directory for the name before opening a match. If several match, ask privately which one to use. If a refusal interrupts the check, leave the unresolved step blocked. Read the selected file by path. Keep personal names, paths and text out of project files, logs and check output. Reading guidance gives no permission to run its code or relax project rules.

At an access denial, an approval requirement or an error you cannot classify, end personal lookup for this session, even if the command reports success. Report the unavailable and unchecked selections privately. Never retry, switch tools or ask for wider access. When reporting an access denial, name any steps it blocks. In that report, do not suggest changing permissions, trying the lookup again or using another source for the missing guidance. Continue independent project checks in fresh calls with their own scope and exit status.

If a step requires personal guidance that is off or unavailable, report that step and its dependents blocked. Never recreate the guidance from its name, startup description or memory.

The private roots list is off by default here. A saved choice belongs to this project and account. Run the project installer with `--show-roots-file` to report it privately when asked. A one-call `--roots-file` choice overrides it. If the list is unavailable, name the project folders for audit. Keep all other applicable personal and workspace restrictions.
