# Learn Codex with GhaylStack

Four small exercises for writing a task, reviewing a change, keeping project instructions and testing a bilingual interface. Each one starts with a question you can answer by running code. All examples use synthetic data.

[العربية](README.ar.md) · [GhaylStack on YouTube](https://www.youtube.com/@GhaylStack) · [Browse the apps](https://ghaylstack.github.io/products/en/)

For the first three exercises, use a current [Node.js](https://nodejs.org/en/download) release. No package installation is needed. Run the reference commands from this folder. Keep your own solutions in a separate practice folder so you can compare the results. The prompts work independently of any particular editor. Open the practice folder in Codex to try them.

| Lesson | Reference command | What to check |
| --- | --- | --- |
| 01 · Define a task | `node check.mjs` | Only 524 skips review |
| 02 · Review a change | `node review-change.mjs` | Two incomplete tests pass even when the proposal is wrong |
| 03 · Reuse instructions | `node studio/check-preview.mjs` | The note is visible once across six combinations |
| 04 · Test a browser | `python check_browser.py example.js` | Opposite keys reach the same tags in both languages |

## 01 · Give Codex a task you can verify

[Try Ghayl Flow](https://ghaylstack.github.io/ghayl-flow/index.en.html#example) · [Start with review.mjs](review.mjs) · [Reference test](check.mjs)

The Ghayl Flow example has an inclusive minimum. This simplified exercise takes two whole numbers in the same unit. Copy just `review.mjs` into a fresh folder. Try this prompt.

> Read review.mjs. Create only check.mjs using built-in Node.js modules. At a minimum of 525, check 524, 525 and 526. Use the fixed answers skip, review and review. Keep review.mjs unchanged. Print each expected and actual answer. Exit with a nonzero status on any mismatch. Run node check.mjs and report the results.

Compare the result with [check.mjs](check.mjs). In the reference folder, run `node experiment.mjs`. It tries a strict comparison in a temporary copy. Only 525 should fail that middle run. The three totals are 3/3, 2/3 and 3/3. The outer command succeeds only when the expected failure is detected and the original rule passes again.

**Try it.** Set a minimum of 600 in your copy. Write your three expectations before changing the comparison.

## 02 · Review a change before editing

[Try Ghayl Docs](https://ghaylstack.github.io/ghayl-docs/index.en.html#example) · [Original function](closure.mjs) · [Proposal and checks](review-change.mjs)

In the correspondence demo, stage 1 is the reply. Stage 2 checks closure. The function `proposed` is an intentionally incomplete teaching example. There is no change to the application or a real register.

> Review ready in closure.mjs and proposed in review-change.mjs without editing either file. Find a single input where the results differ. Explain the consequence, identify the missing test and run node review-change.mjs to verify the finding.

For stage 2 with a pending acknowledgment, the proposed change permits closure too soon. The first two tests omit that input. The extended set catches it. Expect 2/2, 3/4 and 4/4. A successful exit here means that the runner observed exactly the planned failure in the proposal.

**Try it.** Keep a positive test for a request that really should close. Which two values do you need?

## 03 · Put repeated instructions in AGENTS.md

[Try Ghayl Studio](https://ghaylstack.github.io/ghayl-studio/index.en.html#example) · [Project instructions](https://developers.openai.com/codex/guides/agents-md/) · [Six reference cases](studio/check-preview.mjs)

1. Copy [preview.mjs](studio/preview.mjs) and [AGENTS.example.md](studio/AGENTS.example.md) into a new empty folder.
2. In that practice copy, rename `AGENTS.example.md` to `AGENTS.md`. Read the instructions before using them. The example stays inactive in this repository.
3. Start a fresh Codex session in the practice folder. Ask which project instructions apply and where they came from. Check the answer against your copy.
4. Try this task.

> Create check-preview.mjs to test Good, Damaged and Unassigned in both the form and the reader view. Only a damaged item in the form should show a note. Verify every combination.

Run `node check-preview.mjs` from the practice folder. Compare the changed files as well as the six outputs. The source function should still match the original.

**Try it.** Add an example for a fourth choice in your test. Decide which part of the request you would keep in project instructions.

## 04 · Test an interface in English and Arabic

[English demo](https://ghaylstack.github.io/ghayl-assets/index.en.html#example) · [العرض العربي](https://ghaylstack.github.io/ghayl-assets/#example) · [Browser test](check_browser.py) · [Pinned demo source](https://github.com/GhaylStack/ghayl-assets/blob/6710052be133821241f64904d6ec9c2c31ea0a69/site/example.js)

Save the linked demo source as the raw JavaScript file `example.js` beside `check_browser.py`. Use the linked revision. The case checks the source file before running it on a small offline page. It exercises the public demo’s filter, keyboard, scan and reset controls. The rest of the website and the application server are outside this test.

Use Python 3.10 or newer in a fresh virtual environment. The first two commands install [Playwright and Chromium](https://playwright.dev/python/docs/intro). The test itself can run offline.

```sh
python -m pip install playwright
python -m playwright install chromium
python check_browser.py example.js
```

If Chrome is already installed, skip the Chromium installation and run `python check_browser.py example.js --chrome` instead.

> Review the example keyboard test. Start on Unscanned and move to Wrong site in each language. Which arrow reaches that filter in each language? Check focus, pressed state and both asset IDs. Return to the initial filter, scan A-03 and reset. Explain which assertions would detect a stale result.

In English, Right advances to the third filter. In Arabic, Left advances. Both results name A-04 and A-11. Reset should clear the checkbox and restore the original result text.

**Try it.** Add tests for Home and End. Check both focus and selection in each language.

## Keep learning

[Codex best practices](https://developers.openai.com/codex/learn/best-practices/) · [Check an editor cut and Undo](../frames-cut/) · [Try the original approval boundary](../flow-threshold/)

These are independent GhaylStack exercises. The small rules isolate behavior from public examples, and the checks do not certify a production deployment.


