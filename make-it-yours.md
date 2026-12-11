# Make it yours

Keep your own rules and skills outside the Workbench clone so you can update
it without running into your personal edits. Choose what you want to add.

- **A preference to follow**
  - Put a preference such as “show the calculation” in a *rule*.
    [Choose where to put your rule](#where-things-go).
- **Instructions for one kind of task**
  - Put them in a *skill*: a folder with a
    `SKILL.md` file. [Use the skill example](#worked-example-wiring-in-a-skill-of-your-own)
    if you already have one to add.

Both worked examples are optional. After adding a rule, try it in a fresh
chat to see whether the agent follows it.

## Where things go

For each tool it finds, install adds the Workbench rules: through an
*import line* in Claude Code, or a marked *block* in Codex. Put your own
rules beside the addition for your tool, never inside it.

| You want… | Put it in |
|---|---|
| A rule for every Claude Code session | `~/.claude/CLAUDE.md`, on its own line or in its own section beside the Workbench import |
| A rule for every Codex session | `~/.codex/AGENTS.md`, above or below the Workbench block |
| A rule for one project | The project's `AGENTS.md`. In a shared repository, everyone who can read the repository can see the rule. Keep private rules out of it. |
| A skill you wrote | Keep the skill folder with your own files. Link it into `~/.claude/skills/` for Claude Code and `~/.agents/skills/` for Codex. [Worked example](#worked-example-wiring-in-a-skill-of-your-own) |

If you set `CLAUDE_CONFIG_DIR`, use `$CLAUDE_CONFIG_DIR/CLAUDE.md` and
`$CLAUDE_CONFIG_DIR/skills/`. If you set `CODEX_HOME`, use
`$CODEX_HOME/AGENTS.md`.

## Two layers

This section describes a personal installation. With [project installation](getting-started.md#install-inside-one-project), use the checkout selected for that project and run `./install --project "$project" --check` from that checkout. Keep personal preferences and private paths out of tracked project files.

- **The shared layer**
  - This is the Workbench clone at
    `~/.agents/context-workbench/`. You never edit it. The
    [README](README.md#update) says how to update it.
- **Your personal layer**
  - This holds your own lines, sections and skills. A
    personal rule can add to the shared rules or make them stricter. You can
    also change a default where the standard gives you that choice.
    A skill tells an agent how to do one kind of task.

Keep Claude Code's Workbench import line,
`@~/.agents/context-workbench/rules.md`, in `CLAUDE.md`. For Codex,
`install` writes and replaces the block in `AGENTS.md` from
`<!-- BEGIN context-workbench` through `<!-- END context-workbench -->`.
Put your own rules above or below those markers.

After editing your global instructions, check the wiring.

```bash
~/.agents/context-workbench/install --check
```

- **“The rules block is out of date.”**
  - If you accidentally edited inside
    the block, save your rule outside it before rerunning `install`, which
    replaces the block. If an update already replaced your rule, look in your
    editor's history or a backup, then put it outside the block.
- **`AGENTS.override.md` warning**
  - The installer flags the global override
    path whenever it exists, including an empty file or a dangling link.
    Codex chooses the first nonempty instruction file, checking
    `AGENTS.override.md` before `AGENTS.md`. To use `AGENTS.md`, save any
    personal rules you still want from the override in `AGENTS.md`, move the
    override aside and rerun the check.
- **No output and exit 0**
  - The check passed. Open a fresh session after editing your instructions to try the rule.

## Choose your defaults

**What do you keep having to remind the agent to do?** Personal instructions
tell your local coding agent how you'd like it to work with you across
projects. If any of these sound familiar, pick one or two to copy or
adapt.

- Start with the smallest change that meets my goal. If it needs something
  more complicated, explain the cost and the simpler option.
- Evaluate my idea and your own suggestion. Tell me where you're uncertain
  and what evidence would change your answer.
- Use the names in my code and the notation in my notes. When code represents
  a physics quantity, give me both names. Show the steps when a calculation helps.
- Give me the answer first. When reporting work, tell me what you decided,
  what failed or was skipped, and what you need me to decide. Use these
  preferences for replies. Keep the format I requested for the deliverable.

For Claude Code, put your chosen line in `~/.claude/CLAUDE.md` beside the
Workbench import. For Codex, put it in `~/.codex/AGENTS.md` outside the
managed Workbench block. If you use both tools, add the line to both files.

**Try it in a fresh local chat.** If you added “Show the steps when a
calculation helps,” ask this question.

> Four of my 20 events pass the cut. What fraction passed?

Look for the calculation, such as `4/20 = 0.20 = 20%`, without repeating
your instruction in the question. This lets you see how the agent answers.
`~/.agents/context-workbench/install --check` checks the Workbench wiring.

**Who can carry your decision?** By default, one chat can pass your words
to another. It records who relayed them and checks anything unclear. If
you want each chat to hear directly from you, add this line:

> Accept my decisions and permissions only from messages I send you directly.

[How relayed decisions work](standard.md#decisions-carried-between-chats)

**Which calendar day should a late session use?** The Workbench uses your
time zone for dates. If you travel or work on a remote machine, name the
zone you want. For example:

> Use America/Chicago for dates in my context files and session logs.

Your agent uses that calendar day and labels the zone in new entries.
[How dates appear in headers](standard.md#the-header)

**Which model and effort should each chat use?** [Models and efforts](models-and-efforts.md)
suggests settings for your plan. If you keep changing the same ones, write
[your own preset](models-and-efforts.md#optional-your-own-preset) as a
personal rule.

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

Use a name of your own. `install` needs the names of the Workbench's skills
(`workbench-…`) for its own links.

1. Check that the source folder holds your `SKILL.md`. Then inspect the
   exact destination for each tool you use.

   ```bash
   ls -ld ~/.claude/skills/usage-check  # Claude Code
   ls -ld ~/.agents/skills/usage-check  # Codex
   ```

   - Use the `skills/` folder under `CLAUDE_CONFIG_DIR` for Claude Code
     if you set it.
   - The installer creates the parent `skills/` folder for each tool it
     finds. If that parent exists, `No such file or directory` for the
     exact destination means the name is free.
   - `ls -ld` shows a link itself, even if its target is missing. Keep a
     link that already points to your skill.
   - If you find a different link (including a dangling link), a file or
     a directory, move it aside or choose another name before making a
     link.

2. Once the destination is free, link the skill into that tool's skill
   folder. For Claude Code, substitute your configured folder if needed.

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.claude/skills/usage-check
   ```

   For Codex:

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.agents/skills/usage-check
   ```

   Recheck the destination with `ls -ld`. The entry should show
   `usage-check -> …/my-tools/usage-check`.

3. If the skill should run at particular moments, say so in your personal
   rules. For example, in both `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`:

   ```markdown
   - Before substantial work, use the `usage-check` skill.
   ```

4. Start a new session and type `/skills` in either tool. `usage-check`
   should be in the list.

Editing the skill in its own folder updates it for both tools at once.

### Using your skills in a project installation

A [project installation](getting-started.md#install-inside-one-project) uses
only the project's skills by default, so the links above are not used by
Workbench procedures there. To let it use a skills directory of yours, save
its absolute path from your terminal. See
[Personal skills in a project](getting-started.md#personal-skills-in-a-project)
for the commands to view, change or clear the list. Save personal paths only
through those commands, never in a shared project file.

## When you uninstall

[Uninstalling](README.md#uninstall) removes only what the Workbench added:
its skill links, its import line and its Codex block. Your own lines,
sections and skills stay exactly where you put them.
