# Set up a project

Create an empty folder outside Git. Open only trusted folders you may share.

- **Existing work**
  - [Start working](use-it.md#what-to-ask), [join a project](getting-started.md#join-an-existing-project)
    or [move your records](getting-started.md#migrate-an-existing-project).
- **Other setups**
  - [One project](getting-started.md#install-inside-one-project) ·
    [Remote machine](getting-started.md#set-up-the-workbench-on-a-remote-linux-host)

## 1. Install once per account

Installed and checked? [Skip to 2](#2-open-the-folder-in-a-new-chat).
Already use an older copy? [Update it in place](versioning.md#update).

On macOS or Linux with home folder access, open the folder in
[Claude Code or Codex](getting-started.md#2-before-you-start) and sign in.

<details>
<summary>Check Git and Python 3.9.25+ first</summary>

In a terminal, check that `git --version` prints a version.
Run `python3 --version` there and ask the agent to run it too.
For Codex, also run `"$SHELL" -lc 'python3 --version'` in the terminal.

[Fix any failure or older Python](getting-started.md#python-and-login-shells)
before continuing.

</details>

**Terminal** · One command per block, even when wrapped.
[Stop on errors](getting-started.md#install-messages).

```bash
git clone https://github.com/sathabbott/context-workbench.git ~/.agents/context-workbench
```

<details>
<summary>Verify the copy before running it</summary>

Open a second terminal in `~/.agents/context-workbench`.

- `git rev-parse --show-toplevel` names that folder.
- `git remote get-url origin` matches the URL above.
- `git rev-parse HEAD` prints the full commit ID.
- `templates/WORKBENCH.md` is a regular file.

Stop on a mismatch. For a new project you can use the trusted default
branch. [Need a particular release?](getting-started.md#choose-a-workbench-release)

</details>

In the first terminal, install rules and skills for all
[detected tools](getting-started.md#step-2-install-the-rules-and-skills).

```bash
~/.agents/context-workbench/install
```

[Installer skipped your tool?](getting-started.md#install-messages).

```bash
~/.agents/context-workbench/install --check
```

Expect silence. In Bash or Zsh, run `echo $?` immediately.
[Stop unless it prints 0](getting-started.md#install-messages).

## 2. Open the folder in a new chat

Its path normally goes on a [private list](getting-started.md#choose-a-private-list-of-known-roots).
Check commands and paths before approving.

> **You** · Set up this private Workbench workspace. Help write the rules.
> Check the installation and project.
> Ask before recording the first verified version.

<details>
<summary>See a setup example</summary>

**Agent** · What’s the project? What should I leave alone?

**You** · I’m practising for a talk. Ask before replacing a slide.

</details>

Open `context/README.md`. Expect silent checks with status 0.
Stop on failure. [Between releases, the verified version can stay blank](versioning.md#2-check-your-project).

## 3. Same chat · No data needed

> **You** · Save this decision for Friday’s talk. I want a table.

Start a **new chat in the same folder**.

> **You** · What did I choose for Friday’s talk? Show me the file.

<details>
<summary>See an example reply</summary>

**Agent** · A table. See `context/state.md` under Friday’s talk.

</details>

Check the cited file. Yours may differ.

[Follow an example in this folder](use-it.md) · [Find help](help.md)
