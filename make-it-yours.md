# Make it yours

Context Workbench gives everyone the same shared rules. You'll also have
habits of your own: how you want commits labelled, a skill you wrote, a tool
you always want an agent to check first. This guide shows where those go so
that they work alongside the Workbench, and so that `git pull` never
collides with them.

## Two layers

- **The shared layer** is the Workbench clone at
  `~/.agents/context-workbench/`. You never edit it. The
  [README](README.md#update) says how to update it.
- **Your personal layer** is everything else in your tool settings:
  - your own lines in `~/.claude/CLAUDE.md` (Claude Code reads this in every
    session; or `$CLAUDE_CONFIG_DIR/CLAUDE.md` if you set
    `CLAUDE_CONFIG_DIR`);
  - your own sections in `~/.codex/AGENTS.md` (Codex's equivalent; or
    `$CODEX_HOME/AGENTS.md` if you set `CODEX_HOME`), outside the
    Workbench's block;
  - your own skills. A skill is a folder with a `SKILL.md` file that tells
    an agent how to do one kind of task; the agent loads it when the task
    comes up. Yours go in `~/.claude/skills/` and `~/.agents/skills/`.

In `~/.codex/AGENTS.md`, the Workbench's block is everything from the line
starting `<!-- BEGIN context-workbench` to the line
`<!-- END context-workbench -->`. In `~/.claude/CLAUDE.md`, the Workbench
adds one line: `@~/.agents/context-workbench/rules.md`.

**The one rule: add, don't override.** A personal rule can add to the shared
rules or make them stricter for you. It never quietly switches one off. If a
shared rule gets in your way, say so ([open an issue](CONTRIBUTING.md))
rather than working around it: then everyone benefits from the fix.

## Where things go

| You want… | Put it in | Notes |
|---|---|---|
| A rule for every Claude Code session | `~/.claude/CLAUDE.md`, as its own line or section | Keep the Workbench's import line as it is. |
| The same rule for Codex | `~/.codex/AGENTS.md`, above or below the Workbench's block | Codex has no import, so you write the rule there too. Never edit inside the block: install overwrites it. Never create `~/.codex/AGENTS.override.md`: Codex then ignores `AGENTS.md`, block and all. |
| A rule for one project only | That project's `AGENTS.md` | Project rules belong to the project, not to you. In a shared repository everyone sees that file: keep private rules out of it. |
| Your own skill | A skill folder wherever you keep it, linked into each tool's skill folder | See the second example below. Don't give it the name of one of the Workbench's skills (`workbench-…`, `context-files`): install puts its links in that name's place. |

After any edit to these files, check that the Workbench's own pieces are
still intact:

```bash
~/.agents/context-workbench/install --check
```

It prints nothing when all is well. A rule you accidentally put inside the
block shows up as "the rules block is out of date".

## Worked example: labelling AI-assisted commits

Suppose you want every commit an agent makes for you to say that it was AI
generated, but you never want the agent listed as a contributor.

1. Open `~/.claude/CLAUDE.md` and add, below the Workbench's import line:

   ```markdown
   ## Commits

   - Commits you make for me carry `> 🤖 AI generated content` as the first
     line of the body, after the blank line that follows the title.
   - Never list yourself as a Git contributor: no `Co-authored-by` trailer,
     and the author and committer stay my own Git identity.
   ```

2. Add the same section to `~/.codex/AGENTS.md`, above or below the
   Workbench's block (not inside it).
3. Claude Code can also add a co-author line to commits by itself. Its
   `attribution` setting turns that off: add
   `"attribution": {"commit": "", "pr": ""}` inside the outer `{ }` of
   `~/.claude/settings.json` (or, if that file doesn't exist, create it
   holding `{"attribution": {"commit": "", "pr": ""}}`). See `attribution`
   in Claude Code's settings reference.
4. Check it: in a scratch repository, ask each tool to make a small commit,
   then run `git log -1 --format=%b`, which prints the commit's body. It
   should start with your label and have no co-author line.

This adds to the shared rules (they say nothing about commit messages), so
nothing is overridden.

## Worked example: wiring in a skill of your own

Suppose you keep a skill in one of your own projects, say
`~/projects/my-tools/usage-check/SKILL.md`, and you want both tools to find
it.

1. Link it into each tool's skill folder (install made these folders). For
   Claude Code:

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.claude/skills/usage-check
   ```

   For Codex:

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.agents/skills/usage-check
   ```

   Run the one for each tool you have. (If you set `CLAUDE_CONFIG_DIR`, use
   that folder's `skills/` instead of `~/.claude/skills/`.)

   If `ln` says "File exists", the link is already there. Check with
   `ls -l ~/.claude/skills ~/.agents/skills`: each should show
   `usage-check -> …/my-tools/usage-check`.

2. If the skill should run at particular moments, say so in your personal
   rules. For example, in both `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`:

   ```markdown
   - Before substantial work, use the `usage-check` skill.
   ```

3. Start a new session and type `/skills` (in either tool): `usage-check`
   should be in the list.

Editing the skill in its own folder updates it for both tools at once.

## When you uninstall

[Uninstalling](README.md#uninstall) removes only what the Workbench added:
its skill links, its import line and its Codex block. Your own lines,
sections and skills stay exactly where you put them.
