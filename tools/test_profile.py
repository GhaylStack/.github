"""Run from the profile repository with python -m unittest discover -s tools."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase
from urllib.parse import urlparse
import re

ROOT = Path(__file__).resolve().parents[1] / "profile"


class Profile(HTMLParser):
    def __init__(self, language):
        super().__init__()
        self.destinations = Counter()
        self.local_assets = set()
        self.unnamed_images = []
        self.language = language
        filename = "README.ar.md" if language == "ar" else "README.md"
        self.feed((ROOT / filename).read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in {"img", "source"}:
            if tag == "img" and "alt" not in values:
                self.unnamed_images.append(values["src"])
            url = values.get("src", values.get("srcset", ""))
            if not urlparse(url).scheme:
                self.local_assets.add(url)
        if tag != "a":
            return
        dest = urlparse(values["href"])
        if dest.hostname != "ghaylstack.github.io":
            return
        path = dest.path
        if "/docs/" in path or path.startswith("/launch/"):
            if f"/{self.language}/" not in path:
                raise AssertionError(f"Wrong guide language: {path}")
            self.destinations[re.sub("/(ar|en)/", "/", path)] += 1


class ProfileTest(TestCase):
    def test_guide_parity(self):
        english = Profile("en")
        arabic = Profile("ar")
        self.assertEqual(english.destinations, arabic.destinations)
        for path in ("/launch/", "/docs/workflows/", "/ghayl-ai/docs/knowledge/",
                     "/ghayl-fleet/docs/maintenance/"):
            self.assertIn(path, english.destinations)

    def test_artwork(self):
        for language in ("en", "ar"):
            profile = Profile(language)
            self.assertFalse(profile.unnamed_images)
            self.assertTrue(profile.local_assets)
            for name in profile.local_assets:
                self.assertTrue((ROOT / name).is_file(), name)
