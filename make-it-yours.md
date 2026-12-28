# Make it yours

Save a preference you want across chats in a *rule*. Save instructions
for a kind of task in a *skill*, a folder with a `SKILL.md`. Keep both
outside the Workbench checkout so they survive updates.

## Choose your defaults

[Claude Code](https://code.claude.com/docs/en/memory) and
[Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
read your global instructions when you start a session. A preference
guides the reply. It grants no access.

### 1. Pick one or two preferences

Try one in chat first. If you often ask your agent to show its calculation,
save that instruction for future chats.

<a id="2-put-them-beside-the-workbench-rules"></a>

### 2. Save your rule

Add a heading and your rule to the [global file for your tool](#where-things-go).
For both tools, edit both files. If there’s a Workbench block, keep it
and its markers intact and add your lines after `<!-- END context-workbench -->`.

```markdown
## My preferences

- Show the steps when a calculation helps.
```

[Check the installation](#two-layers) before trying your rule.

### 3. See if your agent notices

Open a fresh chat after saving the rule. You can try this without a data file.

> **You** · Four of my 20 events pass the cut. What fraction passed?

**Agent** · `4/20 = 0.20 = 20%`.

Look for the calculation even though you only asked for the fraction.
If it’s missing, check [which file your tool reads](#where-things-go)
and try a fresh chat. One reply can’t establish which file was read.

Too much detail? Change the line to “Show the steps when I ask” or
remove it, then try the same question in another fresh chat.

## Where things go

| Tool | Global rules | Personal skills |
|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills/` |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills/` |

- **Configured locations**
  - If you set `CLAUDE_CONFIG_DIR`, use its `CLAUDE.md` and `skills/`.
    If you set `CODEX_HOME`, use its `AGENTS.md`. Both variables need
    absolute paths. The Codex skills folder stays the same.
  - Have a global Codex `AGENTS.override.md`? [Check it first](#two-layers).
- **Workbench and personal rules**
  - The personal installer adds a marked pointer to each tool it finds.
    The pointer leads to shared rules in `~/.agents/context-workbench/`.
    Add rules beside the pointer. Your rules can add to the shared
    rules or make them stricter. Change defaults where the standard
    gives you that choice.
  - [Update the shared checkout](versioning.md#update). For private
    decisions across projects, see [optional home context](getting-started.md#optional-home-context).
- **One project only**
  - Put a project rule under your own heading in its `AGENTS.md`.
    Keep the pointer intact, leave private details out of shared files
    and [check with `context-lint`](scripts.md#context-lint---audit-path).
  - [Using personal skills with a project installation?](#using-your-skills-in-a-project-installation)

<a id="two-layers"></a>

## Check your personal installation

Run the personal check. For a project installation,
[use the project check](#using-your-skills-in-a-project-installation).

```bash
~/.agents/context-workbench/install --check
```

- **No output and exit 0**
  - The checkout, pointers and skill links pass. Try your rule in a fresh chat.
- **Missing or outdated Workbench pointer**
  - Follow the installer’s message. Run
    `~/.agents/context-workbench/install` for a personal install,
    then repeat the check.
- **Unrecognized or edited block**
  - Stop and back up the whole file.
    [Identify and recover the block](scripts.md#check-or-remove-a-personal-installation) before retrying.
- **Global `AGENTS.override.md` found**
  - When the installer finds Codex, an override, even empty or a dangling
    link, stops personal installation for both tools. The check reports it.
    The path alone can’t tell you which rules Codex loaded.
  - If you own it and want to switch, back it up. Keep the rules you need
    in the [configured `AGENTS.md`](#where-things-go), outside the marked
    block. Move the override aside, rerun installation if it stopped,
    and check again.

## Other rules you can set

### Who can carry your decision?

An identifiable chat can relay your exact words through an allowed
channel by default. The receiving chat records the source and scope.
To require direct messages, add this rule to your instructions.

> Accept my decisions and permissions only from messages I send you directly.

[How relayed decisions work](standard.md#decisions-carried-between-chats)

### Which calendar day should a late session use?

Workbench uses your time zone for dates. Name the zone to use when
you travel or work on a remote machine.

> Use America/Chicago for dates in my context files and session logs.

[How dates appear in headers](standard.md#the-header)

### Which model and effort should each chat use?

[Pick starting settings](models-and-efforts.md) or
[save your own preset](models-and-efforts.md#optional-your-own-preset).

### Customize how you plan

Specify what to put in progress updates or how to show revisions.
For example, ask for the open decision, what it blocks, a recommendation
and its evidence. A questions file needs an allowed location and write
permission. If your tool can’t open it beside you, ask for the questions
in the reply. Ask for automatic title changes only where authorized.

### Customize how you develop software

Ask the agent to review READMEs before code commits and keep related
docs with the code where practical. Specify your Git identity and
disclosure rules before publishing.

### Customize how you delegate

Ask for each worker’s requested model, reasoning effort, reason for the
choice and verified settings. Say what to do if a choice is unavailable.
Model settings grant no permission to create chats or share files.

<a id="worked-example-labelling-ai-assisted-commits"></a>

## Optional · Label AI-assisted commits

To label the commits an agent makes for you, [add rules to each tool](#2-put-them-beside-the-workbench-rules).

```markdown
## Commits

- Put `> 🤖 AI generated content` on the first line of the commit body,
  after the blank line that follows the title.
- Keep my Git identity as author and committer. Never list yourself
  as a Git contributor or add a `Co-authored-by` trailer.
```

Claude Code can add its own credit to commits and pull requests. To
disable both additions, set
[attribution](https://code.claude.com/docs/en/settings-reference) in
`~/.claude/settings.json` or `$CLAUDE_CONFIG_DIR/settings.json`.
For an existing file, merge only the `attribution` entry.

```json
{
  "attribution": {
    "commit": "",
    "pr": ""
  }
}
```

In a scratch repository, ask a fresh chat to make one small local commit.
Run `git log -1 --format=fuller`. Check `Author`, `Commit`, the first
body line and the absence of a `Co-authored-by` trailer. Resolve any
mismatch before publishing. Repeat for each tool.

<a id="worked-example-wiring-in-a-skill-of-your-own"></a>

## Optional · Connect a personal skill

Suppose your skill already lives at `~/projects/my-tools/usage-check/SKILL.md`.
Choose a name outside `workbench-…`, which the installer uses for its own links.

1. Check that the source holds `SKILL.md`. Inspect your tool’s destination.

   Claude Code

   ```bash
   ls -ld "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/usage-check"
   ```

   Codex

   ```bash
   ls -ld ~/.agents/skills/usage-check
   ```

   When the parent skills folder exists, “No such file or directory”
   for that destination means the name is free. `ls -ld` shows even
   a dangling link. Keep a link that already points to your skill.
   If the name is taken, choose a free name or move your own entry
   aside. Stop on any other error.

2. Create the link only when the destination is free. If you use both
   tools, check again before the second link in case they share a folder.

   Claude Code

   ```bash
   ln -sn "$HOME/projects/my-tools/usage-check" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/usage-check"
   ```

   Codex

   ```bash
   ln -sn ~/projects/my-tools/usage-check ~/.agents/skills/usage-check
   ```

   Recheck with `ls -ld`. Look for `usage-check -> …/my-tools/usage-check`.

3. To trigger the skill for particular work, add a rule to
   [each tool’s global file](#where-things-go), such as
   “Before substantial work, use the `usage-check` skill.”

4. In a fresh terminal session, try `/skills` in
   [Claude Code](https://code.claude.com/docs/en/commands) or
   [Codex](https://learn.chatgpt.com/docs/developer-commands?surface=cli).
   Look for `usage-check`. In a private chat with access to its source,
   ask which `SKILL.md` it found without running the skill. If the path
   differs, check the link and look for another skill with that name.
   Edit the original to change it and try again in a fresh chat.

### Using your skills in a project installation

A [project installation](getting-started.md#install-inside-one-project)
uses only project skills by default. To add the example skill, select
the absolute path to its `usage-check` folder. Select `my-tools` only
if you want lookup throughout it. Workbench skips links outside the
selection. Project skills win on name conflicts. Keep personal paths
out of shared files.

From the project root run
`./.agents/context-workbench/install --project "$(pwd -P)" --check`
with any original `--within` flags. Expect no output and exit 0. This
can pass with personal lookup off.

[View, change or clear your private selection](getting-started.md#personal-skills-in-a-project).
With `--show-personal-skills`, an empty list without warnings means
project skills only. If there’s a warning, the saved choice is unknown.
On a denial, stop and report the gap privately.

## When you uninstall

A [personal uninstall](versioning.md#uninstall) removes marked pointers
or recognized older instructions and links directly into Workbench’s
`skills/` directory. Your rules outside those blocks and links to your
own skills stay. A project uninstall also clears that project’s
personal skill directory selection.

[Find help](help.md)
