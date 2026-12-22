"""Measure real Ghayl Frames cuts through the editor's public controls."""

import argparse
import json
from math import isclose
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


FPS = 30
ORIGINAL = [120, 150, 120]
# Write the expected lengths down independently of the editor's implementation.
CASES = {
    180: (None, [120, 60, 90, 120]),
    181: ("ArrowRight", [120, 61, 89, 120]),
    179: ("ArrowLeft", [120, 59, 91, 120]),
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def save_project(page):
    """Read the file the editor would hand to its user."""
    with page.expect_download() as event:
        page.locator("#save").click()
    download = event.value
    require(download.suggested_filename.endswith(".json"), "Expected a JSON project")
    return json.loads(download.path().read_text(encoding="utf-8"))


def lengths(project):
    frames = []
    for scene in project["scenes"]:
        value = scene["seconds"] * FPS
        require(isclose(value, round(value), abs_tol=1e-6, rel_tol=0), f"Fractional frame {value}")
        frames.append(round(value))
    return frames


def run(page, editor, lang):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(editor.as_uri() + f"?lang={lang}&template=launch")
    scenes = page.locator("#timeline button")
    split = page.locator("#split")
    expect(scenes).to_have_count(3)
    original = save_project(page)
    require(lengths(original) == ORIGINAL, "Choose the unedited Launch template at 30 fps")
    print(f"Launch  {ORIGINAL}  |  {sum(ORIGINAL)} frames")

    for position, (key, expected) in CASES.items():
        page.locator("#restart").click()
        expect(split).to_be_disabled()
        for _ in range(6):
            page.keyboard.press("Shift+ArrowRight")
        if key:
            page.keyboard.press(key)
        actual_position = float(page.locator("#scrub").input_value()) * FPS
        require(isclose(actual_position, position, abs_tol=1e-3, rel_tol=0),
                f"Playhead at {actual_position}, expected {position}")
        expect(split).to_be_enabled()
        split.click()
        expect(scenes).to_have_count(4)
        result = save_project(page)
        actual = lengths(result)
        require(sum(actual) == 390, f"Duration changed at {position}: {actual}")
        require(actual == expected, f"Cut at {position}: got {actual}, expected {expected}")
        print(f"Cut {position} {actual}  |  {sum(actual)} frames  PASS")

        page.locator("#undo").click()
        expect(scenes).to_have_count(3)
        require(save_project(page) == original, f"Undo changed the project at {position}")
        print("Undo    Original project restored          PASS")

    require(not errors, f"Editor errors: {errors}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("editor", type=Path, nargs="?", default=Path("Ghayl-Frames.html"))
    parser.add_argument("--channel", choices=["chrome", "msedge"], help="Use an installed browser")
    parser.add_argument("--lang", choices=["ar", "en"], default="en")
    parser.add_argument("--show", action="store_true", help="Watch the test in a fresh browser")
    args = parser.parse_args()
    editor = args.editor.resolve(strict=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel, headless=not args.show)
        try:
            context = browser.new_context(accept_downloads=True, offline=True,
                                          viewport={"width": 1440, "height": 960})
            try:
                run(context.new_page(), editor, args.lang)
            finally:
                context.close()
        finally:
            browser.close()


if __name__ == "__main__":
    main()
