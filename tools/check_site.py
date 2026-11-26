#!/usr/bin/env python3
"""Check the generated static site for broken local links and basic accessibility."""

from __future__ import annotations

import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build_site import DOCS

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[str] = []
        self.assets: list[str] = []
        self.images: list[tuple[str, str | None]] = []
        self.headings: list[str] = []
        self.controls: list[str] = []
        self.lang: str | None = None
        self.has_main = False
        self.main_id: str | None = None
        self.has_viewport = False
        self.has_skip_link = False
        self.current_aria = 0
        self._in_title = False
        self._title_parts: list[str] = []

    @property
    def title(self) -> str:
        return " ".join(self._title_parts).strip()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value for key, value in attrs}
        if tag == "html":
            self.lang = values.get("lang")
        if "id" in values and values["id"]:
            self.ids.append(values["id"])
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])
            if values["href"] == "#main":
                self.has_skip_link = True
            if values.get("aria-current") == "page":
                self.current_aria += 1
        if tag in {"link", "script", "source"}:
            if values.get("href"):
                self.assets.append(values["href"])
            if values.get("src"):
                self.assets.append(values["src"])
        if tag == "img":
            self.images.append((values.get("src") or "", values.get("alt")))
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append(tag)
        if tag == "main":
            self.has_main = True
            self.main_id = values.get("id")
        if tag == "meta" and values.get("name") == "viewport":
            self.has_viewport = True
        if values.get("aria-controls"):
            self.controls.append(values["aria-controls"])
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_parts.append(data)


def parse_page(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def check_local_reference(
    *,
    page: Path,
    reference: str,
    site_dir: Path,
    page_ids: set[str],
    id_cache: dict[Path, set[str]],
    errors: list[str],
) -> None:
    reference = reference.strip()
    if not reference:
        return
    parts = urlsplit(reference)
    if parts.scheme in {"http", "https", "mailto", "tel", "data", "javascript"}:
        return
    if reference.startswith("//"):
        return

    path = unquote(parts.path)
    fragment = unquote(parts.fragment)
    if ".md" in path:
        errors.append(f"{page.name}: Markdown link was not rewritten: {reference}")
        return

    if path:
        target = (page.parent / path).resolve()
        try:
            target.relative_to(site_dir.resolve())
        except ValueError:
            errors.append(f"{page.name}: link escapes site directory: {reference}")
            return
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            errors.append(f"{page.name}: missing local target: {reference}")
            return
        if fragment and target.suffix == ".html":
            if target not in id_cache:
                id_cache[target] = set(parse_page(target).ids)
            if fragment not in id_cache[target]:
                errors.append(f"{page.name}: missing anchor #{fragment} in {target.name}")
    elif fragment and fragment not in page_ids:
        errors.append(f"{page.name}: missing anchor #{fragment} on the same page")


def main() -> int:
    if not SITE_DIR.exists():
        print("site/ does not exist. Run python3 tools/build_site.py first.", file=sys.stderr)
        return 1

    pages = sorted(SITE_DIR.glob("*.html"))
    errors: list[str] = []
    warnings: list[str] = []
    parsed: dict[Path, PageParser] = {}
    id_cache: dict[Path, set[str]] = {}

    if not pages:
        errors.append("No HTML pages were generated.")

    for page in pages:
        parser = parse_page(page)
        parsed[page] = parser
        ids = set(parser.ids)
        id_cache[page] = ids

        counts = Counter(parser.ids)
        duplicates = sorted(item for item, count in counts.items() if count > 1)
        if duplicates:
            errors.append(f"{page.name}: duplicate id(s): {', '.join(duplicates)}")
        if parser.lang != "en":
            errors.append(f"{page.name}: html lang should be 'en'")
        if not parser.title:
            errors.append(f"{page.name}: missing title")
        if not parser.has_viewport:
            errors.append(f"{page.name}: missing viewport meta tag")
        if not parser.has_main or parser.main_id != "main":
            errors.append(f"{page.name}: missing <main id=\"main\">")
        if not parser.has_skip_link:
            errors.append(f"{page.name}: missing skip link to #main")
        if parser.headings.count("h1") != 1:
            errors.append(f"{page.name}: expected exactly one h1, found {parser.headings.count('h1')}")
        if parser.current_aria > 1:
            errors.append(f"{page.name}: more than one aria-current='page'")
        for image_src, alt in parser.images:
            if alt is None:
                errors.append(f"{page.name}: image without alt text: {image_src}")
        for control in parser.controls:
            if control not in ids:
                errors.append(f"{page.name}: aria-controls target missing: {control}")

        for reference in parser.links:
            check_local_reference(
                page=page,
                reference=reference,
                site_dir=SITE_DIR,
                page_ids=ids,
                id_cache=id_cache,
                errors=errors,
            )
        for reference in parser.assets:
            check_local_reference(
                page=page,
                reference=reference,
                site_dir=SITE_DIR,
                page_ids=ids,
                id_cache=id_cache,
                errors=errors,
            )

    for doc in DOCS:
        expected = SITE_DIR / f"{doc['slug']}.html"
        if not expected.exists():
            errors.append(f"Missing chapter page: {expected.name}")
        elif parsed[expected].current_aria != 1:
            errors.append(f"{expected.name}: expected one aria-current='page'")

    if not (SITE_DIR / "index.html").exists():
        errors.append("Missing index.html")
    if not (SITE_DIR / "404.html").exists():
        errors.append("Missing 404.html")
    for asset in ("assets/style.css", "assets/app.js"):
        if not (SITE_DIR / asset).exists():
            errors.append(f"Missing asset: {asset}")

    titles: dict[str, str] = {}
    for page, parser in parsed.items():
        if parser.title in titles:
            warnings.append(f"Duplicate title: {page.name} and {titles[parser.title]}")
        titles[parser.title] = page.name

    for warning in warnings:
        print(f"warning: {warning}")
    for error in errors:
        print(f"error: {error}")

    if errors:
        print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
        return 1

    print(f"Checked {len(pages)} pages: {len(warnings)} warning(s), no errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
