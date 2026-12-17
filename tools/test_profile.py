"""Run from the profile repository with python -m unittest discover -s tools."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase
from urllib.parse import urlparse, parse_qs
import xml.etree.ElementTree as ET
import re

ROOT = Path(__file__).resolve().parents[1] / "profile"
PREVIEWS = ("flow", "docs", "studio", "assets", "geo", "projects", "insight", "shield")
ORG = "https://github.com/GhaylStack/"
SITE = "https://ghaylstack.github.io/"


class Profile(HTMLParser):
    def __init__(self, language):
        super().__init__()
        self.destinations = Counter()
        self.local_assets = set()
        self.directory = []
        self.in_directory = False
        self.details = 0
        self.site_links = Counter()
        self.unnamed_images = []
        self.language = language
        filename = "README.ar.md" if language == "ar" else "README.md"
        self.feed((ROOT / filename).read_text(encoding="utf-8"))

    def handle_endtag(self, tag):
        if tag == "tbody":
            self.in_directory = False
        if tag == "details":
            self.details -= 1

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "details":
            self.details += 1
        if tag == "tbody":
            if self.details:
                raise AssertionError("Product directory hidden in a disclosure")
            self.in_directory = True
        if self.in_directory and tag == "tr":
            self.directory.append([])
        if tag in {"img", "source"}:
            if tag == "img" and "alt" not in values:
                self.unnamed_images.append(values["src"])
            url = values.get("src", values.get("srcset", ""))
            if not urlparse(url).scheme:
                self.local_assets.add(url)
        if tag != "a":
            return
        if self.in_directory:
            self.directory[-1].append(values["href"])
        dest = urlparse(values["href"])
        if dest.hostname != "ghaylstack.github.io":
            return
        path = dest.path
        params = parse_qs(dest.query)
        if params.get("lang", [self.language]) != [self.language]:
            raise AssertionError(f"Wrong demo language: {dest.path}")
        if path.endswith("/index.en.html"):
            if self.language != "en":
                raise AssertionError("Expected an Arabic tour")
            path = path.removesuffix("index.en.html")
        self.site_links[(re.sub("/(ar|en)/", "/", path), tuple(params.get("app", [])), dest.fragment)] += 1
        if "/docs/" in path or path.startswith(("/launch/", "/library/")):
            if f"/{self.language}/" not in path:
                raise AssertionError(f"Wrong guide language: {path}")
            self.destinations[re.sub("/(ar|en)/", "/", path)] += 1


class ProfileTest(TestCase):
    def test_guide_parity(self):
        english = Profile("en")
        arabic = Profile("ar")
        self.assertEqual(english.destinations, arabic.destinations)
        self.assertEqual(english.site_links, arabic.site_links)
        self.assertIn(("/demo/", (), "tickets"), english.site_links)
        self.assertIn(("/ghayl-ai/demo/", (), "retention"), english.site_links)
        self.assertIn("/library/", english.destinations)
        for path in ("/launch/", "/docs/workflows/", "/ghayl-ai/docs/knowledge/",
                     "/ghayl-fleet/docs/maintenance/"):
            self.assertIn(path, english.destinations)

    def test_product_directory(self):
        for language in ("ar", "en"):
            profile = Profile(language)
            rows = profile.directory
            self.assertEqual(len(rows), 13)
            self.assertTrue(all(len(row) == 3 for row in rows))
            suffix = "/blob/main/README.ar.md" if language == "ar" else ""
            self.assertEqual([row[0] for row in rows[:3]], [
                ORG + slug + suffix for slug in ("ghaylstack", "ghayl-ai", "ghayl-fleet")
            ])
            self.assertEqual([row[1] for row in rows[:3]], [
                SITE + f"demo/?lang={language}#tickets",
                SITE + f"ghayl-ai/{language}/demo/#retention",
                SITE + f"fleet-demo/?lang={language}",
            ])
            self.assertEqual([row[2] for row in rows[:3]], [
                ORG + "ghaylstack/releases/download/v1.1.0/ghaylstack-1.1.0-source.zip",
                ORG + "ghayl-ai/releases/download/v1.0.0/ghayl-ai-1.0.0.tar.gz",
                ORG + "ghayl-fleet/releases/download/v1.1.0/ghayl-fleet-v1.1.0.zip",
            ])
            for key, row in zip(PREVIEWS, rows[3:11], strict=True):
                repo = f"ghayl-{key}/"
                source = "tree/main" if language == "en" else "blob/main/README.ar.md"
                self.assertEqual(row, [
                    ORG + repo + source,
                    SITE + repo + ("index.en.html" if language == "en" else ""),
                    ORG + repo + "archive/refs/tags/v1.0.0.zip",
                ])
                self.assertIn("/" + repo + "docs/", profile.destinations)

            self.assertEqual(rows[11], [
                ORG + "ghayl-pilot" + suffix,
                SITE + f"ghayl-pilot/demo.html?lang={language}",
                ORG + "ghayl-pilot/releases/download/v1.1.0/ghayl-pilot-1.1.0-source.zip",
            ])
            site_repo = ORG + "GhaylStack.github.io/"
            self.assertEqual(rows[12], [
                site_repo + ("tree/main/frames" if language == "en" else "blob/main/frames/README.ar.md"),
                SITE + f"frames/Ghayl-Frames.html?lang={language}&template=tutorial",
                site_repo + "releases/download/frames-v1.0.0/Ghayl-Frames-1.0.0.zip",
            ])

    def test_directory_artwork(self):
        for key in ("wadi", "frames", *PREVIEWS):
            path = f"media/{key}.svg"
            for language in ("en", "ar"):
                self.assertIn(path, Profile(language).local_assets)
            svg = ET.parse(ROOT / path).getroot()
            self.assertTrue(svg.findtext("{*}title"))
            self.assertIsNone(svg.find(".//{*}script"))
            self.assertIsNone(svg.find(".//{*}image"))

    def test_artwork(self):
        for language in ("en", "ar"):
            profile = Profile(language)
            self.assertFalse(profile.unnamed_images)
            self.assertTrue(profile.local_assets)
            for name in profile.local_assets:
                self.assertTrue((ROOT / name).is_file(), name)

    def test_demo_tiles(self):
        for product in ("stack", "ai", "fleet"):
            path = f"media/demo-{product}.svg"
            for locale in ("en", "ar"):
                self.assertIn(path, Profile(locale).local_assets)
            svg = ET.parse(ROOT / path).getroot()
            self.assertEqual(svg.get("viewBox"), "0 0 360 204")
            self.assertTrue(svg.findtext("{*}title"))
            self.assertIsNone(svg.find(".//{*}script"))
