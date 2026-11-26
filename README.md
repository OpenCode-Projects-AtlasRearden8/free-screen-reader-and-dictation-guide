# Free Screen Reader and Dictation Guide

A free, beginner-friendly manual for the screen readers, voice dictation, and live captions that already ship with Windows, macOS, Linux, iPhone, iPad, and Android.

The guide is written for people who want plain-English steps, not a certification course. It explains what each tool is for, how to turn it on, how to test it, what to do when it breaks, and where the official instructions live. It also names the gaps honestly, especially on Linux and in high-stakes settings.

## Start reading

- **Read the manual:** [docs/00-start-here.md](docs/00-start-here.md)
- **Use the generated site:** open `site/index.html` in a browser after building
- **Print the checklists:** [docs/09-setup-checklists.md](docs/09-setup-checklists.md)
- **Check official links:** [docs/12-official-links.md](docs/12-official-links.md)
- **Read the build status:** [STATUS.md](STATUS.md)

## What is inside

| Chapter | Topic |
| --- | --- |
| 01 | Start here: the three tools and a 15-minute first win |
| 02 | How assistive technology works: screen readers, dictation, captions, voice control |
| 03 | Windows 11: Narrator, voice typing, Voice access, Live captions |
| 04 | macOS: VoiceOver, Dictation, Voice Control, Live Captions |
| 05 | Linux: Orca, speech output, local-first dictation, Chrome Live Caption |
| 06 | iPhone and iPad: VoiceOver, Dictation, Voice Control, Live Captions |
| 07 | Android: TalkBack, Gboard, Live Caption, Live Transcribe |
| 08 | Dictation playbook: microphones, technique, editing, vocabulary |
| 09 | Live captions playbook: meetings, classes, healthcare, privacy |
| 10 | Printable setup checklists and a shortcut card |
| 11 | Troubleshooting: no sound, no microphone, bad captions, inaccessible apps |
| 12 | Privacy and safety: where audio goes, consent, sensitive information |
| 13 | Official links, checked in November 2026 |
| 14 | Glossary |

## Build the site

Requirements: Python 3.10 or newer. There are no third-party dependencies.

```bash
python3 tools/build_site.py
python3 -m unittest discover -s tests -v
python3 tools/check_site.py
```

Or use Make:

```bash
make build
make test
make check
make serve
```

`make serve` starts a local server at <http://localhost:8000>. Open that address in a browser. The site is plain HTML, CSS, and JavaScript, so it can be hosted on any static host.

## Project structure

```text
.
├── docs/                 Markdown source for every chapter
├── assets/               Source CSS and JavaScript
├── tools/
│   ├── build_site.py     Standard-library Markdown-to-HTML build
│   └── check_site.py     Local link and basic accessibility checker
├── tests/
│   └── test_build.py     Unit tests for the generated site
├── site/                 Generated static site, safe to publish
├── Makefile
├── README.md
├── STATUS.md
└── LICENSE
```

Edit `docs/` or `assets/`, then rebuild. Do not edit `site/` by hand; the next build will overwrite it.

## Accessibility notes

- Every page has a skip link, one `main` landmark, real headings, and a logical reading order.
- The site uses system fonts, high-contrast colors, visible focus styles, and a reduced-motion stylesheet.
- The layout is keyboard-friendly and responsive.
- Checklists use native checkboxes with labels and save progress in the browser's local storage.
- The print stylesheet removes navigation and keeps the content readable on paper.
- The site has no accounts, trackers, analytics, external fonts, or third-party scripts.

Automated checks are not a substitute for testing with real assistive technology. If you use a screen reader, keyboard, switch, or braille display, testing the site with your setup is welcome.

## Privacy

The site does not collect data. Checklist progress stays in the browser's local storage and can be cleared by clearing site data. External links go to vendor documentation; those sites have their own privacy policies.

The guide is general education, not legal, medical, or compliance advice. Do not rely on captions or speech recognition in an emergency. See [docs/11-privacy-and-safety.md](docs/11-privacy-and-safety.md).

## Scope and limits

- Built-in and free tools are the focus. Third-party tools are mentioned only where a platform has a real gap.
- Features, menus, shortcuts, and language support change. The official links in chapter 13 are the authority.
- Linux has a strong built-in screen reader (Orca) but no universal system-wide dictation or live-caption feature equivalent to Windows or macOS.
- Live captions are not a substitute for a qualified interpreter, a medical device, or a professional transcript.
- This is an independent educational project. It is not affiliated with Microsoft, Apple, Google, GNOME, Ubuntu, or any other vendor.

## License and credit

Created by **Asdale Dynamics, LLC**.

Released under the MIT License. See [LICENSE](LICENSE).
