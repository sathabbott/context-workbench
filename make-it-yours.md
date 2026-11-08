# Make it yours

Context Workbench gives everyone the same shared rules. You'll also have
habits of your own: how you want commits labelled, a skill you wrote, a tool
you always want an agent to check first. This guide shows where those go so
that they work alongside the Workbench, and so that `git pull` never
collides with them.

## Two layers

- **The shared layer** is the Workbench clone at
  `~/.agents/context-workbench/`. You never edit it. Updates arrive with
  `git pull` (then run `./install` again to refresh the Codex copy of the
  rules).
- **Your personal layer** is everything else in your tool settings:
  - your own lines in `~/.claude/CLAUDE.md` (Claude Code reads this in every
    session);
  - your own sections in `~/.codex/AGENTS.md` (Codex's equivalent), outside
    the Workbench's marked block;
  - your own skills, in `~/.claude/skills/` and `~/.agents/skills/`.

**The one rule: add, don't override.** A personal rule can add to the shared
rules or make them stricter for you. It never quietly switches one off. If a
shared rule gets in your way, say so (open an issue) rather than working
around it: then everyone benefits from the fix.

## Where things go

| You want… | Put it in | Notes |
|---|---|---|
| A rule for every Claude Code session | `~/.claude/CLAUDE.md`, as its own line or section | Keep the Workbench's import line (`@~/.agents/context-workbench/rules.md`) as it is. |
| The same rule for Codex | `~/.codex/AGENTS.md`, outside the `context-workbench` block | Codex has no import, so you write the rule there too. Never edit inside the block: install overwrites it. |
| A rule for one project only | That project's `AGENTS.md` | Project rules belong to the project, not to you. |
| Your own skill | A folder with a `SKILL.md`, linked into `~/.claude/skills/<name>` and `~/.agents/skills/<name>` | Keep the skill's folder wherever you maintain it; link it into both. |

## Worked example: labelling AI-assisted commits

Suppose you want every commit an agent makes for you to say that it was AI
generated, but you never want the agent listed as a contributor.

1. Open `~/.claude/CLAUDE.md` and add, below the Workbench's import line:

   ```markdown
   ## Commits

   - Commits you make for me carry `> 🤖 AI generated content` as the first
     line of the body, right after the title.
   - Never list yourself as a Git contributor: no `Co-authored-by` trailer,
     and the author and committer stay my own Git identity.
   ```

2. Add the same section to `~/.codex/AGENTS.md`, above or below the
   `context-workbench` block (not inside it).
3. Start a new session in each tool and ask the agent what it will put in a
   commit message. It should describe your label and no co-author line.

This adds to the shared rules (they say nothing about commit messages), so
nothing is overridden.

## Worked example: wiring in a skill of your own

Suppose you keep a skill in one of your own projects, say
`~/projects/my-tools/usage-check/SKILL.md`, and you want both tools to find
it.

1. Link it into both skill folders:

   ```bash
   ln -s ~/projects/my-tools/usage-check ~/.claude/skills/usage-check
   ln -s ~/projects/my-tools/usage-check ~/.agents/skills/usage-check
   ```

2. If the skill should run at particular moments, say so in your personal
   rules. For example, in both `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`:

   ```markdown
   - Before substantial work, use the `usage-check` skill.
   ```

3. Start a new session and check the skill shows up: in Claude Code, `/skills`
   lists it; in Codex, ask what skills are available.

Editing the skill in its own folder updates it for both tools at once.

## When you uninstall

`./install --uninstall` removes only what the Workbench added: its skill
links, its import line and its Codex block. Your own lines, sections and
skills stay exactly where you put them.
