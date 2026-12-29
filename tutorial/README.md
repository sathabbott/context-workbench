<a id="try-another-chat-or-a-step-while-youre-away"></a>

# Practice working across chats

One chat is enough for most work. Use these three short exercises when you
want a second opinion, a new owner or a step that runs while you’re away.

[Ask for a second opinion](#ask-for-a-second-opinion) · [Hand over sample B](#hand-over-sample-b) · [Leave a step to run](#leave-a-step-to-run)

They use the made-up `friday-talk` folder. [Copy it first](../use-it.md#before-you-start)
if you haven’t. You can do these in any order. Your agent will word things
differently, so compare the facts and the files.

<a id="plan-a-second-opinion"></a>

## Ask for a second opinion

**First** · Finish [the Friday talk example](../use-it.md), so there’s
something to check.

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

<a id="hand-over-the-four-bin-check"></a>

## Hand over sample B

Mia wants to know *which* events were in the file twice. One chat starts
the list. Another takes over half of it.

1. **Start in one chat.**

   > **You** · Mia wants a list of the repeated event numbers in
   > `friday-talk/events.csv`. Save sample A’s in `friday-talk/repeats.csv`.
   > Record sample B as its own task that you own, not started yet. Its
   > numbers will go in the same file.

   **Agent** · Sample A repeats 1067, 1606 and 1618. Sample B is recorded
   as not started.

2. **Ask that chat to hand over sample B.**

   > **You** · Help me hand just sample B to another chat. You’re the
   > publisher.

   The *publisher* is the one chat that updates the record, so two chats
   never write it at once. You’ll get a note to paste. In the state file,
   sample B should now say a handoff is pending.
3. **Open a new chat in the same folder and paste the note.** It should
   read the record and tell you what it’s taking over. It shouldn’t start
   yet.
4. **Take its reply back to the first chat.** Paste it and say which chat
   it came from. The first chat records the new owner. Check that the
   pending line is gone from the state file.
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

Expect three lines for A and six for B.

**Interrupted halfway?** Look at sample B in the state file. If the handoff
is still pending, pick up at step 3, or at step 4 if you have the reply.
Sample B stays with the first chat until the switch is recorded.

<a id="prepare-one-step-to-run-while-youre-away"></a>

## Leave a step to run

You have a meeting in ten minutes. Leave a small job that can’t wander off.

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

   In the state file, the step should say `Owner: unassigned`. That means
   nobody has started it.
3. **Paste the start sentence into a new chat in the same folder.** Send it
   to one chat only.

   **Stay for the first minute.** A permission prompt stops the chat until
   you answer, even if you’ve left for your meeting.
4. **Check it when you’re back.** Expect 42 rows and 39 events for A, and
   57 and 51 for B. The step should be ticked off in the state file.
   `backup-slide.md` should be the only new file in `friday-talk`.

**Something else changed?** Ask the chat what it did and why before you
undo anything.

[What to ask](../use-it.md#what-to-ask) · [Plan work across chats](../chat-planning.md) · [Find help](../help.md)

---

<a id="prepare-python-inside-the-project"></a>
<a id="restore-the-paths"></a>

Looking for something that used to be here?

- [Prepare Python inside the project](../getting-started.md#prepare-python-inside-the-project)
- [The peak fit tutorial](https://github.com/sathabbott/context-workbench/tree/v0.5.0/tutorial), as it was in v0.5.0
