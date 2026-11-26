# Status

**State:** Complete and locally committed. Not pushed or published.

**Last verified:** 2026-11-25

## What was built

- A 14-chapter Markdown manual in `docs/`, about 22,000 words.
- A generated static site in `site/` with 16 HTML pages and two local assets.
- A standard-library Python build script, a local link/accessibility checker, and a 14-test unit suite.
- A printable, persistent setup-checklist chapter and a print stylesheet.
- MIT license and Asdale Dynamics, LLC attribution.

## Reproduce

```bash
make build
make test
make check
make serve
```

Or without Make:

```bash
python3 tools/build_site.py
python3 -m unittest discover -s tests -v
python3 tools/check_site.py
python3 -m http.server 8000 --directory site
```

Open <http://localhost:8000> after `make serve`.

## Verification performed

| Check | Result |
| --- | --- |
| `make verify` | Passed: build, site check, and 14 unit tests |
| Generated pages | 16 HTML pages plus `assets/style.css` and `assets/app.js` |
| Local link and anchor check | 16 pages checked, 0 errors, 0 warnings |
| HTTP smoke test | `index.html`, checklist page, CSS, and JS returned 200 |
| JavaScript syntax | `node --check assets/app.js` passed |
| Mobile browser check | 390x844: nav toggle, `aria-expanded`, sidebar visibility passed |
| Search filter | "windows" returned 1 visible chapter and a live status message |
| Checklist storage | 162 checkboxes; click persisted to `localStorage` |
| Print check | 12-page tagged PDF generated from the checklist chapter |
| External link spot-check | 52 URLs checked; one broken Speech Note URL was fixed |
| Git | Local repository only; no remote configured; no push |

The bulk external-link run received HTTP 429 rate limits from several Apple and Google support endpoints. Those are rate limits, not confirmed dead links, but they should be spot-checked manually before any public launch. One real 404 was found and corrected: the Speech Note project now points to `https://github.com/mkiol/dsnote`.

## Known limits

- The site was checked with automated tools and headless Chrome, not with every real screen reader, braille display, switch, or mobile device.
- Official features, menus, shortcuts, and language support change. `docs/12-official-links.md` is the authority.
- Linux has Orca, but no universal system-wide dictation or live-caption feature comparable to Windows or macOS. The guide says so directly.
- The guide is educational, not legal, medical, compliance, or clinical advice.
- There are no CI workflows, no remote, and no deployment configuration. The generated `site/` is ready for any static host.
- The site has no analytics, accounts, external fonts, third-party scripts, or trackers.

## Project layout

```text
docs/       Markdown source
assets/     Source CSS and JavaScript
tools/      Build and check scripts
tests/      Unit tests
site/       Generated static site, committed
README.md   Usage and project overview
LICENSE     MIT
STATUS.md   This file
```

## Next step for a maintainer

If you publish this guide, recheck the official links, test the site with at least one real screen reader and one mobile device, and update the "Last verified" date in this file and in `docs/12-official-links.md`.
