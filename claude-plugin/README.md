# Try the Workbench commands in Claude Code

These two optional commands start the Workbench planner or handoff skill by
name for one Claude Code session. You'll need the Claude Code terminal app
and a [working Workbench installation](../README.md#install).

## Start in your practice folder

1. Open a terminal in a practice folder that already has Workbench context
   files, such as your [tutorial folder](../tutorial/README.md).
2. Start Claude Code with the plugin for this session.

   ```bash
   claude --plugin-dir "$HOME/.agents/context-workbench/claude-plugin"
   ```

3. At the Claude Code prompt, type `/context-workbench:`. Look for
   `plan` and `handoff` in the command list.
   If Claude Code can't find the plugin or the commands don't appear,
   [update the Workbench](../README.md#update) and start again.

Claude may ask for permission to read the installed skill in
`~/.agents/context-workbench`. You can allow that read to continue or
decline it to stop the command. If the file is missing, follow the
[Workbench install steps](../README.md#install). After updating the
Workbench, start a fresh plugin session with the command above.

## Try a draft plan

```text
/context-workbench:plan Use this chat to plan a peak fit and one new chat to review it. Leave the fit range open. Show me a draft and wait before saving or starting the fit.
```

Look for one line with **◆** (a diamond), the title of the chat that owns
the fit, and **return here**. Claude shows the draft and waits. If it
suggests a fit range anyway, treat that range as unchecked and ask Claude
to keep it open before you agree to save. Tell Claude when to start the
fit. Bring the reviewer's findings back to the chat named on the ◆ line.

## Prepare a handoff brief

This example needs a count already saved in `context/state.md`, with its
owner named in the same task entry. If you saved it in another file, use
that file's name in the command. If nothing is saved yet, skip this example.

```text
/context-workbench:handoff Read the saved count in context/state.md. Give me just a brief I can copy to another chat to check that count. Keep the current owner.
```

You should get a brief you can copy, and Claude stops there. Your task
entry still names the same owner.

## Leave the session

To leave, type `/exit`. The two commands end with the session. Next time,
start `claude` on its own to use your usual Workbench setup.
