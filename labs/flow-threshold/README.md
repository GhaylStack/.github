# Ghayl Flow · Which purchase needs a second review?

A manager checks every purchase in this example. Finance joins when the amount **reaches** the threshold. A test just below the threshold and one above it can both pass while the purchase right on the line goes to the wrong reviewer.

## Try it in the browser

1. Open the [Ghayl Flow example](https://ghaylstack.github.io/ghayl-flow/index.en.html#example). Set **Finance threshold** to **500**.
2. Switch between **450**, **500** and **750**. Watch the path from Manager to Finance.
3. Keep the **500** purchase selected. Move the threshold to **525**, then back to **500**. The purchase stays the same while the review path changes.

## What Codex did

We used Codex to write a small test for the [comparison in the demo](https://github.com/GhaylStack/ghayl-flow/blob/1900e7cd43e5c3e924bd3157cdb19c07e2af5b53/site/example.js#L22-L26). We checked the rule against the source and ran the same three cases before and after a one-character change. The expected answers stay fixed.

## Run the test

Save [threshold.mjs](./threshold.mjs) to a folder and run this command there with [Node.js](https://nodejs.org/en/download). It uses built-in modules and runs offline.

```sh
node threshold.mjs
```

The script keeps the demo’s `>=` rule intact and tries `>` in a separate function. Both operators agree on two of the three purchases.

| Purchase | Original rule `>= 500` | Experiment `> 500` |
| ---: | --- | --- |
| 450 | Skip Finance | Skip Finance |
| **500** | **Review** | **Skip Finance** |
| 750 | Review | Review |

Expect **3/3**, **2/3**, then **3/3**. The middle run shows one intentional failure. The script checks that **500** is the only failing case and exits successfully when all three runs match those expectations.

## Extend it with Codex

Open the folder in Codex and try this prompt.

> In a separate test file, turn the comparison into a function that accepts an amount and a threshold. Set the threshold to 525. Test 524, 525 and 526 with fixed expected results. Run the tests, change only the comparison to a strict greater-than check, and show which test catches the change. Leave the original file untouched.

Before reading the output, predict which purchase changes route. In the diff, check that the expected results stayed fixed. If the test derives its answer from the same comparison as the implementation, the two can be wrong together.

This exercise checks one browser example. The application has [separate .NET routing tests](https://github.com/GhaylStack/ghayl-flow/blob/1900e7cd43e5c3e924bd3157cdb19c07e2af5b53/src/Tests/Workflows.Tests/FlowRoutingTests.cs#L19-L35) for currency, reviewer order and other conditions.

<details dir="rtl">
<summary><strong>التجربة بالعربية</strong></summary>

<p dir="rtl">في <a href="https://ghaylstack.github.io/ghayl-flow/#example">مثال غَيْل فلو</a> يراجع المدير كل طلب. متى تنضمّ المالية؟ اضبط حدّ المراجعة على ٥٠٠ وجرّب الطلبات الثلاثة. اختر طلب ٥٠٠ وارفع الحدّ إلى ٥٢٥ ثم أعِده إلى ٥٠٠. راقب كيف يتغيّر المسار مع ثبات مبلغ الطلب.</p>

<p dir="rtl">استخدمنا <bdi>Codex</bdi> لكتابة اختبار صغير، ثم طابقنا الشرط مع كود المثال وثبّتنا النتائج المتوقعة. احفظ <a href="./threshold.mjs">ملف التجربة</a> وشغّل <code dir="ltr">node threshold.mjs</code> من المجلد نفسه. تنجح الحالات الثلاث مع الشرط الأصلي. عند حذف علامة المساواة في نسخة تجريبية، يفشل اختبار طلب ٥٠٠ وحده. وعند إعادتها تنجح الاختبارات الثلاثة.</p>

<p dir="rtl">جرّب مع <bdi>Codex</bdi> حدًّا جديدًا قدره ٥٢٥ وقيمًا تساوي ٥٢٤ و٥٢٥ و٥٢٦. حدّد النتيجة المتوقعة لكل قيمة قبل تغيير الشرط وتأكد أن الاختبار يكشف الخطأ عند المساواة. تقتصر التجربة على مثال المتصفّح، وللتطبيق اختبارات منفصلة.</p>
</details>
