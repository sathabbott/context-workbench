# Models and efforts

Pick a model and effort for one small task. Your *model* is the AI
that answers you. *Effort* sets how much reasoning it can use.
Higher effort can take longer and use more of your *allowance*
(the use your plan includes before reset). These are Workbench
suggestions. We haven’t measured them on student tasks.

<details>
<summary>What we checked in December 2026</summary>

- **December 15**
  - We checked the Codex guides for GPT-6.3 Astra and Persistent mode.
- **December 22**
  - We checked the Claude guides for Opus 5.6 and Sonnet 5.6.
- **December 23**
  - We tried Sonnet 5.6 / Medium and High and Opus 5.6 / Medium,
    High and Extra high on five different Claude Code tasks.
  - All five answers were correct. Two tasks met every requirement.
    The lead, planner and reviewer skipped their role instructions.
  - We kept the suggested effort settings. The tasks differed, so
    the checks don’t tell us whether changing effort would help.
    The same level can use a different amount of reasoning on 5.6
    than on 5.5.

</details>

## 1. Find your starting setting

Read **model / effort** as two choices. We call your starting pair
*Standard*. Leave the Codex speed control of that name alone.

| Your access | Tool | Try first, if offered |
|---|---|---|
| ChatGPT Free or Go | Codex desktop | GPT-6 Luna / High |
| ChatGPT Plus or Pro | Codex | GPT-6.2 Sol / Medium |
| Claude Pro, Max or Ultra | Claude Code | Sonnet 5.6 / Medium |
| School, lab or employer | Codex | GPT-6.2 Sol / Medium |
| School, lab or employer | Claude Code | Sonnet 5.6 / Medium |

