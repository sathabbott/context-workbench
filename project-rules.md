## Workbench installed in this project

For Workbench operations in this project use this project's installation, including on the first turn when personal Workbench rules or skills are also loaded. Resolve `.agents/context-workbench` from the folder containing this project block. Set `project` to the physical path reported by `pwd -P` in that folder. Run its scripts from there, passing `--within "$project"` to each context script and `--project "$project"` to its installer. A missing or unconfirmed installation needs the person's local setup before running any project code.

Before invoking local software, read the placement in this project's private `AGENTS.md` block (plain folder) or `.agents/context-workbench-local.md` (Git). Its project path must match this folder's current real path, and its selected Workbench must match the local checkout or link. Read the named in-project parent rules before working. A standalone confirmation applies to this placement alone. Reconfirm after moving or changing the enclosing workspace. If the basis, required rules or worktree metadata are unavailable, stop that operation and tell the person which setup step is missing.

When selecting a skill, read `.agents/context-workbench/skills/<skill>/SKILL.md` in this project and follow that copy's references. Use only explicitly permitted files.

The private roots list is off by default here. Check this project by naming it explicitly. For an explicitly selected accessible private list use the same `--roots-file` choice during setup and audit. Keep all other applicable personal and workspace restrictions.
