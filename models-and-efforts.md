# Models and efforts

Your coding assistant (Codex or Claude Code) asks you to choose two settings before you’ve had a chance to form an opinion about either.

Use this page to pick a starting pair. Once you’ve checked the result
in [step 3](#3-start-with-one-chat-and-one-check), you can stop.

- Your *model* is the AI your coding assistant uses to answer you.
- Your *allowance* is how much use your plan includes before the next reset.
  [Running low?](#when-your-allowance-runs-low)
- *Effort* sets how much reasoning the model can use. Higher effort can
  take longer and use more of your allowance.

These are Workbench suggestions. We haven’t measured them on student
tasks. We checked the Codex guides for GPT-6.3 Astra and Persistent
mode on December 15, 2026, and the Claude guides for Opus 5.6 and
Sonnet 5.6 on December 22.

On December 23, 2026, we tried five combinations of model and effort
in Claude Code using Opus 5.6 and Sonnet 5.6. All five answers were
correct. Only two met every requirement. In the three tasks with an
assigned role, the agent didn’t open the instructions for that role.

We kept the same effort settings. The tasks differed, so we can’t tell
whether changing the effort would have helped. The same effort level
can also give you a different amount of reasoning on 5.6 than on 5.5.
[Check what your tool offers](#2-set-it-in-your-tool) and ask if you’re
unsure what your plan and workspace include.

## 1. Find your starting setting

Read **model / effort** as two choices. We call the starting pair for
your access *Standard*. If you also see a speed control called Standard
in Codex, leave that one alone.

| Your access | Tool | Try first, if offered |
|---|---|---|
| ChatGPT Free or Go | Codex desktop | GPT-6 Luna / High |
| ChatGPT Plus or Pro | Codex | GPT-6.2 Sol / Medium |
| Claude Pro, Max or Ultra | Claude Code | Sonnet 5.6 / Medium |
| School, lab or employer | Codex | GPT-6.2 Sol / Medium |
| School, lab or employer | Claude Code | Sonnet 5.6 / Medium |

- **Just a free Claude login?**
  - You’ll need [access to Claude Code](https://code.claude.com/docs/en/quickstart).
    Check for a course-provided tool or [Codex on your ChatGPT plan](https://learn.chatgpt.com/docs/pricing?codex-pricing-plans=individual).
- **Only Luna available?**
  - Give it one small change at a time.
- **Your school or lab provides the tool**
  - Check which models your administrator has enabled. If you have
    an API key, check the budget with the person paying for it first.

## 2. Set it in your tool

**Required setting missing?** Pause that assignment and ask whoever
specified the setting before using anything else.

- **Codex terminal**
  - Type `/model` to choose a model and effort. If you’re free to choose
    and your plan includes 6.1 Sol instead of 6.2 Sol, try it at the same effort.
- **Codex desktop app**
  - Use the model and reasoning controls beneath the message box.
    *Reasoning* is the effort setting. If you see a Power slider,
    open Advanced to choose a specific model.
- **Claude Code**
  - In the terminal type `/model sonnet`, then `/effort medium`.
    Check what `/model` shows. If you started on Opus, switching to
    Sonnet can stretch your allowance.
- **Claude Code shows an older Sonnet or Opus?**
  - Sonnet 5.6 and Opus 5.6 need Claude Code 2.1.354 or later. Exit
    Claude Code and run `claude --version` in your terminal to check yours.
  - To update, run `claude update`. If you installed with Homebrew,
    WinGet or a Linux package manager, [use its own command](https://code.claude.com/docs/en/setup#update-claude-code).
    The stable release can be about a week behind, so you may need to
    wait or switch to the latest channel.
  - Start Claude Code again and check `/model`. If your version is new
    enough and you still see an older model, your provider or
    organization may not offer 5.6 yet.
  - If you’re free to choose, you can keep working with the older model
    at the same effort.

For our suggestions, check the selected model and effort before you
start. If the effort is missing, use the nearest supported one. If the
model is missing, use a model you know is included. Check first if
you’re unsure.

[Codex models and controls](https://learn.chatgpt.com/docs/models?surface=cli) · [Claude Code model and effort settings](https://code.claude.com/docs/en/model-config)

## 3. Start with one chat and one check

A *chat* is one conversation with your assistant. A *check* is something
you can run or look at to tell whether the result is right.

Say you’ve already fit a peak and saved the result. You’d like a panel
under the plot showing the *residual* in each bin, the observed count
minus the fitted count. We’ll use this example for the rest of the page.
For your own first request, pick a small change to work you already have.

Adding a panel shouldn’t move the fit. Compare the new plot with your
saved result.

- Check the sign with a bin you can calculate. If you observed 12 events
  and the fit predicts 10, the point should be at `12 − 10 = +2`. Check
  that the points line up with their bins.
- The fitted peak and width agree with the saved fit.

If both checks pass, stay on Standard. If either check fails, give the
chat the first bin or fitted value that disagrees.

## When to spend more

If Standard is working for you, skip this section.

Our *presets* are names for pairs of settings.
[Set the model and effort yourself](#2-set-it-in-your-tool).

Try *Intensive* if one check keeps failing. Use *Deep Dive* when the
question needs its own investigation. Save *Overkill* for a hard problem
when you have allowance to spare.

**Check the cost before selecting Fable.** It can use separately billed
credits. [Check what your plan covers](#overkill-when-you-have-allowance-to-spare).

| Preset | Codex | Claude Code |
|---|---|---|
| Standard | GPT-6.2 Sol / Medium | Sonnet 5.6 / Medium |
| [Intensive](#intensive-when-one-check-still-fails) | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| [Deep Dive](#deep-dive-when-a-question-needs-its-own-investigation) | GPT-6.2 Sol / Extra high | Opus 5.6 / High |
| [Overkill](#overkill-when-you-have-allowance-to-spare) | GPT-6.3 Astra / High | Fable 5.2 / High |

- **Only Luna on your plan?**
  - Stay at GPT-6 Luna / High for every preset and take one piece at a time.
- **Astra missing from your picker?**
  - Check which choices your plan includes. For an assigned setting
    ask before substituting another model.

### Intensive, when one check still fails

Suppose adding the residual panel appears to change the fitted width.

1. Keep the saved fit as your reference.
2. Set your current chat to **High** and ask it to find the first difference between the two runs.
3. If you’re already at High or the cause is still unclear, draw the
   plot twice from the same saved fit. Switch only the panel on and off.
   Compare the width printed on each plot with the saved value.
4. Return to Standard once you’ve verified the cause.

### Deep Dive, when a question needs its own investigation

Suppose two reasonable background models give different widths.
Choose [Deep Dive](#when-to-spend-more) for one chat. In the Claude Code
terminal, type `/model opus`, then `/effort high`. Check which model
and effort you got. With Luna only, stay at High and ask for one fit at a time.

1. Fit both backgrounds to the same data over the same range.
2. Compare the change in width with the uncertainty on each width.
3. Ask which assumptions could account for the change.

Stop when you can make a decision, or when you can name the missing evidence to discuss with your supervisor. Then return to Standard.

### Overkill, when you have allowance to spare

GPT-6.3 Astra and Fable 5.2 are optional choices for a demanding investigation. You can finish everything in this guide without them.

We checked [Fable by plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
on December 18, 2026. Check your own plan and remaining allowance before
choosing it.

- **Claude Pro or a standard Team seat**
  - **Fable uses separately billed credits**. If the picker says
    “Requires usage credits”, using it costs extra.
- **Max or Ultra**
  - Up to 50% of your weekly allowance can go to Fable.
- **Fable unavailable or billed separately?**
  - Use Opus 5.6 / High if it’s included, or stay on your starting setting.

### Optional · Persistent mode in Codex

Skip this if you want to check each stage yourself. For a longer
investigation, give the chat a clear stopping point. For example, ask
it to trace the shift in the fitted width, test its explanation on
the saved data and stop before changing the fit.

- **Persistent**
  - With GPT-6.3 Astra, the chat can keep checking results and trying
    alternatives without waiting for another prompt. It can use much
    more of your allowance. Our presets use fixed effort settings.
  - In the desktop app, turn on Persistent mode in Settings → General.
    Choose GPT-6.3 Astra, then the infinity button (∞) beside the
    reasoning slider. Look for **Persistent** in the picker. Effort
    is fixed while the mode is on.
- **Ultra**
  - Codex can split work among helpers called *subagents* that work in parallel.

Keep the same permissions and stopping points in either mode. If you
ask Codex to start another chat, it may be unable to set Persistent
for you. Check the new chat’s picker before starting work.
[Persistent mode](https://learn.chatgpt.com/docs/long-running-work) · [Ultra mode](https://learn.chatgpt.com/docs/models?surface=app)

## When your allowance runs low

- **Allowance is tight**
  - Keep your Standard setting and request one fit at a time. This holds on either tool.
- **You hit a usage limit**
  - Write down the check you were on and its last result, then resume after the reset.

## Optional: settings when you split the work

Skip this section until one chat isn’t enough. For a small change, your first chat can plan, do the work and check it on Standard.

For a separate assignment, [choose the duties it needs](chat-planning.md#choose-roles-and-find-your-way-back).
One chat can lead and coordinate. Keep independent review separate.
Titles are optional.

If someone required a particular setting,
[check with them before changing it](#2-set-it-in-your-tool). Use the
alternatives below only when you’re free to choose and your plan includes them.

1. **Choose one preset for the whole group.** Start with [Standard](#standard-by-role).
   [Deep Dive](#deep-dive-by-role) and [Overkill](#overkill-by-role)
   use more of your allowance. Intensive is for one chat with a failing check.
2. **Check your access.** [Check the Fable limits](#overkill-when-you-have-allowance-to-spare)
   before using a Claude Code setting that calls for Fable.
   - **Fable unavailable or billed separately?**
     - Use Opus 5.6 / High for planning and Opus 5.6 / Extra high for
       review wherever the table calls for Fable.
   - **Only Luna available?**
     - Keep it at High for all roles and give each chat one piece you can check.
3. **Find the main job and your tool.** Use `[impl]` for the chat changing
   the plot, even if it also coordinates the review. Use `[review]` for
   the independent check. For a chat that leads and coordinates, start
   with `[lead]`. In the Claude Code terminal, `/effort xhigh` selects
   Extra high where available.

- **For the fit plot**
  - Use the [fit-plot review brief](chat-planning.md#2-make-the-change-and-get-a-fresh-pair-of-eyes).
    A fresh reviewer can use the author’s model. You decide whether to
    accept the plot.

We usually suggest spending more effort or using a different model for
planning and review. On Standard in Codex, the planner and implementer
both use Sol. Planning gets Extra high and implementation gets Medium.
A chat that only coordinates can use the same setting in all three tables.

### Standard by role

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.2 Sol / Extra high | Opus 5.6 / Medium |
| `[lead]` | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| `[impl]` | GPT-6.2 Sol / Medium | Sonnet 5.6 / Medium |
| `[review]` | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

### Deep Dive by role

**Before choosing Fable**, [check the cost and alternatives](#optional-settings-when-you-split-the-work).
It may cost extra.

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.3 Astra / High | Fable 5.2 / High |
| `[lead]` | GPT-6.2 Sol / Extra high | Opus 5.6 / High |
| `[impl]` | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| `[review]` | GPT-6.3 Astra / Medium | Opus 5.6 / Extra high |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

### Overkill by role

Fable may cost extra. [Check the cost and alternatives before choosing it](#optional-settings-when-you-split-the-work).

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.3 Astra / Extra high | Fable 5.2 / Extra high |
| `[lead]` | GPT-6.3 Astra / Medium | Opus 5.6 / Extra high |
| `[impl]` | GPT-6.2 Sol / Extra high | Opus 5.6 / High |
| `[review]` | GPT-6.3 Astra / High | Fable 5.2 / High |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

## Optional: your own preset

Skip this section until you often choose the same settings for the same roles.

1. Copy the role table closest to how you work and change the cells you want.
2. Add the table to [the global file your tool uses](make-it-yours.md#where-things-go),
   outside the Workbench block. Say when to use it and what to do if a
   setting is missing.
3. Ask a fresh chat which model and effort it would suggest for a review.
   Compare its answer with your `[review]` row. If it differs,
   [check the file and installation](make-it-yours.md#two-layers).

The Workbench developer used this example in November 2026. It assumes
Fable access and uses earlier Astra, Opus and Sonnet models. Copy the
rule and fill in your own settings from the tables above. Check your
plan before choosing Fable.

```markdown
## My preset for chat roles

Use this preset when you suggest or choose settings for these roles.
It takes precedence over the Workbench tables and my general model
preferences. If a setting is unavailable, tell me. Don’t substitute
another setting.

| Role | Codex | Claude Code |
|---|---|---|
| Plan `[plan]` | GPT-6.2 Astra / Ultra | Fable 5.2 / High |
| Lead `[lead]` | GPT-6.2 Sol / High | Opus 5.5 / High |
| Implement `[impl]` | GPT-6.2 Sol / Medium | Sonnet 5.5 / Medium |
| Review `[review]` | GPT-6.2 Astra / High | Opus 5.5 / Extra high (`xhigh`) |
| Coordinate `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |
```

- **She mixed presets**
  - She kept the implementer on Standard and chose different settings
    for planning and review. The old Astra / Ultra entry belongs to
    this historical example.
- **Your rule wins over the tables in this guide**
  - Use your own preferences even if they differ from the examples.
- **If a setting isn’t available**
  - Her rule asks the assistant to say so instead of picking a substitute. That is stricter than the fallback in step 2.
- **The rule applies when your assistant suggests or chooses settings**
  - Set the picker yourself for chats you open, as in step 2.

## Where these suggestions come from

- [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection)
- [Claude Code models, usage and limits](https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code)
- [Anthropic effort guidance](https://platform.claude.com/docs/en/build-with-claude/effort)
- [Anthropic model guide](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
