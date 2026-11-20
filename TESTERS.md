# Testing Context Workbench

Context Workbench helps a fresh Claude Code or Codex chat pick up your work
from files saved in your project. Thanks for trying it before anyone else
does! You're testing the Workbench; it isn't testing you. If something
confuses you, that is exactly what we want to hear about.

Try the Workbench and tell us where it helped and where you got stuck.

1. **Run the tutorial.** Set aside an afternoon. That's our guess for this
   early version; we haven't timed it with a student yet.
2. **If you continue,** use the Workbench in your usual analysis work for
   about a week.

You can stop at any point, and feedback from the tutorial alone is welcome.
You can also [uninstall the Workbench](README.md#uninstall) and keep your
project files.

## Before you start: what comes back to us

- **Only use the Workbench where your collaboration already allows Claude
  Code or Codex.** Nothing here changes those rules.
- **Nothing is sent automatically.** At the end, one command makes a zip.
  You open it and decide whether to send it.
- **From the tutorial folder,** the report includes your saved chats and
  the tutorial's files. Use only toy material there, including in anything
  you ask the agent to read or print.
- **From your own project,** the report holds numbers and a list of file
  names, sizes and dates. Chat text, file contents and commands stay out.
  You can hide most of the names too.
- **Your feedback notes** go in word for word, so keep private details out
  of them as well.

[What the report holds](#what-the-report-holds) has the full list.

## 1. Install the testers' copy

Open the [Workbench README](README.md) in a second tab and read from the
top through "What you need". At Install step 1, come back here and use this
command in place of the README's clone command. It gives you the copy we're
testing.

```bash
git clone -b testers https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
```

Finish [Install steps 2 to 4](README.md#install), then come back here.
Before you start the tutorial, create your feedback notes:

```bash
~/.agents/context-workbench/bin/context-feedback start
```

The first time, it creates `~/workbench-feedback/notes.md` and saves
today's date beside it. Running it again keeps your notes and that date.

## 2. Jot things down as you go

Whenever something helps, confuses or annoys you, add a line. It takes five
seconds, and it's the most useful thing you can give us. Replace the words
inside the quotes with what happened to you.

```bash
~/.agents/context-workbench/bin/context-feedback note "the fresh chat found my open question"
```

- **Stuck?** Write the note first, then try to get unstuck from the page.
  If that fails, ask whoever invited you. "I had to ask" is a finding, not
  a failure.
- **Not sure it's worth a note?** It is.

## 3. Part one: the tutorial

Use your usual tool, Claude Code or Codex; one tool is enough. Run
[tutorial Sessions 0 to 5](tutorial/README.md#session-0-make-the-folder)
yourself; reading along doesn't count for this test. The sessions are steps
you can do in one sitting, opening a fresh chat when the page says so. You
can skip the optional pause in Session 3 and the extra exercises after
Session 5.

As you work, note any of these that happen:

- Where you first needed help.
- Whether a fresh chat found the decision you left open in Session 2.
- Whether your agent ever started work before you asked it to.

After Session 5, [make your tutorial report](#5-send-your-feedback-report),
or keep the practice folder until you make it later. If you're continuing,
go on to part two and come back to section 5 at the end of the week.

## 4. Part two: a project you really use

Set the Workbench up in a workspace where you already use your agent, then
work as you normally would for about a week.

1. Follow [Set up a project](getting-started.md#set-up-a-project), or
   [Migrate an existing project](getting-started.md#migrate-an-existing-project)
   if it already has notes or agent instructions.
2. Work as usual. Start fresh chats when you would anyway.
3. Add a note when a fresh chat does or doesn't find its place, when the
   agent does something you didn't ask for, and when you switch something
   off.

When you finish the week, or decide to stop sooner,
[make and review your feedback report](#5-send-your-feedback-report).

## 5. Send your feedback report

1. Open `~/workbench-feedback/notes.md` and answer the seven short questions
   under "At the end".
2. Make the tutorial report. If you chose a different folder name, replace
   `workbench-tutorial` in the command with yours, and keep the quotes. If
   you stopped before the tutorial made its spectrum, skip this step; your
   notes still go in the next report.

   ```bash
   ~/.agents/context-workbench/bin/context-feedback report --tutorial "$HOME/workbench-tutorial"
   ```

   Use `--tutorial` only with your practice folder, because it copies chats
   and files. It checks that the folder's `data/spectrum.csv` is the file
   the tutorial generates, and refuses a folder where it isn't.
3. Make a report for your own project if you did part two. Replace
   `$HOME/my-analysis` with your project's path, and keep the quotes.
   **No `--tutorial` here.** If you only want to send your notes and your
   setup, leave the path off.

   ```bash
   ~/.agents/context-workbench/bin/context-feedback report "$HOME/my-analysis"
   ```

4. Each command prints where its zip is and lists its files. **Nothing is
   sent.** Open the folder beside each zip and look through it:
   `report.md` is the summary, `report.json` has the file list and the
   numbers, and for the tutorial the copied files and chats are under
   `tutorial/`. Send only the zips you're comfortable sharing, to whoever
   invited you.

You can make a report as often as you like; each run is a new zip.

Please send the zips directly, and don't push them or your notes to the
repository. It will be public one day, and your file names shouldn't be.

## What the report holds

**Every report**

- **Your setup:** operating system and shell, the versions of Python, Git,
  Claude Code and Codex, which Workbench copy you run, and the result of
  `install --check` as counts.
- **Your tool settings, as facts only:** whether each tool's settings
  folder exists, the *size* of your personal instruction file, whether the
  Workbench lines are in it, and how many entries your skills folder has.
  Never their contents or names.
- **Your notes file,** as you wrote it.

**The tutorial report** (`--tutorial`)

- **Files:** copies of the folder's `AGENTS.md`, `CLAUDE.md` and the text
  files under `context/` and `logs/` (up to 1 MB each), plus a list of the
  other files with sizes and dates. The list skips `.git/` and `.venv/`.
- **Chats:** the saved chats for that folder since the day you first ran
  `start` (30 days back if you never did): your messages, the agent's
  replies, commands, their output and local paths. Text that looks like an
  e-mail address is masked.
- **Checks:** the Workbench's file check for the folder, with its messages.
- **Numbers:** the same counts as for your own project, below.

**The report for your own project**

- **Files:** a list of the Markdown files under `context/` and `logs/`:
  path, size, date, and the status and date from each file's header. Also
  whether the project is a workspace or a repository, and the size of its
  `AGENTS.md`. No contents.
- **Chats, as numbers:** for each chat started in the project since the day
  you first ran `start` (and any whose start date can't be read): which
  tool and version, when it started and ended, how many turns, which model,
  how many *tokens* (the units your tool measures text in), and how often
  each Workbench skill and script ran. Daily totals show which days you
  used the tool.
- **Three habits we measure,** from the actions the script recognises: how
  often the agent read saved context, or used a Workbench skill or script,
  before other work; ran the file check later in the chat after editing a
  context file; and reread context within 15 tool calls after a long chat
  was summarised.
- **Checks:** how many problems the file check found of each kind. No
  messages.
- **Never:** chat text, file contents, commands or tool output.

**File names feel private too?** Add `--hide-names` to the command for your
own project. Names in the file list become short codes. The folder
structure, the file extensions and a few standard names (`context`, `logs`,
`AGENTS.md`, `CLAUDE.md`, `README.md`, `state.md`) stay readable.

## If something breaks

- Check the install: `~/.agents/context-workbench/install --check`. No
  output means it's fine.
- Look in [When something goes wrong](getting-started.md#6-when-something-goes-wrong).
- Still stuck? Add a note, then ask whoever invited you.
