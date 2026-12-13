"""Static site structure: pages exist, have titles, internal links resolve.

Run: python3 -m unittest discover -s tests -v
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "privacy.html", "terms.html"]


class TestSite(unittest.TestCase):
    def test_pages_exist_with_title(self):
        for page in PAGES:
            with self.subTest(page=page):
                text = (ROOT / page).read_text()
                self.assertRegex(text.lower(), r"<title>.+</title>")

    def test_internal_links_resolve(self):
        for page in PAGES:
            text = (ROOT / page).read_text()
            for href in re.findall(r'href="([^"#]+)"', text):
                if href.startswith(("http://", "https://", "mailto:")):
                    continue
                with self.subTest(page=page, href=href):
                    self.assertTrue((ROOT / href).exists(), f"broken link {href}")


if __name__ == "__main__":
    unittest.main()
