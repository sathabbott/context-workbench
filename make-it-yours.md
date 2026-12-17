# Make it yours

Global instructions stay in the configured client files. An optional
[home workspace context root](getting-started.md#optional-home-context)
keeps cross-project decisions and lessons private.

What do you keep having to remind your agent to do? Save that instruction
once, outside your Workbench checkout, so it survives an update.

- **A preference to follow**
  - Put “show the calculation” in a *rule*. [Try one now](#choose-your-defaults).
- **Instructions for one kind of task**
  - Put them in a *skill*, a folder containing a `SKILL.md` file.
    [Connect one you already have](#worked-example-wiring-in-a-skill-of-your-own).
- **A rule for just one project**
  - Put it in that project’s `AGENTS.md`. In a repository context root,
    everyone with access can read it. Keep private rules out of it.

## Where things go

A personal installation puts a pointer to the Workbench instructions
in each client’s global file. Keep your rules **outside**
those additions. The installer replaces the block on updates.

- **Claude Code**
  - Put personal rules in `~/.claude/CLAUDE.md` and skills in `~/.claude/skills/`.
  - If you set `CLAUDE_CONFIG_DIR`, use `$CLAUDE_CONFIG_DIR/CLAUDE.md`
    and `$CLAUDE_CONFIG_DIR/skills/`.
- **Codex**
  - Put personal rules in `~/.codex/AGENTS.md` or, if you set `CODEX_HOME`,
    in `$CODEX_HOME/AGENTS.md`.
  - Personal skills go in `~/.agents/skills/` either way.

Using a [project installation](getting-started.md#install-inside-one-project)?
Start with [how personal skills work there](#using-your-skills-in-a-project-installation).
Keep personal paths out of tracked files.

## Choose your defaults

### 1. Pick one or two preferences

- Start with the smallest change that meets my goal. If it needs something
  more complicated, explain the cost and the simpler option.
- Evaluate my idea and your own suggestion. Tell me where you're uncertain
  and what evidence would change your answer.
- Use the names in my code and the notation in my notes. When code represents
  a physics quantity, give me both names. Show the steps when a calculation helps.
- Give me the answer first. When reporting work, tell me what you decided,
  what failed or was skipped, and what you need me to decide. Use these
  preferences for replies. Keep the format I requested for the deliverable.

### 2. Put them beside the Workbench rules

Keep your own rules outside the managed Workbench block in
`~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`. If you use both tools,
add your rule to both files. Each block points to
`~/.agents/context-workbench/templates/WORKBENCH.md`. Leave the block
and its markers intact. Use your own heading for any text below it.

### 3. See if your agent notices

If you added “Show the steps when a calculation helps,” ask this in
a fresh chat.

> Four of my 20 events pass the cut. What fraction passed?

Look for `4/20 = 0.20 = 20%` or an equivalent calculation. You didn’t
ask the chat to show its work this time. That’s what makes this a useful
test. [Check the installation separately](#two-layers).

### Who can carry your decision?

By default, one chat can pass your words to another. It records who
relayed them and checks anything unclear. If you’d like each chat to
hear directly from you, add this line.

> Accept my decisions and permissions only from messages I send you directly.

[How relayed decisions work](standard.md#decisions-carried-between-chats)

### Which calendar day should a late session use?

The Workbench uses your time zone for dates. If you travel or work on
a remote machine, name the zone you want.

> Use America/Chicago for dates in my context files and session logs.

Your agent uses that calendar day and labels the zone in new entries.
[How dates appear in headers](standard.md#the-header)

### Which model and effort should each chat use?

[Models and efforts](models-and-efforts.md) suggests settings for your
plan. If you keep changing the same ones, write [your own preset](models-and-efforts.md#optional-your-own-preset)
as a personal rule.

### Customize how you plan

Pick the lines you want from these examples. Edit them to fit your
projects and [put them beside the Workbench rules](#2-put-them-beside-the-workbench-rules).
You don’t need another file or skill. These examples are optional.

```md
## My planning preferences

- Apply authorized chat title changes automatically.
- Keep unresolved decisions visible in every relevant update, including what is blocked, your recommendation and supporting evidence.
- In busy coordination chats, maintain one questions file and open it beside the conversation.
- When revising previously approved work, focus my review on what changed, why and its impact.
```

The title preference applies only where renaming is authorized. A
questions file needs a safe location and permission to write. Opening
it beside your chat depends on your tool. If you can’t use a panel,
keep the questions in the reply.

### Customize how you develop software

```md
## My software development preferences

- Review relevant READMEs before every code commit.
- Keep documentation changes alongside the implementation when practical.
- Check commit attribution and Git identity before publishing.
- Follow my preferred AI disclosure format.
```

If you include the last line, say what that format is.
[Try an example in a scratch repository](#worked-example-labelling-ai-assisted-commits).

### Customize how you delegate

```md
## My delegation preferences

- Explicitly select the model and reasoning effort for each worker.
- Explain the choice briefly.
- Tell me when a requested setting is unavailable.
- Report which settings were actually verified.
```

Use these alongside [your own role preset](models-and-efforts.md#optional-your-own-preset)
if you have one. Choosing a setting gives no permission to create a
chat or share files.

## Two layers

This section is for personal installations. For project setup,
[check the installation in your project](#using-your-skills-in-a-project-installation).

- **The shared layer**
  - This is the Workbench clone at
    `~/.agents/context-workbench/`. You never edit it. The
    [README](README.md#update) says how to update it.
- **Your personal layer**
  - This holds your own lines, sections and skills. A
    personal rule can add to the shared rules or make them stricter. You can
    also change a default where the standard gives you that choice.
    A skill tells an agent how to do one kind of task.

After editing global instructions, check the personal installation.
This checks the links and instructions installed by the Workbench.
[Try the rule in a chat](#3-see-if-your-agent-notices) to check its effect.

```bash
~/.agents/context-workbench/install --check
```

- **“The rules block is out of date.”**
  - For a missing or outdated pointer, follow the installer's message.
    If you edited the block or the installer cannot recognize it, stop.
    Save your text outside the block and follow the matching installer's
    [removal instructions](scripts.md#check-or-remove-a-personal-installation) before migrating.
- **`AGENTS.override.md` warning**
  - The installer flags the global override
    path whenever it exists, including an empty file or a dangling link.
    Codex chooses the first nonempty instruction file, checking
    `AGENTS.override.md` before `AGENTS.md`. To use `AGENTS.md`, save any
    personal rules you still want from the override in `AGENTS.md`, move the
    override aside and rerun the check.
- **No output and exit 0**
  - The check passed. Open a fresh session after editing your instructions to try the rule.

## Worked example: labelling AI-assisted commits

Suppose you want every commit an agent makes for you to say that it was
AI generated and you want to keep your own Git identity.

1. In `~/.claude/CLAUDE.md`, add this below the Workbench import.

   ```markdown
   ## Commits

   - Commits you make for me carry `> 🤖 AI generated content` as the first
     line of the body, after the blank line that follows the title.
   - Keep my Git identity as author and committer. Never list yourself
     as a Git contributor or add a `Co-authored-by` trailer.
   ```

2. Put the same section in `~/.codex/AGENTS.md`, above or below the
   Workbench block. Use the file for each tool you work with.
3. Claude Code can add its own credit to commits and pull requests.
   To turn both additions off, use the
   [attribution settings](https://code.claude.com/docs/en/settings-reference)
   in `~/.claude/settings.json`, or `$CLAUDE_CONFIG_DIR/settings.json`
   if you chose another folder.
   - **Existing file**
     - Merge just the `attribution` entry. Keep your other settings.
   - **New file**
     - Use this complete example.

   ```json
   {
     "attribution": {
       "commit": "",
       "pr": ""
     }
   }
   ```

4. In a scratch repository, ask each tool to make a small commit.
   Run `git log -1 --format=%b` to print the commit body. Look for
   your label on the first line and no co-author line.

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

   For Codex, run

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.agents/skills/usage-check
   ```

   Recheck the destination with `ls -ld`. The entry should show
   `usage-check -> …/my-tools/usage-check`.

3. If the skill should run at particular moments, say so in your personal
   rules. For example, add this to `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`.

   ```markdown
   - Before substantial work, use the `usage-check` skill.
   ```

4. Start a fresh terminal session and type `/skills` in
   [Claude Code](https://code.claude.com/docs/en/commands) or
   [Codex](https://learn.chatgpt.com/docs/developer-commands?surface=cli).
   Look for `usage-check` in the list.

Editing the skill in its own folder updates it for both tools at once.

### Using your skills in a project installation

A [project installation](getting-started.md#install-inside-one-project) uses
only the project's skills by default, so the links above are not used by
Workbench procedures there. To let it use a skills directory of yours, save
its absolute path from your terminal. See
[Personal skills in a project](getting-started.md#personal-skills-in-a-project)
for the commands to view, change or clear the list. Save personal paths only
through those commands, never in a shared project file.

From that project’s root, check the installation with
`./.agents/context-workbench/install --project "$(pwd -P)" --check`.
Repeat any original `--within` flags. This check can pass even when
personal lookup is off.

## When you uninstall

[Uninstalling](README.md#uninstall) a personal installation removes the
skill links, import line and Codex block the Workbench added. Your own
lines, sections and skills stay where you put them. A project uninstall
also clears your selection of personal skill directories for that project.
