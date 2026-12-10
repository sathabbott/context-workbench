# Models and efforts

Your coding assistant (Codex or Claude Code) asks you to choose two settings before you’ve had a chance to form an opinion about either.

This page gives you a starting setting for your plan and tells you when it’s worth changing. Steps 1 to 3 get you going; the rest is there for when you need it.

- *Model* is which assistant does the work.
- *Allowance* is how much your plan lets you use before you have to wait for a reset.
- *Effort* is how much reasoning the model spends on each request. Higher effort is slower and uses more of your allowance.

Note that these are suggestions based on the providers’ own guidance, checked November 19, 2026. We haven’t measured them on student tasks. Model names change often, so if your screen doesn’t match this page, that’s normal; please ask!

## 1. Find your starting setting

1. Find your plan in the first column. If your school, lab or employer gave you access, use the last row.
2. Read **model / effort** as two separate choices. We call this starting pair *Standard*.
3. Set both in your tool, in step 2 below. Codex also has a speed control with a value called Standard; that is a different setting, and you can leave it alone.

| Your plan | Tool | Standard setting | Good to know |
|---|---|---|---|
| ChatGPT Free or Go | Codex desktop app | **GPT-6 Luna / High**, if offered | If the picker offers a different included model, use that. Give it one small change at a time. |
| ChatGPT Plus or Pro | Codex | **GPT-6.2 Sol / Medium** | If you see 6.1 Sol instead, use it at the same effort. Leave the speed control on Standard. |
| Claude Free | None | None | A free Claude login alone doesn’t include Claude Code. Use a course-provided coding tool, or Codex Free if available to you. |
| Claude Pro, Max or Ultra | Claude Code | **Sonnet 5.5 / Medium** | Claude Code starts on Opus 5.5, which uses more of your allowance. Set Sonnet yourself in step 2. |
| A school, lab or employer provides the tool | Whichever they provide | **GPT-6.2 Sol / Medium** or **Sonnet 5.5 / Medium**, if your seat offers it | On ChatGPT Edu or Enterprise, an administrator must enable the 6.2 models. If Claude Code reaches you through a cloud service, `/model sonnet` can select an older version; check what `/model` shows. If you have an API key, check the course or lab budget before using it. |

Check what your plan includes:

