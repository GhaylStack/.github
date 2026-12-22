"""Exercise the keyboard logic from the public Ghayl Assets demo, offline."""

import argparse
import hashlib
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

# https://github.com/GhaylStack/ghayl-assets/blob/6710052be133821241f64904d6ec9c2c31ea0a69/site/example.js
SOURCE = "ae42ca13b8a4637a46a8109ae5ad81845b80912e534736ca879104f8dea6a82e"
MARKUP = """
<!doctype html>
<html lang="{lang}" dir="{direction}">
<meta charset="utf-8">
<title>Stocktake keyboard check</title>
<figure class="lab" hidden>
<div class="lab-view" aria-hidden="true"></div>
<div class="switch" role="group"></div>
<output class="readout" aria-live="polite"></output>
</figure>
</html>
"""


def verify(page, script, language):
    arabic = language == "ar"
    direction = "rtl" if arabic else "ltr"
    forward = "ArrowLeft" if arabic else "ArrowRight"
    back = "ArrowRight" if arabic else "ArrowLeft"
    page.set_content(MARKUP.format(lang=language, direction=direction))
    page.add_script_tag(content=script)
    buttons = page.locator(".switch button")
    expect(buttons).to_have_count(3)
    unscanned = buttons.nth(1)
    wrong_site = buttons.nth(2)
    result = page.locator(".readout")
    original = result.inner_text()
    expect(unscanned).to_have_attribute("aria-pressed", "true")
    unscanned.press(forward)
    expect(wrong_site).to_be_focused()
    expect(wrong_site).to_have_attribute("aria-pressed", "true")
    expect(unscanned).to_have_attribute("aria-pressed", "false")
    expect(result).to_contain_text("A-04")
    expect(result).to_contain_text("A-11")
    print(language, forward, "A-04 + A-11")
    wrong_site.press(back)
    expect(unscanned).to_be_focused()
    expect(unscanned).to_have_attribute("aria-pressed", "true")
    expect(wrong_site).to_have_attribute("aria-pressed", "false")
    expect(result).to_contain_text("A-03")
    page.locator("#lab-input").check()
    expect(result).to_contain_text("A-06")
    expect(result).to_contain_text("A-09")
    expect(result).to_contain_text("تطابق A-03" if arabic else "A-03 matched")
    print(language, back, "scan A-03")
    page.locator(".restart").click()
    expect(page.locator("#lab-input")).not_to_be_checked()
    expect(unscanned).to_have_attribute("aria-pressed", "true")
    expect(result).to_have_text(original)
    print(language, "reset passed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("demo", type=Path, help="The pinned site/example.js file")
    ap.add_argument("--chrome", action="store_true", help="Use local Google Chrome")
    options = ap.parse_args()
    script = options.demo.read_text(encoding="utf-8-sig")
    if hashlib.sha256(script.encode("utf-8")).hexdigest() != SOURCE:
        raise SystemExit("Use the exact example.js revision linked in the guide.")
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome" if options.chrome else None)
        try:
            for lang in ("en", "ar"):
                context = browser.new_context(offline=True, service_workers="block")
                try:
                    verify(context.new_page(), script, lang)
                finally:
                    context.close()
        finally:
            browser.close()


if __name__ == "__main__":
    main()

