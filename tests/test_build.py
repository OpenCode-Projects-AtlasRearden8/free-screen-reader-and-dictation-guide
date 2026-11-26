from __future__ import annotations

import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("build_site", ROOT / "tools" / "build_site.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Could not load tools/build_site.py")
build_site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_site)


class SiteBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.site = Path(cls.temp_dir.name) / "site"
        build_site.build(
            docs_dir=ROOT / "docs",
            site_dir=cls.site,
            assets_dir=ROOT / "assets",
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temp_dir.cleanup()

    def read(self, name: str) -> str:
        return (self.site / name).read_text(encoding="utf-8")

    def test_expected_pages_exist(self) -> None:
        expected = {f"{doc['slug']}.html" for doc in build_site.DOCS}
        expected.update({"index.html", "404.html"})
        actual = {path.name for path in self.site.glob("*.html")}
        self.assertEqual(expected, actual)
        self.assertEqual(len(actual), 16)

    def test_assets_are_copied(self) -> None:
        self.assertTrue((self.site / "assets" / "style.css").is_file())
        self.assertTrue((self.site / "assets" / "app.js").is_file())
        self.assertIn("prefers-color-scheme", self.read("assets/style.css"))
        self.assertIn("task-check", self.read("assets/app.js"))

    def test_index_has_every_chapter(self) -> None:
        index = self.read("index.html")
        self.assertIn("Your device already has tools", index)
        self.assertEqual(index.count('class="chapter-link"'), len(build_site.DOCS))
        self.assertIn('href="00-start-here.html"', index)
        self.assertIn('href="13-glossary.html"', index)

    def test_markdown_links_are_rewritten(self) -> None:
        for path in self.site.glob("*.html"):
            content = path.read_text(encoding="utf-8")
            self.assertNotIn('.md"', content, path.name)
            self.assertNotIn(".md#", content, path.name)
        start = self.read("00-start-here.html")
        self.assertIn('href="11-privacy-and-safety.html"', start)

    def test_skip_link_and_main_landmark(self) -> None:
        for path in self.site.glob("*.html"):
            content = path.read_text(encoding="utf-8")
            self.assertIn('class="skip-link" href="#main"', content, path.name)
            self.assertIn('<main id="main"', content, path.name)

    def test_each_chapter_has_one_current_link(self) -> None:
        for doc in build_site.DOCS:
            content = self.read(f"{doc['slug']}.html")
            self.assertEqual(content.count('aria-current="page"'), 1, doc["slug"])
            self.assertIn(f'href="{doc["slug"]}.html" aria-current="page"', content)

    def test_tables_and_code_render(self) -> None:
        windows = self.read("02-windows.html")
        self.assertIn("<table>", windows)
        self.assertIn('<th scope="col"', windows)
        self.assertIn('<div class="table-wrap"', windows)
        linux = self.read("04-linux.html")
        self.assertIn("<pre><code", linux)
        self.assertIn("language-bash", linux)

    def test_nested_list_renders_inside_parent_item(self) -> None:
        ios = self.read("05-ios.html")
        self.assertIn("Choose what to caption in the Live Captions window:", ios)
        self.assertRegex(
            ios,
            r"Choose what to caption in the Live Captions window:\s*<ul>",
        )
        self.assertRegex(
            ios,
            r"<li><strong>Microphone</strong> for nearby speech\.\s*</li>\s*"
            r"<li><strong>iPhone Audio</strong>",
        )
        self.assertRegex(ios, r"</ul>\s*</li>\s*</ol>")

    def test_checklists_have_unique_storage_keys(self) -> None:
        checklists = self.read("09-setup-checklists.html")
        ids = re.findall(r'id="([^"]*-task-\d+)"', checklists)
        keys = re.findall(r'data-key="([^"]*-task-\d+)"', checklists)
        self.assertGreater(len(ids), 30)
        self.assertEqual(ids, keys)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(value.startswith("09-setup-checklists-task-") for value in ids))

    def test_official_links_are_clickable(self) -> None:
        links = self.read("12-official-links.html")
        self.assertIn('href="https://support.microsoft.com/en-us/accessibility/windows/narrator/complete-guide-to-narrator"', links)
        self.assertIn('href="https://support.apple.com/guide/voiceover/welcome/mac"', links)
        self.assertIn('href="https://support.google.com/accessibility/android/answer/6006564?hl=en"', links)
        self.assertIn('href="https://help.gnome.org/orca/"', links)
        self.assertGreaterEqual(links.count('<a href="https://'), 35)

    def test_footer_credit_and_license(self) -> None:
        index = self.read("index.html")
        self.assertIn("Created by Asdale Dynamics, LLC.", index)
        self.assertIn("Licensed under the MIT License.", index)

    def test_404_page(self) -> None:
        page = self.read("404.html")
        self.assertIn("That page is not here.", page)
        self.assertIn('href="index.html"', page)

    def test_no_external_scripts_or_styles(self) -> None:
        for path in self.site.glob("*.html"):
            content = path.read_text(encoding="utf-8")
            self.assertIn('<script src="assets/app.js" defer></script>', content)
            self.assertNotRegex(content, r'<script[^>]+src="https?://')
            self.assertNotRegex(content, r'<link[^>]+href="https?://[^"]+\.css')

    def test_heading_ids_are_unique(self) -> None:
        for path in self.site.glob("*.html"):
            content = path.read_text(encoding="utf-8")
            ids = re.findall(r'\sid="([^"]+)"', content)
            self.assertEqual(len(ids), len(set(ids)), path.name)


if __name__ == "__main__":
    unittest.main()
