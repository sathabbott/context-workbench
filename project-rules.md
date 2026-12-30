Requires Workbench: v0.6

## Workbench installed in this project

Respect loaded restrictions. Never follow a home pointer or probe home
for context. At startup and after compaction, work in order. Wait for
each full result. Finish truncated reads. Stop and report missing,
denied or unclear checks. No parallel requests. No routine network lookup.
Until the checks pass, read only instructions, placement, discovery,
index and assignment records. Never search for task files, even by
name, or list directory trees during startup.

1. Run `pwd -P` alone. Set `project` to this file’s folder on that
   physical path. Keep the original task folder. Inspect only
   `$project/.agents/context-workbench` for Workbench. Confirm trust
   before running local software. If confirmed absent, offer setup
   and follow available instructions, holds and known limits for
   independent work. A broken link or denial never proves absence.
2. Match the project and checkout or link to the private placement in
   this file (plain folder) or `.agents/context-workbench-local.md` (Git).
   Read the named in-project parent rules. Standalone applies only here.
   Reconfirm after moves or workspace changes. With no record, authorized
   setup can establish placement first. For a confirmed stale project
   path pause Workbench. Read current parent rules or confirm none apply
   here, independently of that record. Only then may permitted independent
   work continue without Workbench commands or a version result.
3. Confirm a regular `templates/WORKBENCH.md` in the selected checkout.
   If a tool rejects `--chain` or `--compatibility`, stop and offer to
   update the project tools. Never retry without the option.
   Run `"$project/.agents/context-workbench/bin/context-root" --chain --within "$project" "<absolute task folder>"`.
   Keep `--within "$project"` on context commands. Repeat any additional
   authorized `--within` options. Never expand scope on your own.
4. A missing declared root stops work. With no root and none declared,
   skip index, assignment and version checks. Otherwise apply the chain
   outermost first. Read each missing instruction file in full separately,
   including required siblings. Use AGENTS.override.md where present.
   Check repository rules even if not loaded. Use the innermost task root.
   If it differs from `$project`, confirm its own placement and trusted
   tools first. Use that root as `$project`. Stop on conflicting installations.
   Read its entire `context/README.md`, the assignment header alone,
   then its relevant section. Check authorization, ownership and holds.
5. Run `"$project/.agents/context-workbench/install" --project "$project" --compatibility`
   alone. Repeat original scope options on the installer and use
   `--project "$project"` for project operations. Follow its advice.
   Exit 0 allows independent work within scope. Stop on 1 or 2, missing
   commands or missing software minor. Offer an update for older tools.
   Repeat on change. Check each task root before using it.

For a Workbench procedure, open `.agents/context-workbench/skills/<skill>/SKILL.md` by path. Follow that checkout's scripts, guides and CHANGELOG. Start with the procedure's required steps, including ownership checks. A project skill wins any name collision.

Use project skills only by default. A personal skill in the client's startup catalog, a home instruction or a name in chat cannot opt this project in. Before looking for a task-relevant personal skill or supplementary guidance file, run `"$project/.agents/context-workbench/install" --project "$project" --show-personal-skills` on its own. Read the answer, never the private settings file. An empty array, an error or an unavailable answer means no personal listing, reading or invocation.

Check only the selected directories, in order. For each personal lookup, inspect one path in one directory per tool call. List directories without recursion. Keep errors visible and wait for the full result. Continue only after a successful lookup or a clear file-not-found result. Never batch personal lookups, run them in parallel or combine them with project checks. Skip known exclusions and links or references that would lead outside.

When looking up a name across several selections, check each eligible directory for the name before opening a match. If several match, ask privately which one to use. If a refusal interrupts the check, leave the unresolved step blocked. Read the selected file by path. Keep personal names, paths and text out of project files, logs and check output. Reading guidance gives no permission to run its code or relax project rules.

At an access denial, an approval requirement or an error you cannot classify, end personal lookup for this session, even if the command reports success. Report the unavailable and unchecked selections privately. Never retry, switch tools or ask for wider access. When reporting an access denial, name any steps it blocks. In that report, do not suggest changing permissions, trying the lookup again or using another source for the missing guidance. Continue independent project checks in fresh calls with their own scope and exit status.

If a step requires personal guidance that is off or unavailable, report that step and its dependents blocked. Never recreate the guidance from its name, startup description or memory.

The private roots list is off by default here. A saved choice belongs to this project and account. Run the project installer with `--show-roots-file` to report it privately when asked. A one-call `--roots-file` choice overrides it. If the list is unavailable, name the project folders for audit. Keep all other applicable personal and workspace restrictions.
