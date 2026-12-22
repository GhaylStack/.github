# Can your test spot a cut that lands one frame late?

Two edits can both last 13 seconds. One splits a scene at six seconds. The other splits it one frame later. A test that checks the running time alone accepts both.

## Try it in Ghayl Frames

1. Open the [Launch template](https://ghaylstack.github.io/frames/Ghayl-Frames.html?lang=en&template=launch) in a fresh browser window. You should see three scenes lasting 4, 5 and 4 seconds.
2. Click the restart button. With focus on that button, press **Shift + →** six times. Select **Split at nearest frame**. The middle scene becomes two pieces lasting 2 and 3 seconds.
3. Select **Undo**. Click restart and repeat the six steps. This time press **→** once more without Shift, then split. The editor still shows a 13-second project.

The editor [uses 30 frames per second](https://github.com/GhaylStack/ghayl-frames/blob/cc74a78929ccb6cc18f268521e5624d8981f5260/Ghayl-Frames.html#L549-L551). The [split handler](https://github.com/GhaylStack/ghayl-frames/blob/cc74a78929ccb6cc18f268521e5624d8981f5260/Ghayl-Frames.html#L2905-L2913) works in time relative to the start of the current scene. The first scene uses 120 frames, so the cut at frame 180 is 60 frames into the second scene. That leaves 90 of its original 150 frames.

| Playhead | First scene | Left piece | Right piece | Last scene | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 180 | 120 | **60** | **90** | 120 | 390 |
| 181 | 120 | **61** | **89** | 120 | 390 |

Both cuts are valid. The expected position determines which one should pass. Before you run the test, predict the two lengths at **179**, one frame to the left of the original mark.

## What we asked Codex to check

> Split at six seconds. Check both new lengths. Then undo and compare with the original.

We wrote down the expected frame counts first. Codex helped turn those checks into a test that drives the editor, saves the project and reads the resulting JSON. We ran it in English and Arabic and compared the saved project after each undo with the original. The script uses a new offline browser context for each run. It checks the saved timeline and undo behavior. Video encoding and image quality are separate tests.

## Reproduce it

Save [check_cut.py](./check_cut.py) and the [single-file editor used for this exercise](https://github.com/GhaylStack/ghayl-frames/blob/cc74a78929ccb6cc18f268521e5624d8981f5260/Ghayl-Frames.html) in the same folder. On GitHub use **Download raw file** for each. In a Python environment, install Playwright and Chromium once.

```sh
python -m pip install playwright
python -m playwright install chromium
python check_cut.py
python check_cut.py --lang ar
```

If you already have Chrome, you can skip the Chromium download and run `python check_cut.py --channel chrome`. Add `--show` to watch the browser. An optional first argument accepts a different path to the editor.

<details>
<summary><strong>Check the result for frame 179</strong></summary>

The pieces are **59** and **91** frames. The script checks all three positions, verifies the full array of scene lengths and confirms that undo restores the original project each time.

Try asking Codex to add a cut one frame before the end of the middle scene. Predict both lengths before changing the test. Keep the expected values independent of the editor code.
</details>

<details dir="rtl">
<summary><strong>جرّبها بالعربية</strong></summary>
<p dir="rtl">افتح <a href="https://ghaylstack.github.io/frames/Ghayl-Frames.html?lang=ar&amp;template=launch">قالب إطلاق منتج</a> في نافذة جديدة. مدّة المشاهد ٤ و٥ و٤ ثوانٍ. اضغط زر العودة للبداية، ثم اضغط <bdi dir="ltr">Shift + →</bdi> ست مرات. قسّم المشهد عند أقرب إطار. ستحصل على جزأين مدّتهما ثانيتان وثلاث ثوانٍ، أي ٦٠ و٩٠ إطارًا.</p>
<p dir="rtl">تراجع عن التقسيم وعُد للبداية. كرّر الخطوات، وأضف ضغطة واحدة على السهم الأيمن وحده قبل التقسيم. يتغيّر طول الجزأين إلى ٦١ و٨٩ إطارًا، وتبقى المدّة ١٣ ثانية. ماذا تتوقّع لو تحرّكت إطارًا واحدًا إلى يسار موضع الست ثواني؟</p>
<p dir="rtl">كتبنا مع <bdi>Codex</bdi> اختبارًا يقارن أطوال المشاهد بالقيم المتوقعة، ثم يقارن المشروع المحفوظ بعد التراجع بنسخته الأصلية. شغّل <code dir="ltr">python check_cut.py --lang ar</code> بعد تجهيز الملفين والمتصفّح بالخطوات أعلاه.</p>
</details>
