"""Run the three public profile exercises in isolated Chromium browser contexts."""
from html.parser import HTMLParser
from os import environ
from pathlib import Path
from urllib.parse import urlparse, urlunparse

from playwright.sync_api import expect, sync_playwright

ORIGIN = urlparse(environ.get("GHAYL_SITE_ORIGIN", "https://ghaylstack.github.io"))
if ORIGIN.hostname not in ("ghaylstack.github.io", "127.0.0.1", "localhost"):
    raise ValueError("Use the public site or a loopback preview")


class Examples(HTMLParser):
    def __init__(self, lang):
        super().__init__()
        filename = "README.ar.md" if lang == "ar" else "README.md"
        self.urls = {}
        self.feed((Path(__file__).resolve().parents[1] / "profile" / filename).read_text("utf8"))

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            url = urlparse(dict(attrs)["href"])
            if url.hostname == "ghaylstack.github.io":
                self.urls[url.path] = urlunparse(url._replace(netloc=ORIGIN.netloc, scheme=ORIGIN.scheme))


def check(browser, language, width):
    page = browser.new_page(viewport={"width":width, "height":850}, reduced_motion="reduce")
    links = Examples(language).urls
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))

    def visit(path):
        response = page.goto(links[path], wait_until="domcontentloaded")
        assert response.ok
        expect(page.locator("html")).to_have_attribute("lang", language)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")

    visit("/demo/")
    title = "Training 212" if language == "en" else "تدريب ٢١٢"
    page.locator('[data-action="new-ticket"]').first.click()
    page.locator("#ticket-title").fill(title)
    page.locator("#ticket-form button[type=submit]").click()
    search = page.locator("#ticket-search")
    search.fill(title)
    results = page.locator("#ticket-results")
    expect(results).to_contain_text(title)
    picker = page.locator("#ticket-filter")
    picker.select_option(index=picker.locator("option").count()-1)
    expect(results).not_to_contain_text(title)
    picker.select_option(index=0)
    expect(results).to_contain_text(title)

    visit(f"/ghayl-ai/{language}/demo/")
    proof = page.locator("#retention .walk-proof").first
    proof.locator("summary").press("Enter")
    expect(proof.locator("blockquote")).to_be_visible()
    expect(proof.locator("blockquote")).to_contain_text("closed" if language == "en" else "إغلاق")

    visit("/fleet-demo/")
    for _ in range(3):
        page.locator("#primary").click()
    page.locator("#meter").fill("12450")
    page.locator("#primary").click()
    expect(page.locator("#content")).to_contain_text("4.000")
    assert not errors, errors
    page.close()
    print(language, width, "ticket, citation and trip passed", flush=True)


if __name__ == "__main__":
    with sync_playwright() as driver:
        chromium = driver.chromium.launch(channel=environ.get("GHAYL_BROWSER_CHANNEL"))
        for lang in ("en", "ar"):
            for size in (360, 1280):
                check(chromium, lang, size)
        chromium.close()