- **Free Claude login**
  - Check [Claude Code access](https://code.claude.com/docs/en/quickstart),
    a course-provided tool or [Codex on your ChatGPT plan](https://learn.chatgpt.com/docs/pricing?codex-pricing-plans=individual).
- **School, lab or employer access**
  - Check what your administrator offers. If you use an API key,
    check the budget with the person paying for it.

## 2. Set it in your tool

**Required setting missing?** Pause and ask whoever specified it
before choosing a substitute. For a suggestion, choose the nearest
supported effort or a model you know is included. Check your selected
pair before starting.

- **Codex terminal**
  - Use `/model`. If you’re free to choose, try 6.1 Sol at the same
    effort when it’s available and 6.2 Sol is missing.
- **Codex desktop**
  - Find the model and reasoning controls below the message box.
    *Reasoning* is effort. If you see a Power slider, open Advanced
    to choose a model.
- **Claude Code terminal**
  - Type `/model sonnet`, then `/effort medium`. Check `/model`.
    If using Opus, switching to Sonnet can stretch your allowance.

<details>
<summary>Claude Code shows an older Sonnet or Opus</summary>

1. Exit Claude Code and run `claude --version`. Sonnet 5.6 and Opus 5.6
   need Claude Code 2.1.354 or later.
2. Run `claude update` or [use your package manager](https://code.claude.com/docs/en/setup#update-claude-code)
   if you installed with one. The stable channel can lag by about a
   week. You may need to wait or switch to the latest channel.
3. Start Claude Code again and check `/model`. If the version is new
   enough and the model is still older, your provider or organization
   may not offer 5.6 yet. Use the older model at the same effort if
   you’re free to choose.

</details>

[Codex models and controls](https://learn.chatgpt.com/docs/models?surface=cli) · [Claude Code model and effort settings](https://code.claude.com/docs/en/model-config)

## 3. Start with one chat and one check

A *chat* is one conversation. A *check* is something you can run
or look at to see whether a result is right. Say you already have a
saved peak fit and want a panel for the *residual*, observed minus
fitted count in each bin.

> **You** · Add a residual panel using the saved fit. Keep the fit values
> unchanged and show me one bin I can check.

For 12 observed and 10 fitted, expect `12 − 10 = +2`. Check the
bin alignment and compare the peak and width with the saved fit.
If they match, stay on Standard. Otherwise report the first mismatch.

## When to spend more

Skip this if Standard works. Our *presets* name pairs you set in the tool.
Try Intensive for one failing check, Deep Dive for a new investigation,
or Overkill for harder work if you have allowance to spare.

**Check the cost before choosing Fable.** It can use separately billed
credits. [Check your plan](#overkill-when-you-have-allowance-to-spare).

| Preset | Codex | Claude Code |
|---|---|---|
| Standard | GPT-6.2 Sol / Medium | Sonnet 5.6 / Medium |
| [Intensive](#intensive-when-one-check-still-fails) | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| [Deep Dive](#deep-dive-when-a-question-needs-its-own-investigation) | GPT-6.2 Sol / Extra high | Opus 5.6 / High |
| [Overkill](#overkill-when-you-have-allowance-to-spare) | GPT-6.3 Astra / High | Fable 5.2 / High |

With only Luna, stay at GPT-6 Luna / High and work one small piece at
a time. If Astra is missing, check your plan and ask before changing
an assigned setting.

### Intensive, when one check still fails

If the residual panel appears to change the width, set the chat to
High and ask for the first difference. If you’re already at High or
the cause is unclear, draw both plots from the same saved fit, switching
only the panel on and off. Compare both widths with the saved value.
Return to Standard once you verify the cause.

### Deep Dive, when a question needs its own investigation

If two background models give different widths, compare fits on the same
data and range. Check the change against the uncertainties and ask which
assumptions could account for it. In the Claude Code terminal, use
`/model opus`, then `/effort high`, and confirm the settings.
With Luna, request one fit at a time. Return to Standard once you can
decide or name the missing evidence for your supervisor.

### Overkill, when you have allowance to spare

Use Astra or Fable only if the investigation calls for it.
We checked [Fable by plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
on December 18, 2026. Check your own plan and allowance before selecting it.

- **Claude Pro or a standard Team seat**
  - Fable uses separately billed credits. “Requires usage credits”
    in the picker means extra cost.
- **Max or Ultra**
  - Up to 50% of your weekly allowance can go to Fable.
- **Fable unavailable or billed separately**
  - Try Opus 5.6 / High if included, or stay on your starting setting.

### Optional · Persistent mode in Codex

Skip this if you want to check each stage yourself. Give longer work a
stopping point, such as checking a width shift on saved data before
editing the fit.

- **Persistent**
  - With GPT-6.3 Astra, Codex can keep checking and trying options
    without another prompt. It can use much more allowance.
  - In the desktop app, turn it on under Settings → General. Choose
    GPT-6.3 Astra, then the infinity button (∞) beside the reasoning
    slider. Look for **Persistent** in the picker. Effort is fixed
    in this mode. Check the picker in each new chat, since Codex may
    be unable to set Persistent for you.
- **Ultra**
  - Codex can split work among *subagents*, helpers that work in
    parallel.

Keep the same permissions and stopping points in either mode.
[Persistent mode](https://learn.chatgpt.com/docs/long-running-work) · [Ultra mode](https://learn.chatgpt.com/docs/models?surface=app)

## When your allowance runs low

If allowance is tight, stay on Standard and ask for one fit at a time.
At a usage limit, save the check and its last result. Resume after reset.

<a id="optional-settings-when-you-split-the-work"></a>

## Settings by role (optional)

Skip this until one chat isn’t enough. [Choose the roles](chat-planning.md#choose-roles-and-find-your-way-back)
by their main duty. Use `[impl]` for the chat changing the plot,
even if it coordinates. Use `[lead]` for the chat that leads and
coordinates. Keep `[review]` separate and
[give it a brief](chat-planning.md#2-make-the-change-and-get-a-fresh-pair-of-eyes).
A fresh reviewer can use the author’s model. You decide whether to accept the plot.

1. Start with Standard for the group. Deep Dive and Overkill use
   more allowance. Intensive covers one chat with a failing check.
2. [Check Fable costs and limits](#overkill-when-you-have-allowance-to-spare).
   Where the tables call for Fable, use Opus 5.6 / High for planning
   and Opus 5.6 / Extra high for review if Fable is unavailable or billed
   separately and you can choose. With only Luna, use High for all roles
   and give each chat one piece you can check.
3. Choose the row for each chat and your tool. In Claude Code,
   `/effort xhigh` selects Extra high where available.
   [Check before substituting a required setting](#2-set-it-in-your-tool).

### Standard by role

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.2 Sol / Extra high | Opus 5.6 / Medium |
| `[lead]` | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| `[impl]` | GPT-6.2 Sol / Medium | Sonnet 5.6 / Medium |
| `[review]` | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

### Deep Dive by role

Fable may cost extra. [Check cost and alternatives](#optional-settings-when-you-split-the-work).

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.3 Astra / High | Fable 5.2 / High |
| `[lead]` | GPT-6.2 Sol / Extra high | Opus 5.6 / High |
| `[impl]` | GPT-6.2 Sol / High | Sonnet 5.6 / High |
| `[review]` | GPT-6.3 Astra / Medium | Opus 5.6 / Extra high |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

### Overkill by role

Fable may cost extra. [Check cost and alternatives](#optional-settings-when-you-split-the-work).

| Role | Codex | Claude Code |
|---|---|---|
| `[plan]` | GPT-6.3 Astra / Extra high | Fable 5.2 / Extra high |
| `[lead]` | GPT-6.3 Astra / Medium | Opus 5.6 / Extra high |
| `[impl]` | GPT-6.2 Sol / Extra high | Opus 5.6 / High |
| `[review]` | GPT-6.3 Astra / High | Fable 5.2 / High |
| `[coord]` | GPT-6 Luna / High | Haiku 5.5 / High |

<a id="optional-your-own-preset"></a>

## Save your own preset (optional)

1. Copy a role table to [your global instructions](make-it-yours.md#where-things-go)
   outside the Workbench block. Pick settings your plan includes.
2. Say when to use the table and what to do when a setting is missing.
   Your rule takes precedence when the agent suggests or chooses
   settings. Set the picker yourself for chats you open.
3. Ask a fresh chat what it would suggest for a review. If the reply
   differs from your `[review]` row, [check your installation](make-it-yours.md#two-layers).

<details>
<summary>November 2026 example with earlier models</summary>

The Workbench developer kept implementation on Standard and chose
different planning and review settings. This example assumed Fable
access and includes an earlier Astra / Ultra setting. Copy the rule
and fill it with settings from your plan.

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

</details>

## Where these suggestions come from

- [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection)
- [Claude Code models, usage and limits](https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code)
- [Anthropic effort guidance](https://platform.claude.com/docs/en/build-with-claude/effort)
- [Anthropic model guide](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