- [Codex plan access](https://learn.chatgpt.com/docs/pricing?codex-pricing-plans=individual)
- [Claude Code access](https://code.claude.com/docs/en/quickstart)

## 2. Set it in your tool

- **Codex terminal**
  - Type `/model`. It opens the model and effort picker.
- **Codex desktop app**
  - Open the model menu and choose the model from your row. Then open the reasoning control and choose the effort from that row. Reasoning is the effort setting.
- **Claude Code**
  - Type `/model sonnet`, then `/effort medium`.

If a setting named in this guide isn’t in your picker:

- **The model is there, but the effort is missing?**
  - Choose the nearest effort offered for that model.
- **The model is missing?**
  - Use the model your tool has already selected.

More on the settings:

- [Codex models](https://learn.chatgpt.com/docs/models?surface=cli)
- [Claude Code settings](https://code.claude.com/docs/en/model-config)

## 3. Start with one chat and one check

A *chat* is one conversation with your assistant. A *check* is something you can run or look at that tells you whether the result is right. For your first requests, **one chat and one check** is all you need.

This guide uses one example throughout. It is only an example; for your own first request, pick one small change to work you already have. Say you’ve already fit a peak and saved the result. You ask your assistant for a panel below the fit plot showing the *residual* in each bin (the observed count minus the fitted count).

Adding a panel shouldn’t move the fit, so compare the new plot with the saved fit. Look for two things in that comparison.

- The panel shows the residual in each bin.
- The fitted peak and width agree with the saved fit.

If both are true, the check passes and you’re done: stay on Standard. You can stop reading here.

## When to spend more

Skip this section until a check fails or a question needs more work than your everyday requests.

Standard is the first of four *presets*. For one chat, each preset is a model / effort pair for one situation: read across its row. The names are ours, so you won’t find them in your picker; you set the model and effort yourself, as in step 2.

| Preset | Use it when | Codex | Claude Code |
|---|---|---|---|
| **Standard** | Everyday work with one chat and one check. | GPT-6.2 Sol / Medium | Sonnet 5.5 / Medium |
| **Intensive** | One check still fails. | GPT-6.2 Sol / High | Sonnet 5.5 / High |
| **Deep Dive** | A question needs its own investigation. | GPT-6.2 Sol / Extra high | Opus 5.5 / High |
| **Overkill** | A demanding investigation, and you have allowance to spare. | GPT-6.2 Astra / High | Fable 5.2 / High |

**Only Luna on your plan?** Stay at GPT-6 Luna / High for every preset and take one piece at a time.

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
| Claude Code | **Opus 5.5 / High**. Type `/model opus`, then `/effort high`; Opus starts at Medium. |

Then ask one chat to do the following.

- Fit both models to the same data.
- Compare the shift with the fit uncertainty.
- Check which assumptions could account for it.

Stop when you can make a decision, or when you can name the missing evidence to discuss with your supervisor. Then return to Standard.

### Overkill, when you have allowance to spare

GPT-6.2 Astra and Fable 5.2 are optional choices for a demanding investigation. You can finish everything in this guide without them.

- Note that on Claude Pro, **Fable uses separately billed credits**. If the `/model` picker shows “Requires usage credits” on the Fable row, using it costs extra.
- On Claude Max and Ultra, Fable is included for up to 50% of your weekly usage limits.
- **Fable not included, or it would cost extra?**
  - Stay on the Deep Dive setting, Opus 5.5 / High.
- See [Fable by plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) for the rest.

## When your allowance runs low

- **Allowance is tight**
  - Keep your Standard setting and request one fit at a time. This holds on either tool.
- **You hit a usage limit**
  - Write down the check you were on and its last result, then resume after the reset.

## Optional: settings when you split the work

Skip this section until one chat isn’t enough. For a small change, your first chat can plan, do the work and check it on Standard.

When another chat has a separate job, give each chat one role. The roles and their tags in brackets are our labels; you type a tag into a chat’s title. [Planning work across chats](chat-planning.md) covers the briefs, the findings and how each result comes back.

| Role | What the chat does |
|---|---|
| Plan `[plan]` | Choose an approach that other work will depend on. |
| Lead `[lead]` | Own the result and bring decisions back to you. Your original chat can lead. |
| Coordinate `[coord]` | Check that agreed inputs are ready and send each result to its owner. Pass conflicting findings to the lead. |
| Implement `[impl]` | Make one change and run its check. |
| Review `[review]` | Use a fresh chat to look for a missed assumption. Give it the requirement, result and evidence. |

The presets apply here too, as columns.

1. Find the table for your tool.
2. Choose one column for the whole split. Start with **Standard**, unless you have allowance to spare. Intensive is for one chat with a failing check, so it has no column here.
3. For each chat, read across its role’s row to your column, and set that model and effort. For the fit plot, use the **Implement** row for the chat changing the plot and the **Review** row for the chat checking it.

- **The model follows how open the job is**
  - The plan gets the biggest model. The implementer gets clear instructions and a smaller one.
- **The effort follows how much checking the job needs**
  - In each table column below, the reviewer gets a higher effort or a bigger model than the implementer. On a Luna-only plan, both use GPT-6 Luna / High.
- **The coordinator stays on the small model**
  - Its job doesn’t get harder when the physics does.
- **Intensive isn’t a way to staff a split**
  - It’s what one stuck chat does: raise that chat’s effort one step, find the cause, then go back.

**Claude Code**

| Role | Standard | Deep Dive | Overkill |
|---|---|---|---|
| Plan `[plan]` | Opus 5.5 / Medium | Fable 5.2 / High | Fable 5.2 / Extra high* |
| Lead `[lead]` | Sonnet 5.5 / High | Opus 5.5 / High | Opus 5.5 / Extra high* |
| Implement `[impl]` | Sonnet 5.5 / Medium | Sonnet 5.5 / High | Opus 5.5 / High |
| Review `[review]` | Sonnet 5.5 / High | Opus 5.5 / Extra high* | Fable 5.2 / High |
| Coordinate `[coord]` | Haiku 5.5 / High | Haiku 5.5 / High | Haiku 5.5 / High |

**Codex**

| Role | Standard | Deep Dive | Overkill |
|---|---|---|---|
| Plan `[plan]` | GPT-6.2 Sol / Extra high | GPT-6.2 Astra / High | GPT-6.2 Astra / Extra high |
| Lead `[lead]` | GPT-6.2 Sol / High | GPT-6.2 Sol / Extra high | GPT-6.2 Astra / Medium |
| Implement `[impl]` | GPT-6.2 Sol / Medium | GPT-6.2 Sol / High | GPT-6.2 Sol / Extra high |
| Review `[review]` | GPT-6.2 Sol / High | GPT-6.2 Astra / Medium | GPT-6.2 Astra / High |
| Coordinate `[coord]` | GPT-6 Luna / High | GPT-6 Luna / High | GPT-6 Luna / High |

- **\*Extra high in Claude Code is called `xhigh`**
  - It is the level above High. Type `/effort xhigh`.
- **Fable not included in your plan?**
  - Use Opus 5.5 / High where a plan cell says Fable, and Opus 5.5 / Extra high* where a review cell does.
- **Only Luna on your plan?**
  - Keep it at High and give it one piece you can check.
- **For the fit plot**
  - Give the review chat the script, the new plot and the saved fit so it can check the change independently. A fresh review chat can use the same model as the author. You decide whether to accept the plot.
- **What about GPT-6.1 Terra?**
  - OpenAI positions it for writing, reading charts and screenshots, and working in apps. It ranks below Sol for software engineering, so it has no role here.

## Optional: your own preset

Skip this section until you often choose the same settings for the same roles.

The presets are suggestions. If you keep changing the same cells, write your own preset down once as a personal rule. Your assistant then uses it when it suggests settings for a new chat.

1. Copy the column closest to how you work and change the cells you want.
2. Put it in your personal instructions: `~/.claude/CLAUDE.md` for Claude Code, `~/.codex/AGENTS.md` for Codex. [Make it yours](make-it-yours.md#where-things-go) shows where your own lines go.
3. Open a fresh chat and ask which model and effort it would suggest for a review chat. It should answer with yours.

Here is a real one. It is the preset of the Workbench’s developer, exactly as it sits in her `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`.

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

- **It mixes the columns**
  - She spends more than Standard on the plan and the review, and keeps the implementer on Standard.
- **Her Codex plan cell goes beyond the Overkill column**
  - She uses Astra / Ultra where the table says Astra / Extra high. Don’t copy that cell on a student plan.
- **Your rule wins over the tables in this guide.**
- **If a setting isn’t available**
  - Her rule asks the assistant to say so instead of picking a substitute. That is stricter than the fallback in step 2.
- **The rule applies when your assistant suggests or chooses settings**
  - It doesn’t change the picker of a chat you open yourself; set that as in step 2.

## Where these suggestions come from

- [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection)
- [Claude Code models, usage and limits](https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code)
- [Anthropic effort guidance](https://platform.claude.com/docs/en/build-with-claude/effort)
- [Anthropic model guide](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
