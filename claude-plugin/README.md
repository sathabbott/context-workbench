# Try the Workbench commands in Claude Code

Use these two optional commands when you want to choose the Workbench planner
or prepare a handoff in Claude Code. You'll need the Claude Code terminal
app and a [working Workbench installation](../README.md#install).

## Start in your practice folder

1. Open a terminal in the folder where you want to plan your work.
2. Start Claude Code with the plugin for this session.

   ```bash
   claude --plugin-dir "$HOME/.agents/context-workbench/claude-plugin"
   ```

3. At the Claude Code prompt, type `/context-workbench:`. Look for
   `plan` and `handoff` in the command list.

## Try a draft plan

```text
/context-workbench:plan Use this chat to plan a peak fit and one new chat to review it. Leave the fit range open. Show me a draft and wait before saving or starting the fit.
```

Look for **◆** beside the name of the chat that owns the fit and **return
here** beside its title. Bring the reviewer's findings back to that chat.

## Prepare a handoff brief

```text
/context-workbench:handoff The count chat owns the fit. Draft a brief for a second chat to check the count. Keep the current owner and wait.
```

You should get a brief you can copy. The count chat still owns the fit.

To leave, type `/exit`. Next time, start `claude` on its own to use your
usual Workbench setup.
