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
  Code or Codex**
  - Nothing here changes those rules.
- **Nothing is sent automatically**
  - At the end, one command makes a zip. You open it and decide whether to send it.
- **From the tutorial folder**
  - The report includes your saved chats and
    the tutorial's files. Use only toy material there, including in anything
    you ask the agent to read or print.
- **Private rules above the practice folder?**
  - If you set it up with
    `--parent-rules`, the agent reads those rules, and their words can land
    in the saved chats. Send your notes on their own, without the tutorial
    report.
- **From your own project**
  - The report holds numbers and a list of file
    names, sizes and dates. Chat text, file contents and commands stay out.
    You can hide most of the names too.
- **Your feedback notes**
  - These go in word for word, so keep private details out of them as well.

[What the report holds](#what-the-report-holds) has the full list.

## 1. Install the testers' copy

Read [What you need](README.md#what-you-need), then choose where your agent may work.

- **Project folder only**
  - Create the tutorial's practice folder in [Session 0](tutorial/README.md#session-0-make-the-folder). Follow [Install inside one project](getting-started.md#install-inside-one-project) in that folder. Use `git clone -b testers` in place of `git clone` so you get the testers' version. Keep the default project skills for the tutorial. After the wiring check, continue with Session 1 in the same folder.
- **Personal installation across projects**
  - Follow the [personal install steps](README.md#install). Use `git clone -b testers` in the clone command and finish the wiring check.
- **Custom location or setup from a terminal**
  - Clone the `testers` branch at your chosen location and follow [Custom setup from your terminal](getting-started.md#custom-setup-from-your-terminal).

**Optional feedback.** You can finish the tutorial and send a short note about where you got stuck. To use the feedback tool instead, run it yourself in a terminal allowed to read its inputs. It reads personal client settings and chat history, writes a report outside the tutorial by default, and its install summary checks personal wiring: run from a project's own checkout, it says that checkout isn't the personal installation and stops there. Use your project's own wiring check for a project installation. [What the report holds](#what-the-report-holds)

In that terminal, set `feedback` to the absolute path of `bin/context-feedback` in your testers' checkout. For a project installation, from the practice folder run:

```bash
feedback="$(pwd -P)/.agents/context-workbench/bin/context-feedback"
"$feedback" start
```

For personal wiring use `feedback="$HOME/.agents/context-workbench/bin/context-feedback"` and then `"$feedback" start`. Set the same variable again if you open another terminal.

The first time, it creates `~/workbench-feedback/notes.md` and saves
today's date beside it. Running it again keeps your notes and that date.

## 2. Jot things down as you go

Whenever something helps, confuses or annoys you, add a line. It takes five
seconds, and it's the most useful thing you can give us. Replace the words
inside the quotes with what happened to you.

```bash
"$feedback" note "the fresh chat found my open question"
```

- **Stuck?**
  - Write the note first, then try to get unstuck from the page.
    If that fails, ask whoever invited you. "I had to ask" is a finding, not
    a failure.
- **Not sure it's worth a note?**
  - It is.

## 3. Part one: the tutorial

Use your usual tool, Claude Code or Codex; one tool is enough. Run
[tutorial Sessions 0 to 5](tutorial/README.md#session-0-make-the-folder)
yourself. If you created the practice folder and wired it in step 1, start at Session 1 in that same folder. The sessions are steps
you can do in one sitting, opening a fresh chat when the page says so. You
can skip the optional pause in Session 3 and the extra exercises after
Session 5.

As you work, note any of these that happen:

- Where you first needed help.
- Whether a fresh chat found the decision you left open in Session 2.
- Whether your agent ever started work before you asked it to.

After Session 5, you can [make your tutorial report](#5-send-your-feedback-report),
or keep the practice folder until you make it later. If you're continuing,
go on to part two and come back to section 5 at the end of the week.

## 4. Part two: a project you really use

Set the Workbench up in a workspace where you already use your agent, then
work as you normally would for about a week.

1. For project-only access, first repeat [Install inside one project](getting-started.md#install-inside-one-project) in the actual project, using the testers' branch. Then follow [Set up a project](getting-started.md#set-up-a-project), or
   [Migrate an existing project](getting-started.md#migrate-an-existing-project)
   if it already has notes or agent instructions.
2. Work as usual. Start fresh chats when you would anyway.
3. Add a note when a fresh chat does or doesn't find its place, when the
   agent does something you didn't ask for, and when you switch something
   off.

When you finish the week or decide to stop sooner, you can
[make and review your feedback report](#5-send-your-feedback-report).

## 5. Send your feedback report

1. Open `~/workbench-feedback/notes.md` and answer the seven short questions
   under "At the end".
2. Make the tutorial report. If you chose a different folder name, replace
   `workbench-tutorial` in the command with yours, and keep the quotes. If
   you stopped before the tutorial made its spectrum, skip this step; your
   notes still go in the next report.

   ```bash
   "$feedback" report --tutorial "$HOME/workbench-tutorial"
   ```

   Use `--tutorial` only with your practice folder, because it copies chats
   and files. It checks that the folder's `data/spectrum.csv` is the file
   the tutorial generates, and refuses a folder where it isn't.
3. Make a report for your own project if you did part two. Replace
   `$HOME/my-analysis` with your project's path, and keep the quotes.
   **No `--tutorial` here.** If you only want to send your notes and your
   setup, leave the path off.

   ```bash
   "$feedback" report "$HOME/my-analysis"
   ```

   **Project installation?** Each project's checkout can only look inside
   its own project, so the tutorial's copy can't report on this one. Go
   to your project's top folder and point `feedback` at its checkout
   first:

   ```bash
   feedback="$(pwd -P)/.agents/context-workbench/bin/context-feedback"
   ```

   If the report's summary shows no sessions for your project, this is
   the first thing to check.

4. Each command prints where its zip is and lists its files. **Nothing is
   sent.** Open the folder beside each zip and look through it:
   `report.md` is the summary, `report.json` has the file list and the
   numbers, and for the tutorial the copied files and chats are under
   `tutorial/`. Send only the zips you're comfortable sharing, to whoever
   invited you.

You can make a report as often as you like; each run is a new zip.

Please send the zips directly, and don't push them or your notes to the
repository. It will be public one day, and your file names shouldn't be.

## Get an update

We fix things while you test, so the testers' copy changes now and then.
Updating keeps your notes, your projects and your feedback so far. Run it
as often as you like.

1. **Update your copy.** Use the line for your installation.

   For a personal installation:

   ```bash
   git -C ~/.agents/context-workbench pull --ff-only && ~/.agents/context-workbench/install && ~/.agents/context-workbench/install --check
   ```

   For a project installation, from the project's top folder:

   ```bash
   git -C .agents/context-workbench pull --ff-only && ./.agents/context-workbench/install --project "$(pwd -P)" && ./.agents/context-workbench/install --project "$(pwd -P)" --check
   ```

   Install prints what it changed, or that there was nothing to do. The
   check at the end prints nothing when all is well.

   - **Checkout somewhere else?**
     - Replace its path each time it appears in the line.
   - **Several projects sharing one checkout?**
     - Pull once, then run the install and check commands in each project.
   - **A checkout in each project?**
     - Update each one (the practice folder and your own project, for example).
   - **Installed with `--within DIR`?**
     - Add the same `--within` arguments to both install commands.

2. **If you use the feedback tool, leave a note that you updated.** Say
   what you had finished before the update, because that tells us which of
   your chats ran on the older copy. The time on the note helps too.

   ```bash
   "$feedback" note "updated the Workbench after Session 2"
   ```

   If you had only installed so far, say that. With a checkout in each
   project, leave one note per update and name the project's part
   ("tutorial" or "my project"), not its real name.

   In a new terminal, [set `feedback` again](#1-install-the-testers-copy)
   first.

3. **Open a fresh chat.** A chat that was already open keeps the rules it
   started with.

- **A message about local changes?**
  - Follow
    [Recover from local changes](README.md#recover-from-local-changes-in-the-installed-copy)
    for the checkout whose pull stopped. Those commands name the personal
    checkout. For a project installation, run them from the project's top
    folder with `.agents/context-workbench` in its place, and skip that
    guide's last check, which looks at personal wiring. Then run the update
    line again; its check is the one that counts.
- **Install says the project's rules block differs?**
  - The Workbench's
    rules changed. `--update-rules` on the install command replaces that
    block in the project's `AGENTS.md`, so use it only when the project
    means to take the new rules. Save your own edits to that file first, and
    check with whoever looks after it if the project is shared.
- **Want to see which version you have?**
  - Run
    `~/.agents/context-workbench/install --version`, or
    `./.agents/context-workbench/install --version` in a project. It prints
    one line, such as `v0.3.0-2-g1a2b3c4 · change 3`. The part after
    `v0.3.0` is normal: the testers' copy is a few commits ahead of the
    release. A copy that can't see a version tag shows only a short commit,
    such as `1a2b3c4 · change 3`.
- **Your projects need nothing after most updates**
  - When one asks something of them, whoever invited you will say so.

## What the report holds

**Every report**

- **Your setup**
  - Operating system and shell, the versions of Python, Git,
    Claude Code and Codex, which Workbench copy you run, and the result of
    `install --check` as counts.
- **Your tool settings, as facts only**
  - Whether each tool's settings
    folder exists, the *size* of your personal instruction file, whether the
    Workbench lines are in it, and how many entries your skills folder has.
    Never their contents or names.
- **Your notes file**
  - Included as you wrote it.

**The tutorial report** (`--tutorial`)

- **Files**
  - Copies of the folder's `AGENTS.md`, `CLAUDE.md` and the text
    files under `context/` and `logs/` (up to 1 MB each), plus a list of the
    other files with sizes and dates. The list skips `.git/` and `.venv/`.
- **Chats**
  - The saved chats for that folder since the day you first ran
    `start` (30 days back if you never did): your messages, the agent's
    replies, commands, their output and local paths. Text that looks like an
    e-mail address is masked.
- **Checks**
  - The Workbench's file check for the folder, with its messages.
- **Numbers**
  - The same counts as for your own project, below.

**The report for your own project**

- **Files**
  - A list of the Markdown files under `context/` and `logs/`:
    path, size, date, and the status and date from each file's header. Also
    whether the project is a workspace or a repository, and the size of its
    `AGENTS.md`. No contents.
- **Chats, as numbers**
  - For each chat started in the project since the day
    you first ran `start` (and any whose start date can't be read): which
    tool and version, when it started and ended, how many turns, which model,
    how many *tokens* (the units your tool measures text in), and how often
    each Workbench skill and script ran. Daily totals show which days you
    used the tool.
- **Three habits we measure**
  - From the actions the script recognises, it counts how
    often the agent read saved context, or used a Workbench skill or script,
    before other work; ran the file check later in the chat after editing a
    context file; and reread context within 15 tool calls after a long chat
    was summarised.
- **Checks**
  - How many problems the file check found of each kind. No messages.
- **Never**
  - Chat text, file contents, commands or tool output.

**File names feel private too?** Add `--hide-names` to the command for your
own project. Names in the file list become short codes. The folder
structure, the file extensions and a few standard names (`context`, `logs`,
`AGENTS.md`, `CLAUDE.md`, `README.md`, `state.md`) stay readable.

## If something breaks

- For personal wiring, run `~/.agents/context-workbench/install --check`. For project wiring, run `./.agents/context-workbench/install --project "$(pwd -P)" --check` from the project root. A quiet exit with status zero means the wiring passed.
- Look in [When something goes wrong](getting-started.md#6-when-something-goes-wrong).
- Still stuck? Add a note, then ask whoever invited you.
