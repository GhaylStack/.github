# Six tests pass. Who works on a day off?

[Open the exercise](https://ghaylstack.github.io/learn/calendar/) · [العربية](README.ar.md) · [View the original example](https://ghaylstack.github.io/ghayl-projects/index.en.html#example)

A small **Learn Codex** workshop by GhaylStack. Play with the schedule, ask Codex for a failing test and decide whether the proposed patch is safe to keep.

We deliberately changed one comparison in this exercise. The [original Ghayl Projects example](https://github.com/GhaylStack/ghayl-projects/blob/6212af3c40330050e81af7f7fded03419ffb89fe/site/example.js) already handles the day off correctly. This lesson uses a fixed schedule and fictional data. It tests the calendar rule in the exercise only.

## Try the problem in a browser

1. Open the exercise. Keep **+1 day** selected and **Make day 5 a day off** checked.
2. Read the handover date. Look for a task inside the striped column.
3. Choose **Count working days**. Compare Design and Handover with the exercise.
4. Run **Handover only**, then **Every task**. Both checks always test the exercise, even when the chart displays the independent count.

Try **Baseline** and **+3 days**. The task that hits the day off changes. Use Home and End to jump to the first or last delay, or use the arrow keys to move between them. Switch to Arabic to test the reversed arrow direction.

## Reproduce it locally

Use a new folder for the exercise. You can download this repository, extract it and open `labs/calendar-review`. For a small Git checkout, run these commands from a directory you control.

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/GhaylStack/.github.git ghayl-review-lab
cd ghayl-review-lab
git sparse-checkout set labs/calendar-review
cd labs/calendar-review
```

Open `index.html` directly in a browser. For the command line, use a supported Node.js release. We tested this copy with Node.js 26.15.0. No package installation, account, server or API key is needed to run the checks.

```sh
node check.cjs finish
node check.cjs design
node check.cjs all
```

| Check | Starter | Corrected copy |
| --- | --- | --- |
| Final date | 6 of 6 | 6 of 6 |
| Design on a one-day delay with day five off | 0 of 1 | 1 of 1 |
| Four tasks across six scenarios | 21 of 24 | 24 of 24 |

A failed check returns exit code 1. A passing check returns 0. The starter intentionally fails the last two commands. The full schedule uses seven working days because the first three tasks take two days each and the handover takes one.

## Twelve prompts for a review with Codex

Open the exercise folder in Codex. Send one prompt at a time and check the result before continuing. A reader can also complete the whole exercise without an assistant.

| Step | Try this prompt | Evidence to check |
| --- | --- | --- |
| 01 | Read schedule.js, reference.js and check.cjs. Describe their roles. Leave the files unchanged. | A schedule, a second way to count days and a test runner. |
| 02 | Run the finish check. Tell me precisely which outputs it compares. | Six handovers. No intermediate dates. |
| 03 | Reproduce a one-day delay with day five off. List the days for each task. | Design contains day 5. Handover is day 9. |
| 04 | Change only the day-off setting. Which rows move? | Compare the two lists by task name. |
| 05 | Count seven working days from day two, skipping the holiday. Use a list. | 2, 3, 4, 6, 7, 8, 9. |
| 06 | Run the focused Design check. Report expected and actual values and the exit code. | Expected 4 and 6. Actual 4 and 5. Exit code 1. |
| 07 | Trace each zero-based slot used by Design. Which one falls on the holiday? | Slots 3 and 4. Slot 4 is the fifth day. |
| 08 | Compare the three delays with the holiday turned on. Find the first broken task for each. | Review, Design, Survey. |
| 09 | Show a minimal patch to schedule.js. Keep the test runner and the counting method unchanged. Wait for review. | The change must include slot 4 and keep slot 3 unchanged. |
| 10 | Apply the reviewed change in the exercise only. Run all three commands. | 6 of 6, 1 of 1 and 24 of 24. |
| 11 | In disposable copies, try starting the skip one slot earlier and one slot later. Compare finish with all. | Both alternatives pass the handover check and fail three task rows. |
| 12 | Summarize the defect, evidence, patch and untested cases. Show the file diff. | Only the intended exercise file changed. Multiple holidays and real dates remain outside this model. |

The **design** check is already included so every viewer can reproduce the recording. For a test-writing challenge, ask Codex to put a new test in a separate file. Check the Survey row with a three-day delay and day five off. The correct pair is 4 and 6. Confirm that the new test fails in a fresh starter copy and passes after the repair.

<details>
<summary>Compare your answer</summary>

The first slot is zero. The comparison must include slot four when day five is closed.

```diff
-    const skip = dayOff && slot > 4;
+    const skip = dayOff && slot >= 4;
```

Save the local file and reload the local page. Check the Design row, then switch between the two methods. Both now show days 4 and 6. Handover stays on day 9.

</details>

## Files and credits

- [schedule.js](schedule.js) contains the training copy you can edit.
- [reference.js](reference.js) builds a list of working days independently.
- [check.cjs](check.cjs) compares the two methods and includes a single fixed expectation.
- [index.html](index.html), [board.js](board.js) and [board.css](board.css) provide the bilingual interface.
- The code and mark include the [project license](LICENSE). Font licenses are included in [fonts](fonts).

