# Models and efforts

Your coding assistant (Codex or Claude Code) asks you to choose two settings before you’ve had a chance to form an opinion about either.

Use this page to pick a starting pair. Once you’ve checked the result
in [step 3](#3-start-with-one-chat-and-one-check), you can stop.

- *Model* is which assistant does the work.
- *Allowance* is how much your plan lets you use before you have to wait for a reset.
- *Effort* is how much reasoning the model spends on each request. Higher effort is slower and uses more of your allowance.

These are Workbench suggestions. We haven’t measured them on student
tasks. We checked the Codex guides for GPT-6.3 Astra and Persistent
mode on December 15, 2026. Your choices depend on your plan and
workspace. [Check what your tool offers](#2-set-it-in-your-tool) and
ask if you’re unsure what’s included.

## 1. Find your starting setting

Read **model / effort** as two choices. We call this pair *Standard*.
That’s our name for a starting point. If you also see a speed control
called Standard in Codex, leave that one alone.

| Your access | Tool | Try first, if offered |
|---|---|---|
| ChatGPT Free or Go | Codex desktop | GPT-6 Luna / High |
| ChatGPT Plus or Pro | Codex | GPT-6.2 Sol / Medium |
| Claude Pro, Max or Ultra | Claude Code | Sonnet 5.5 / Medium |
| School, lab or employer | Codex or Claude Code | GPT-6.2 Sol / Medium or Sonnet 5.5 / Medium |

- **Just a free Claude login?**
  - You’ll need [access to Claude Code](https://code.claude.com/docs/en/quickstart).
    Check for a course-provided tool or [Codex on your ChatGPT plan](https://learn.chatgpt.com/docs/pricing?codex-pricing-plans=individual).
- **Only Luna available?**
  - Give it one small change at a time.
- **Your school or lab provides the tool**
  - Check which models your administrator has enabled. If you have
    an API key, check the budget with the person paying for it first.

## 2. Set it in your tool

- **Codex terminal**
  - Type `/model` to choose a model and effort. If you see 6.1 Sol
    instead of 6.2 Sol, try it at the same effort.
- **Codex desktop app**
  - Use the model and reasoning controls beneath the message box.
    *Reasoning* is the effort setting. If you see a Power slider,
    open Advanced to choose a specific model.
- **Claude Code**
  - In the terminal type `/model sonnet`, then `/effort medium`.
    Check what `/model` shows. Some cloud providers use an earlier
    Sonnet for that command. If you started on Opus, switching to
    Sonnet can stretch your allowance.

For these suggestions, use the nearest supported effort if one is
missing. If the model is missing, use the included model your tool
selected. If someone requested a **specific** setting for an assignment,
check with them before changing it.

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

- The panel shows the residual in each bin.
- The fitted peak and width agree with the saved fit.

If both are true, stay on Standard. You’re done.

## When to spend more

If **Standard** is working for you, skip this section.

Try **Intensive** if one check keeps failing. Use **Deep Dive** when
the question needs its own investigation. Save **Overkill** for a
hard problem when you have allowance to spare.

These *presets* are our names for pairs of settings. Set the model and
effort yourself as in [step 2](#2-set-it-in-your-tool).

**Check the cost before selecting Fable.** It can use separately billed
credits. [Check what your plan covers](#overkill-when-you-have-allowance-to-spare).

| Preset | Codex | Claude Code |
|---|---|---|
| Standard | GPT-6.2 Sol / Medium | Sonnet 5.5 / Medium |
| [Intensive](#intensive-when-one-check-still-fails) | GPT-6.2 Sol / High | Sonnet 5.5 / High |
| [Deep Dive](#deep-dive-when-a-question-needs-its-own-investigation) | GPT-6.2 Sol / Extra high | Opus 5.5 / High |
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
3. Narrow the comparison if you’re already at High or the cause is still unclear. For example, run the same saved fit with the panel switched off.
4. Return to Standard once you’ve verified the cause.

### Deep Dive, when a question needs its own investigation

Suppose two reasonable background models give different widths. Choose your Deep Dive setting before you start the comparison.

| Your tool | Deep Dive setting |
|---|---|
| Codex with Sol | **GPT-6.2 Sol / Extra high** |
| Codex with Luna only | **GPT-6 Luna / High**. Ask for one fit at a time, then compare the two widths. |
| Claude Code | **Opus 5.5 / High**. Type `/model opus`, then `/effort high`. Check the effort in your session. |

Then ask one chat to do the following.

- Fit both models to the same data.
- Compare the shift with the fit uncertainty.
- Check which assumptions could account for it.

Stop when you can make a decision, or when you can name the missing evidence to discuss with your supervisor. Then return to Standard.

### Overkill, when you have allowance to spare

GPT-6.3 Astra and Fable 5.2 are optional choices for a demanding investigation. You can finish everything in this guide without them.

- On Claude Pro and standard Team seats, **Fable uses separately billed
  credits**. If the picker says “Requires usage credits”, using it costs extra.
- On Max and Ultra, up to 50% of the weekly allowance can go to
  Fable. Check the remaining allowance before you start.
- **Fable not included, or it would cost extra?**
  - Stay on the Deep Dive setting, Opus 5.5 / High.
- See [Fable by plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) for the rest.

### Optional · Persistent mode in Codex

Skip this if you want to check each stage yourself. For a longer
investigation, give the chat a clear stopping point. For example, ask
it to trace the shift in the fitted width, test its explanation on
the saved data and stop before changing the fit.

- **Persistent**
  - With GPT-6.3 Astra, the chat can keep checking results and trying
    alternatives without waiting for another prompt. It can use
    substantially more tokens. Our presets use fixed effort settings.
  - In the desktop app, turn on Persistent mode in Settings → General.
    Choose GPT-6.3 Astra, then the infinity button (∞) beside the
    reasoning slider. Look for **Persistent** in the picker. Effort
    is fixed while the mode is on.
- **Ultra**
  - Codex uses helpers called *subagents* to work in parallel.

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

When another chat has a separate job, give each chat one role. The roles and their tags in brackets are our labels. You type a tag into a chat’s title. [Planning work across chats](chat-planning.md) covers the briefs, the findings and how each result comes back.

| Role | What the chat does |
|---|---|
| Plan `[plan]` | Choose an approach that other work will depend on. |
| Lead `[lead]` | Own the result and bring decisions back to you. Your original chat can lead. |
| Coordinate `[coord]` | Check that agreed inputs are ready and send each result to its owner. Send technical disputes to the assigned reviewer and changes of plan to the lead. |
| Implement `[impl]` | Make one change and run its check. |
| Review `[review]` | Use a fresh chat to look for a missed assumption. Give it the requirement, result and evidence. |

1. **Choose one preset for the whole group.** Start with [Standard](#standard-by-role).
   [Deep Dive](#deep-dive-by-role) and [Overkill](#overkill-by-role)
   use more of your allowance. Intensive is for one chat with a failing check.
2. **Check your access.** [Check the Fable limits](#overkill-when-you-have-allowance-to-spare)
   before using a Claude Code setting that calls for Fable.
   - **Fable unavailable or billed separately?**
     - Use Opus 5.5 / High for planning and Opus 5.5 / Extra high for
       review wherever the table calls for Fable.
   - **Only Luna available?**
     - Keep it at High for all roles and give each chat one piece you can check.
3. **Find the role and your tool.** For the fit plot, look up `[impl]`
   for the chat changing the plot and `[review]` for the one checking it.
   Set the model and effort for each chat. In Claude Code, Extra high
   is one level above High. Type `/effort xhigh`.

- **The model follows how open the job is**
  - The plan gets the biggest model. The implementer gets clear instructions and a smaller one.
- **The effort follows how much checking the job needs**
  - The reviewer gets a higher effort or a bigger model than the
    implementer. On a Luna-only plan, both use GPT-6 Luna / High.
- **The coordinator stays on the small model**
  - Its job doesn’t get harder when the physics does.

### Standard by role

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.2 Sol / Extra high | Opus 5.5 / Medium |
| `[lead]` | GPT-6.2 Sol / High | Sonnet 5.5 / High |
| `[impl]` | GPT-6.2 Sol / Medium | Sonnet 5.5 / Medium |
| `[review]` | GPT-6.2 Sol / High | Sonnet 5.5 / High |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

### Deep Dive by role

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.3 Astra / High | Fable 5.2 / High |
| `[lead]` | GPT-6.2 Sol / Extra high | Opus 5.5 / High |
| `[impl]` | GPT-6.2 Sol / High | Sonnet 5.5 / High |
| `[review]` | GPT-6.3 Astra / Medium | Opus 5.5 / Extra high |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

### Overkill by role

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.3 Astra / Extra high | Fable 5.2 / Extra high |
| `[lead]` | GPT-6.3 Astra / Medium | Opus 5.5 / Extra high |
| `[impl]` | GPT-6.2 Sol / Extra high | Opus 5.5 / High |
| `[review]` | GPT-6.3 Astra / High | Fable 5.2 / High |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

- **For the fit plot**
  - Give the review chat the script, the new plot and the saved fit so it can check the change independently. A fresh review chat can use the same model as the author. You decide whether to accept the plot.
- **What about GPT-6.1 Terra?**
  - Terra is aimed at writing, visual work and using apps. These examples focus on coding, so we’ve used Sol.

## Optional: your own preset

Skip this section until you often choose the same settings for the same roles.

The presets are suggestions. If you keep changing the same cells, write your own preset down once as a personal rule. Your assistant then uses it when it suggests settings for a new chat.

1. Copy the role table closest to how you work and change the cells you want.
2. Put it in `~/.claude/CLAUDE.md` for Claude Code or `~/.codex/AGENTS.md` for Codex. [Make it yours](make-it-yours.md#where-things-go) shows where your own lines go.
3. Open a fresh chat and ask which model and effort it would suggest for a review chat. It should answer with yours.

Here’s an example the Workbench’s developer used in November 2026.
It assumes access to Fable. Choose settings your own plan covers.

```markdown
## My preset for chat roles

When you suggest or choose the model and effort for a chat with one of these roles, use this preset. It wins over the Workbench guide's tables and over my general model preferences. If a setting isn't available, tell me instead of substituting one.

| Role | Claude Code | Codex |
|---|---|---|
| Plan `[plan]` | Fable 5.2 / High | GPT-6.2 Astra / Ultra |
| Lead `[lead]` | Opus 5.5 / High | GPT-6.2 Sol / High |
| Implement `[impl]` | Sonnet 5.5 / Medium | GPT-6.2 Sol / Medium |
| Review `[review]` | Opus 5.5 / Extra high (`xhigh`) | GPT-6.2 Astra / High |
| Coordinate `[coord]` | Haiku 5.5 / High | GPT-6 Luna / High |
```

- **It mixes presets**
  - She spends more than Standard on the plan and the review, and keeps the implementer on Standard.
- **Her Codex planning setting goes beyond Overkill**
  - She uses Astra / Ultra where the table says Astra / Extra high. Don’t copy that cell on a student plan.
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
