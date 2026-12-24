# Use your own work

Open your project. Use your filenames.

<details>
<summary>Command limits? Mention them first.</summary>

Give the full folder path with links resolved, shell limits and the
path to any required Git wrapper. The agent checks the assignment,
owner and holds before the version.

</details>

Required check denied? Stop dependent work. Don’t try another route.

## 1. Check a plot after a bug fix

[Figure 3](README.md) combines samples A and B. You fixed the counting script.

> **You** · Check the run log. Did we remake Figure 3 after the fix?
> Leave files unchanged.

**Agent** · The plot still uses the old count. Only A has both counts.

<details>
<summary>Earlier in this chat</summary>

**You** · What ran after the fix?

**Agent** · `run.log` shows one test on sample A. No new plot.

</details>

## 2. Same chat · Check one sample

> **You** · Compare the old and new counts for A. Save the result and stop.

**Agent** · 42 before, 39 after. I linked `counts.csv` from `context/state.md`.

## 3. New chat · Same folder and branch

> **You** · Which samples did we check? Show me the evidence.

**Agent** · Only A appears in `counts.csv`. You decide about B.

## Optional review

Give a fresh chat the draft caption and comparison.

> **You** · Does `counts.csv` support “All samples checked”? Leave files unchanged.

<details>
<summary>See the review and correction</summary>

**Reviewer** · Only A is listed.

**You, original chat** · Correct the caption and verify it.

**Agent** · “Sample A changed from 42 to 39.” Both numbers match `counts.csv`.

**You** · Save that caption and close the review. Keep the plot on hold.

**Agent** · Review closed. Figure 3 stays on hold.

</details>

[Plan a review](chat-planning.md) · [Try the peak fit](tutorial/README.md) · [Find help](help.md)
