# <img src="website/mark.svg" id="context-workbench" width="32" height="32" align="absmiddle" alt=""> Context Workbench

With Workbench, your coding *agent* (Claude Code or Codex) saves
decisions in files your next chat can read.

<a id="what-did-we-decide-yesterday"></a>

## Today · You fixed a bug after making slides

> **You** · Does Figure 3 use the corrected count?

**Agent** · No. The run log shows it used the old count.

> **You** · Leave it out of my talk. Save why. Ask before remaking it.

<details>
<summary>What did the agent save?</summary>

**Agent** · I updated `context/state.md`.

```markdown
- **Hold** · Leave Figure 3 out of the talk. It uses the old count.
- **Hold** · Ask before remaking Figure 3.
```

</details>

## Tomorrow · New chat, same folder

> **You** · What’s left before my talk?

**Agent** · Figure 3 stays out. You’re deciding whether to remake it.
See `context/state.md`.

<a id="what-you-need"></a>
<a id="install"></a>
<a id="personal-installation"></a>
<a id="choose-what-to-do-next"></a>
<a id="use-it"></a>

**[Set up a project](setup.md)** · **[Follow an example](use-it.md)** · **[What to ask](use-it.md#what-to-ask)**

<a id="already-use-an-agent"></a>
<a id="already-have-a-system"></a>
<a id="build-on-it"></a>
<a id="what-it-costs"></a>

## Is it worth it?

- **What you get**
  - Plain files you can read and correct. Claude Code and Codex use the
    same ones, so you can switch tools or start a new chat.
- **What you give up**
  - Every project uses the same folder layout. Workbench is in early
    development (0.x), so some updates need [changes to your projects](versioning.md).
- **What it can’t do**
  - Nothing forces the agent to save. It can miss a step or get an
    answer wrong, so check the file it cites.

Already happy with your own notes? Open a new chat and ask what you decided
last week. If it finds the answer and shows you where, you may not need this.

<a id="check"></a>
<a id="update"></a>
<a id="choose-a-release"></a>
<a id="confirm-the-checkout"></a>
<a id="preview-each-project"></a>
<a id="reinstall-and-check"></a>
<a id="recover-from-local-changes-in-the-installed-copy"></a>
<a id="uninstall"></a>
<a id="references"></a>
<a id="license"></a>

macOS or Linux · Python 3.9.25+ · [Help](help.md) · [Discussions](https://github.com/sathabbott/context-workbench/discussions)

[Upgrading from v0.5?](upgrade-v0.6.md) · [Check](versioning.md#check) · [Update](versioning.md#update) · [Recovery](versioning.md#recover-from-local-changes-in-the-installed-copy) · [Uninstall](versioning.md#uninstall) · [BSD 3-Clause](LICENSE)
