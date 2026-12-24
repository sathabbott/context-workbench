# Make it yours

What do you keep having to remind your agent to do? Save that instruction
once, outside your Workbench checkout, so it survives an update.

- **A preference to follow**
  - Put “show the calculation” in a *rule*. [Try one now](#choose-your-defaults).
- **Instructions for one kind of task**
  - Put them in a *skill*, a folder containing a `SKILL.md` file.
    [Connect one you already have](#worked-example-wiring-in-a-skill-of-your-own).
- **A rule for just one project**
  - Put it in the project’s `AGENTS.md` under your own heading. Keep the
    Workbench pointer intact. If the file is shared, leave out private
    details. Have your agent [check the change](scripts.md) with `context-lint`.

## Where things go

A personal installation adds a *pointer* to each tool it finds. This
marked block tells your agent where to read the Workbench instructions.
Keep your rules outside it so the installer can update it.

- **The shared layer**
  - The Workbench clone at `~/.agents/context-workbench/` holds the shared
    instructions. Use the [update instructions](README.md#update) to
    change versions.
- **Your personal layer**
  - Your rules and skills live in the locations below. A personal rule
    can add to the shared rules or make them stricter. You can change a
    default where the standard gives you that choice.

- **Claude Code**
  - Put personal rules in `~/.claude/CLAUDE.md` and skills in `~/.claude/skills/`.
  - If you set `CLAUDE_CONFIG_DIR`, use `$CLAUDE_CONFIG_DIR/CLAUDE.md`
    and `$CLAUDE_CONFIG_DIR/skills/`.
- **Codex**
  - Put personal rules in `~/.codex/AGENTS.md` or, if you set `CODEX_HOME`,
    in `$CODEX_HOME/AGENTS.md`.
  - Personal skills go in `~/.agents/skills/` either way.
  - Have a global `AGENTS.override.md`? [Check it first](#two-layers).

If you use `CLAUDE_CONFIG_DIR` or `CODEX_HOME`, give it an absolute path.

Want a private place for decisions that span projects? See
[Optional home context](getting-started.md#optional-home-context).

Using a [project installation](getting-started.md#install-inside-one-project)?
Start with [how personal skills work there](#using-your-skills-in-a-project-installation).
Keep personal paths out of tracked files.

## Choose your defaults

Want to see the steps in one calculation? Ask in the chat. Want to
see them across projects? Put that preference in your tool’s *global
instructions*. [Claude Code](https://code.claude.com/docs/en/memory)
and [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
read those instructions when you start a session. A preference guides
the reply. It doesn’t give the agent permission to do more.

### 1. Pick one or two preferences

Try one in a chat first. Here are a few you can copy or change.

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

Open the [global file for your tool](#where-things-go). Want the same
preference in both tools? Edit both files. Add a heading and your rule
on new lines. If you have a Workbench block, leave both markers and
everything between them intact. Put your lines after
`<!-- END context-workbench -->`.

```markdown
## My preferences

- Show the steps when a calculation helps.
```

[Check the installation](#two-layers) before trying the rule.

### 3. See if your agent notices

Start a new session. If you added “Show the steps when a calculation
helps,” try this question in a fresh chat.

> Four of my 20 events pass the cut. What fraction passed?

Look for `4/20 = 0.20 = 20%` or an equivalent calculation. You didn’t
ask the chat to show its work this time. That’s what makes this a useful
test. No calculation? Check that you edited the
[file your tool uses](#where-things-go) and try a fresh chat. One answer
alone can’t tell you which instructions the tool read.

Too much detail? Change just that line to “Show the steps when I ask”
or remove it. Start another session and try the same question.

### Who can carry your decision?

By default, an identifiable chat can relay your exact words through a
channel you’ve allowed. The receiving chat records the source and scope
and checks anything unclear. If you’d like each chat to hear directly
from you, add this line.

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

<a id="two-layers"></a>

## Check your personal installation

This section is for personal installations. For project setup,
[check the installation in your project](#using-your-skills-in-a-project-installation).

This checks the Workbench checkout, its skill links and its pointers.
If it passes, [try your rule in a fresh chat](#3-see-if-your-agent-notices).

```bash
~/.agents/context-workbench/install --check
```

- **`missing or outdated Workbench pointer`**
  - Follow the installer’s message. For a personal install,
    run `~/.agents/context-workbench/install` and repeat the check.
- **`unrecognized or edited block`**
  - Stop and back up the whole file.
    [Identify the block and recover it](scripts.md#check-or-remove-a-personal-installation)
    before retrying.
- **Global `AGENTS.override.md` found**
  - When the installer finds Codex, even an empty file or a dangling
    link at this path stops personal installation for both tools. A check
    also reports it. The path alone can’t tell you which rules Codex loaded.
  - If you own the override and want to switch, back it up. Keep the
    rules you need in the [configured `AGENTS.md`](#where-things-go),
    outside the Workbench block. Move the override aside. If installation
    stopped, rerun `~/.agents/context-workbench/install`. Then repeat the check.
- **No output and exit 0**
  - The check passed. Open a fresh session after editing your instructions to try the rule.

## Worked example: labelling AI-assisted commits

Suppose you want every commit an agent makes for you to say that it was
AI generated and you want to keep your own Git identity.

1. Add this section to the
   [global instruction file for each tool you use](#2-put-them-beside-the-workbench-rules).

   ```markdown
   ## Commits

   - Commits you make for me carry `> 🤖 AI generated content` as the first
     line of the body, after the blank line that follows the title.
   - Keep my Git identity as author and committer. Never list yourself
     as a Git contributor or add a `Co-authored-by` trailer.
   ```

2. **Using Claude Code?** It can add its own credit to commits and pull
   requests. To turn both additions off, use the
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

3. In a scratch repository, start a fresh chat in one tool and ask it
   to make one small local commit. Run `git log -1 --format=fuller` in that
   repository. Check `Author` and `Commit` against your own Git identity.
   Check that the first line after the title and blank line is
   `> 🤖 AI generated content` and that there’s no `Co-authored-by` trailer.
   Resolve any mismatch before publishing. Repeat for each tool.

## Worked example: wiring in a skill of your own

Suppose you keep a skill in one of your own projects, say
`~/projects/my-tools/usage-check/SKILL.md`, and you want both tools to find
it.

Use a name of your own. `install` needs the names of the Workbench's skills
(`workbench-…`) for its own links.

1. Check that the source folder holds your `SKILL.md`. Then inspect the
   exact destination for each tool you use.

   For Claude Code, run

   ```bash
   ls -ld "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/usage-check"
   ```

   For Codex, run

   ```bash
   ls -ld ~/.agents/skills/usage-check
   ```

   - The installer creates the parent `skills/` folder for each tool it
     finds. If that parent exists, `No such file or directory` for the
     exact destination means the name is free.
   - `ls -ld` shows a link itself, even if its target is missing. Keep a
     link that already points to your skill.
   - If the name is taken by anything else, choose another free name
     or move your own entry aside first. Stop on any other error.

2. Once the destination is free, link the skill into that tool’s skill
   folder. Check again before the second link. The tools may share a
   skills folder.

   For Claude Code, run

   ```bash
   ln -sn "$HOME/projects/my-tools/usage-check" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/usage-check"
   ```

   For Codex, run

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.agents/skills/usage-check
   ```

   Recheck the destination with `ls -ld`. The entry should show
   `usage-check -> …/my-tools/usage-check`.

3. If you want the agent to use your skill at particular times, add
   a rule to [each tool’s global file](#2-put-them-beside-the-workbench-rules).

   ```markdown
   - Before substantial work, use the `usage-check` skill.
   ```

4. Start a fresh terminal session and type `/skills` in
   [Claude Code](https://code.claude.com/docs/en/commands) or
   [Codex](https://learn.chatgpt.com/docs/developer-commands?surface=cli).
   Look for `usage-check` in the list.

   In a private chat with access to the source, ask which `SKILL.md` it
   found, without running the skill. Check that the path leads to your
   original file. If it doesn’t, check the link and look for another
   skill with the same name. Edit the original and start a fresh chat
   to try a change.

### Using your skills in a project installation

A [project installation](getting-started.md#install-inside-one-project) uses
only the project’s skills by default. For the example above, select the
absolute path to the folder that actually contains `usage-check`. Use
`my-tools` only if you want to allow lookup throughout that folder.
Workbench skips links that lead outside your selection. A project skill
of the same name wins.
[View, change or clear your private selection](getting-started.md#personal-skills-in-a-project).
Keep personal paths out of shared files.

From that project’s root, check the installation with
`./.agents/context-workbench/install --project "$(pwd -P)" --check`.
Repeat any original `--within` flags. Look for exit 0 with no output.
This check can pass even when personal lookup is off.

To confirm your selection, use `--show-personal-skills` as linked above.
An empty list means project skills only for now. If it comes with a
warning, the saved choice is still unknown. Stop on a denial and report
the gap privately.

## When you uninstall

A [personal uninstall](README.md#uninstall) removes the marked pointers
or recognized older instructions and skill links that point directly
into the Workbench checkout’s `skills/` directory. Your own rules outside
those blocks and the example links to `my-tools` stay in place. A project
uninstall also clears your selection of personal skill directories for
that project.
