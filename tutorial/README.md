<a id="try-another-chat-or-a-step-while-youre-away"></a>

# Practice working across chats

One chat is enough for most work. Use these three short exercises when you
want a second opinion, a step that runs while you’re away or a new owner.

**[Finish the Friday talk example](../use-it.md) first.** These use the same
made-up files. After that, do them in any order. Your agent will word
things differently, so compare the facts and the files.

[Ask for a second opinion](#ask-for-a-second-opinion) · [Leave a step to run](#leave-a-step-to-run) · [Hand over sample B](#hand-over-sample-b)

<a id="plan-a-second-opinion"></a>

## Ask for a second opinion

1. Open a **new chat in the same folder**. The chat that made the slide
   already believes its own numbers.

   > **You** · You’re the independent reviewer. Do the events in
   > `friday-talk/events.csv` support slide 4 in `friday-talk/slides.md`?
   > Count them yourself. Leave the files alone.

   **Agent** · Yes. I counted each event number once per sample and got
   39 for A and 51 for B. The caption matches. No changes needed.

2. **Check it** · The reply should say how it counted. It should also give
   you both numbers, even if it agrees with the slide.
3. Take anything it found back to the first chat to fix. That chat still
   owns the slide.

[Plan a bigger review](../chat-planning.md)

<a id="prepare-one-step-to-run-while-youre-away"></a>

## Leave a step to run

You have a meeting in ten minutes. Leave a small job with clear limits.

1. **Ask for one step, with its limits.**

   > **You** · Use workbench-plan to draft one step for another chat. Count
   > the rows and the different event numbers in each sample of
   > `friday-talk/events.csv`. Write them as a table in
   > `friday-talk/backup-slide.md`. That’s the only work file it may create.
   > Don’t save or run anything yet.

   Check the input, the output and where it stops. No files should have
   changed.
2. **Save it.**

   > **You** · Save that step and give me the start sentence.

   Look for `Owner: unassigned` on that step. The new chat will take it.
3. **Paste the start sentence into a new chat in the same folder.** Send it
   to one chat only.

   **Stay until `backup-slide.md` appears.** A permission prompt stops the
   chat until you answer, even if you’ve left for your meeting. Saving the
   record can ask too.
4. **Check it when you’re back.** Expect 42 rows and 39 events for A, and
   57 and 51 for B. The step should be ticked off in the state file.
   `backup-slide.md` should be the only new file in `friday-talk`.

- **Not finished?**
  - Go back to that chat and answer any permission prompt. Don’t start a
    second one on the same step.
- **Something else changed?**
  - Ask the chat what it did and why before you undo anything.

<a id="hand-over-the-four-bin-check"></a>

## Hand over sample B

Mia wants to know *which* events were in the file twice. One chat starts
the list. Another takes over half of it. This uses the finished
[Friday talk example](../use-it.md).

**Just want a fresh chat?** You don’t need a handoff. [Save and pick up](../use-it.md#3-save-before-you-stop)
instead. Hand over when a different chat should own the work from now on.

1. **Start in one chat.**

   > **You** · Mia wants a list of the repeated event numbers in
   > `friday-talk/events.csv`. Save sample A’s in `friday-talk/repeats.csv`.
   > Record sample B as its own task that you own, not started yet. Its
   > numbers will go in the same file.

   **Agent** · Sample A repeats 1067, 1606 and 1618. Sample B is recorded
   as not started.

2. **Ask that chat to hand over sample B.**

   > **You** · Help me hand just sample B to another chat. You’re the
   > publisher. For now, have the next chat check only the column
   > names in `friday-talk/events.csv`. No counting yet.

   The *publisher* is the one chat that updates the record, so two chats
   never write it at once. You’ll get a note to paste. In the state file,
   look for a `Hold` saying the sample B handoff is pending.
3. **Open a new chat in the same folder and paste the note.** It should
   read the record, confirm the header `sample,event` and tell you
   what it’s taking over.
4. **Take its reply back to the first chat.** Paste it and say which chat
   it came from. The first chat records the new owner. Check that the
   transfer hold is gone and any unrelated holds are still in place.
5. **Go back to the second chat.** If the first chat gave you a note for
   it, paste that too.

   > **You** · The switch is recorded. Read it back, then add sample B to
   > `repeats.csv`.

   **Agent** · I own sample B now. It repeats 5264, 5506, 5641, 5797, 5807
   and 5899. I added them to `repeats.csv`.
6. **Take the result back to the first chat.** It’s still the publisher, so
   it’s the one that marks sample B done. Otherwise the state file still
   says “not started”.

**Check it** · List the repeats yourself.

```bash
awk -F, 'seen[$1, $2]++ == 1 { print $1, $2 }' friday-talk/events.csv | sort
```

Expect three lines for A and six for B. Compare them with `repeats.csv`.
The order can differ.

**Interrupted halfway?** Keep B paused while the switch is pending.
If you haven’t pasted the note, resume at step 3. If you have the reply
for this attempt, resume at step 4. Unsure it arrived? Check the same
chat before sending anything again.
[See the full handoff steps](../chat-planning.md#pick-up-where-you-left-off-or-transfer-the-assignment)

[What to ask](../use-it.md#what-to-ask) · [Plan work across chats](../chat-planning.md) · [Find help](../help.md)

---

<a id="prepare-python-inside-the-project"></a>
<a id="restore-the-paths"></a>

<a id="tutorial-a-toy-analysis-across-several-sessions"></a>
<a id="tutorial--a-peak-fit-across-several-chats"></a>
<a id="tutorial-a-peak-fit-across-several-chats"></a>
<a id="session-0-make-the-folder"></a>
<a id="session-1-set-up-the-project"></a>
<a id="the-spectrum-step"></a>
<a id="the-spectrum"></a>
<a id="protect-the-input"></a>
<a id="session-2-plan-the-analysis"></a>
<a id="session-3-decide-do-the-work-record"></a>
<a id="optional-pause-before-the-fit"></a>
<a id="continue-the-plan-and-save"></a>
<a id="session-4-switch-tools-and-finish"></a>
<a id="in-your-terminal"></a>
<a id="check-the-fit"></a>
<a id="session-5-check-and-tidy"></a>
<a id="what-youve-seen"></a>
<a id="take-the-routine-to-your-own-project"></a>
<a id="optional--before-session-3"></a>
<a id="optional-setup"></a>
<a id="optional-exercise--fit-a-peak-across-chats"></a>
<a id="1-make-a-practice-folder"></a>
<a id="2-make-and-protect-the-spectrum"></a>
<a id="3-save-the-plan-with-one-choice-open"></a>
<a id="ask-for-the-plan"></a>
<a id="4-pick-up-the-decision-in-a-new-chat"></a>
<a id="5-run-and-check-the-fit"></a>
<a id="find-your-place"></a>
<a id="optional--before-choosing-the-background"></a>
<a id="if-your-agent-starts-the-fit-early"></a>
<a id="start-another-attempt"></a>
<a id="optional--prepare-python-inside-the-project"></a>

Looking for something that used to be here?

- [Prepare Python inside the project](../getting-started.md#prepare-python-inside-the-project)
- [The peak fit tutorial](https://github.com/sathabbott/context-workbench/tree/v0.5.0/tutorial)
  from v0.5.0. Get `make-data.py` from that folder. Newer copies of
  Workbench don’t have it.
