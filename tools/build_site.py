#!/usr/bin/env python3
"""Build the static site from the Markdown chapters in docs/.

The converter intentionally supports only the Markdown features used by this
guide. It has no third-party dependencies and is easy to audit.
"""

from __future__ import annotations

import html
import re
import shutil
import sys
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
SITE_DIR = ROOT / "site"
ASSETS_DIR = ROOT / "assets"

DOCS = [
    {
        "slug": "00-start-here",
        "nav": "Start here",
        "tag": "Orientation",
        "desc": "What the tools are, who they help, and how to get one useful thing working today.",
    },
    {
        "slug": "01-how-assistive-tech-works",
        "nav": "How it works",
        "tag": "Foundations",
        "desc": "Screen readers, dictation, captions, voice control, and the accessibility tree in plain English.",
    },
    {
        "slug": "02-windows",
        "nav": "Windows",
        "tag": "Platform",
        "desc": "Narrator, voice typing, Voice access, Live captions, and Edge Read Aloud on Windows 11.",
    },
    {
        "slug": "03-macos",
        "nav": "macOS",
        "tag": "Platform",
        "desc": "VoiceOver, Dictation, Voice Control, Live Captions, and Spoken Content on the Mac.",
    },
    {
        "slug": "04-linux",
        "nav": "Linux",
        "tag": "Platform",
        "desc": "Orca, speech output, local-first dictation options, and Chrome Live Caption on Linux.",
    },
    {
        "slug": "05-ios",
        "nav": "iPhone and iPad",
        "tag": "Platform",
        "desc": "VoiceOver, Dictation, Voice Control, Live Captions, and Speak Screen on iOS and iPadOS.",
    },
    {
        "slug": "06-android",
        "nav": "Android",
        "tag": "Platform",
        "desc": "TalkBack, Gboard voice typing, Live Caption, Live Transcribe, and Sound Notifications.",
    },
    {
        "slug": "07-dictation-playbook",
        "nav": "Dictation playbook",
        "tag": "Practice",
        "desc": "Microphone setup, speaking technique, editing commands, vocabulary, and a practice script.",
    },
    {
        "slug": "08-live-captions-playbook",
        "nav": "Captions playbook",
        "tag": "Practice",
        "desc": "Better live captions for meetings, classes, healthcare, and noisy rooms, with privacy guidance.",
    },
    {
        "slug": "09-setup-checklists",
        "nav": "Setup checklists",
        "tag": "Practice",
        "desc": "Printable, persistent checklists for every platform and a one-page shortcut card.",
    },
    {
        "slug": "10-troubleshooting",
        "nav": "Troubleshooting",
        "tag": "Support",
        "desc": "A calm triage for missing speech, silent microphones, bad captions, and apps that hide their buttons.",
    },
    {
        "slug": "11-privacy-and-safety",
        "nav": "Privacy and safety",
        "tag": "Support",
        "desc": "Where audio goes, what to check, consent, sensitive information, and healthcare cautions.",
    },
    {
        "slug": "12-official-links",
        "nav": "Official links",
        "tag": "Reference",
        "desc": "Vendor documentation for every platform, checked in November 2026.",
    },
    {
        "slug": "13-glossary",
        "nav": "Glossary",
        "tag": "Reference",
        "desc": "Plain-English definitions for screen readers, dictation, captions, and accessibility terms.",
    },
]

PAGE_TEMPLATE = Template(
    """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<meta name="description" content="$description">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#0f6b62">
<link rel="stylesheet" href="assets/style.css">
<script src="assets/app.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="index.html">
      <span class="brand-mark" aria-hidden="true">Aa</span>
      <span class="brand-text"><strong>Free accessibility guide</strong><span>Screen readers &middot; dictation &middot; captions</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="sidebar">Chapters</button>
  </div>
</header>
<div class="$layout_class">
  <nav class="sidebar" id="sidebar" aria-label="Chapters">
    <label class="search-label" for="chapter-search">Filter chapters</label>
    <input id="chapter-search" class="chapter-search" type="search" placeholder="Try &ldquo;captions&rdquo; or &ldquo;Windows&rdquo;" autocomplete="off">
    <p class="search-status" id="search-status" role="status" aria-live="polite"></p>
    <ol class="chapter-list">
$nav
    </ol>
    <p class="sidebar-note"><a href="index.html">Guide home</a> &middot; <a href="09-setup-checklists.html">Checklists</a></p>
  </nav>
  <main id="main" class="content">
$content
  </main>
$aside
</div>
<footer class="site-footer">
  <div class="footer-inner">
    <p><strong>Free Screen Reader and Dictation Guide</strong> &middot; A free, open educational guide. No trackers, no analytics, no external fonts.</p>
    <p><a href="index.html">Home</a> &middot; <a href="12-official-links.html">Official links</a> &middot; <a href="11-privacy-and-safety.html">Privacy</a> &middot; <a href="13-glossary.html">Glossary</a></p>
    <p class="credit">Created by Asdale Dynamics, LLC. Licensed under the MIT License.</p>
  </div>
</footer>
</body>
</html>
"""
)

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
URL_RE = re.compile(r'(?<!["\'=])(https?://[^\s<]+)')
LIST_RE = re.compile(r"^(\s*)([-*+]|\d+\.)\s+(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
TASK_RE = re.compile(r"^\[([ xX])\]\s+(.*)$")


def plain_text(text: str) -> str:
    """Remove the small amount of Markdown used in headings and labels."""
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("`", "").replace("*", "")
    return re.sub(r"\s+", " ", text).strip()


def slugify(text: str) -> str:
    text = plain_text(text).lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text).strip("-")
    return text or "section"


def rewrite_href(href: str) -> str:
    if ".md" in href:
        href = re.sub(r"\.md(?=(?:#|$))", ".html", href)
    return href


def _anchor(match: re.Match[str]) -> str:
    label = match.group(1)
    href = rewrite_href(html.unescape(match.group(2)))
    return f'<a href="{html.escape(href, quote=True)}">{label}</a>'


def _autolink(match: re.Match[str]) -> str:
    url = match.group(1)
    trailing = ""
    while url and url[-1] in ".,;:!?":
        trailing = url[-1] + trailing
        url = url[:-1]
    while url.endswith(")") and url.count("(") < url.count(")"):
        trailing = ")" + trailing
        url = url[:-1]
    return f'<a href="{url}">{url}</a>{trailing}'


def inline_text(text: str) -> str:
    escaped = html.escape(text, quote=False)
    tokens: list[str] = []

    def stash(fragment: str) -> str:
        tokens.append(fragment)
        return f"\x00{len(tokens) - 1}\x00"

    escaped = LINK_RE.sub(lambda m: stash(_anchor(m)), escaped)
    escaped = URL_RE.sub(lambda m: stash(_autolink(m)), escaped)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", escaped)
    for index, token in enumerate(tokens):
        escaped = escaped.replace(f"\x00{index}\x00", token)
    return escaped


def inline(text: str) -> str:
    pieces = re.split(r"(`[^`]*`)", text)
    output = []
    for piece in pieces:
        if len(piece) >= 2 and piece.startswith("`") and piece.endswith("`"):
            output.append(f"<code>{html.escape(piece[1:-1], quote=False)}</code>")
        else:
            output.append(inline_text(piece))
    return "".join(output)


def list_match(line: str):
    match = LIST_RE.match(line)
    if not match:
        return None
    indent = len(match.group(1).expandtabs(4))
    marker = match.group(2)
    return indent, marker[0].isdigit(), match.group(3).strip()


def split_row(line: str) -> list[str]:
    row = line.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [cell.strip() for cell in row.split("|")]


def is_table_start(lines: list[str], index: int) -> bool:
    if index + 1 >= len(lines) or "|" not in lines[index]:
        return False
    header = split_row(lines[index])
    separator = split_row(lines[index + 1])
    if len(header) != len(separator) or not separator:
        return False
    return all(re.fullmatch(r":?-{3,}:?", cell) for cell in separator)


def is_block_start(lines: list[str], index: int) -> bool:
    line = lines[index]
    if not line.strip():
        return False
    if line.startswith("```"):
        return True
    if HEADING_RE.match(line):
        return True
    if line.lstrip().startswith(">"):
        return True
    if list_match(line):
        return True
    if re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", line.strip()):
        return True
    return is_table_start(lines, index)


def parse_table(lines: list[str], index: int) -> tuple[str, int]:
    header = split_row(lines[index])
    separator = split_row(lines[index + 1])
    alignments = []
    for cell in separator:
        left = cell.startswith(":")
        right = cell.endswith(":")
        if left and right:
            alignments.append("center")
        elif right:
            alignments.append("right")
        else:
            alignments.append("left")

    rows = []
    index += 2
    while index < len(lines) and lines[index].strip() and "|" in lines[index]:
        rows.append(split_row(lines[index]))
        index += 1

    output = ['<div class="table-wrap" role="region" aria-label="Table" tabindex="0">', "<table>", "<thead><tr>"]
    for position, cell in enumerate(header):
        alignment = alignments[position] if position < len(alignments) else "left"
        output.append(f'<th scope="col" class="align-{alignment}">{inline(cell)}</th>')
    output.append("</tr></thead>")
    if rows:
        output.append("<tbody>")
        for row in rows:
            output.append("<tr>")
            for position, cell in enumerate(row):
                alignment = alignments[position] if position < len(alignments) else "left"
                output.append(f'<td class="align-{alignment}">{inline(cell)}</td>')
            output.append("</tr>")
        output.append("</tbody>")
    output.extend(["</table>", "</div>"])
    return "\n".join(output), index


def open_list(output: list[str], stack: list[dict], indent: int, ordered: bool, task: bool) -> None:
    if ordered:
        output.append('<ol class="task-list">' if task else "<ol>")
    else:
        output.append('<ul class="task-list">' if task else "<ul>")
    stack.append({"indent": indent, "ordered": ordered})


def close_list(output: list[str], stack: list[dict]) -> None:
    item = stack.pop()
    output.append("</li>")
    output.append("</ol>" if item["ordered"] else "</ul>")


def parse_list(lines: list[str], index: int, page_slug: str, task_counter: list[int]) -> tuple[str, int]:
    output: list[str] = []
    stack: list[dict] = []

    while index < len(lines):
        match = list_match(lines[index])
        if not match:
            break
        indent, ordered, content = match
        next_index = index + 1
        while next_index < len(lines) and lines[next_index].strip():
            if list_match(lines[next_index]) or is_block_start(lines, next_index):
                break
            continuation_indent = len(lines[next_index]) - len(lines[next_index].lstrip())
            if continuation_indent <= indent:
                break
            content += " " + lines[next_index].strip()
            next_index += 1

        while stack and indent < stack[-1]["indent"]:
            close_list(output, stack)

        if not stack:
            open_list(output, stack, indent, ordered, bool(TASK_RE.match(content)))
        elif indent > stack[-1]["indent"]:
            open_list(output, stack, indent, ordered, bool(TASK_RE.match(content)))
        elif ordered != stack[-1]["ordered"]:
            close_list(output, stack)
            open_list(output, stack, indent, ordered, bool(TASK_RE.match(content)))
        else:
            output.append("</li>")

        task = TASK_RE.match(content)
        if task:
            checked = " checked" if task.group(1).lower() == "x" else ""
            key = f"{page_slug}-task-{task_counter[0]}"
            task_counter[0] += 1
            output.append(
                f'<li class="task-item"><input class="task-check" type="checkbox" '
                f'id="{key}" data-key="{key}"{checked}>'
                f'<label for="{key}">{inline(task.group(2))}</label>'
            )
        else:
            output.append(f"<li>{inline(content)}")

        index = next_index

    while stack:
        close_list(output, stack)
    return "\n".join(output), index


def convert_markdown(markdown: str, page_slug: str) -> tuple[str, list[tuple[int, str, str]]]:
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    headings: list[tuple[int, str, str]] = []
    used_ids: set[str] = set()
    task_counter = [0]
    index = 0

    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
            continue

        if line.startswith("```"):
            info = line[3:].strip()
            index += 1
            code: list[str] = []
            while index < len(lines) and not lines[index].startswith("```"):
                code.append(lines[index])
                index += 1
            if index < len(lines):
                index += 1
            language = info.split()[0] if info else ""
            class_attr = f' class="language-{html.escape(language, quote=True)}"' if language else ""
            output.append(f"<pre><code{class_attr}>{html.escape(chr(10).join(code), quote=False)}</code></pre>")
            continue

        heading = HEADING_RE.match(line)
        if heading:
            level = len(heading.group(1))
            raw = heading.group(2)
            label = plain_text(raw)
            base = slugify(label)
            heading_id = base
            counter = 2
            while heading_id in used_ids:
                heading_id = f"{base}-{counter}"
                counter += 1
            used_ids.add(heading_id)
            headings.append((level, heading_id, label))
            output.append(f'<h{level} id="{heading_id}">{inline(raw)}</h{level}>')
            index += 1
            continue

        if re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", line.strip()):
            output.append("<hr>")
            index += 1
            continue

        if is_table_start(lines, index):
            table, index = parse_table(lines, index)
            output.append(table)
            continue

        if line.lstrip().startswith(">"):
            quote: list[str] = []
            while index < len(lines) and lines[index].lstrip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[index]))
                index += 1
            output.append(f"<blockquote><p>{inline(' '.join(quote))}</p></blockquote>")
            continue

        if list_match(line):
            listing, index = parse_list(lines, index, page_slug, task_counter)
            output.append(listing)
            continue

        paragraph: list[str] = []
        while index < len(lines) and lines[index].strip() and not is_block_start(lines, index):
            paragraph.append(lines[index].strip())
            index += 1
        if paragraph:
            output.append(f"<p>{inline(' '.join(paragraph))}</p>")
        else:
            index += 1

    return "\n".join(output), headings


def extract_description(markdown: str, fallback: str) -> str:
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    index = 0
    in_fence = False
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            in_fence = not in_fence
            index += 1
            continue
        if in_fence or not line.strip():
            index += 1
            continue
        if HEADING_RE.match(line) or list_match(line) or line.lstrip().startswith(">") or is_table_start(lines, index):
            index += 1
            continue
        paragraph: list[str] = []
        while index < len(lines) and lines[index].strip() and not is_block_start(lines, index):
            paragraph.append(lines[index].strip())
            index += 1
        text = plain_text(" ".join(paragraph))
        if text:
            if len(text) <= 157:
                return text
            shortened = text[:157].rsplit(" ", 1)[0].rstrip(" ,;:")
            return shortened + "..."
    return fallback


def render_nav(current_slug: str) -> str:
    items = []
    for number, doc in enumerate(DOCS, start=1):
        current = ' aria-current="page"' if doc["slug"] == current_slug else ""
        items.append(
            f'<li><a class="chapter-link" href="{doc["slug"]}.html"{current}>'
            f'<span class="chapter-number">{number:02d}</span>'
            f'<span>{html.escape(doc["nav"])}</span></a></li>'
        )
    return "\n".join(items)


def render_toc(headings: list[tuple[int, str, str]]) -> str:
    entries = [(level, heading_id, label) for level, heading_id, label in headings if level in (2, 3)]
    if not entries:
        return (
            '<p class="toc-title">On this page</p>\n'
            '<p class="toc-empty">This page has no sections.</p>'
        )
    output = ['<p class="toc-title">On this page</p>', '<ol class="toc-list">']
    for level, heading_id, label in entries:
        css_class = "toc-h2" if level == 2 else "toc-h3"
        output.append(f'<li class="{css_class}"><a href="#{heading_id}">{html.escape(label)}</a></li>')
    output.append("</ol>")
    output.append('<p class="toc-top"><a href="#main">Back to top</a></p>')
    return "\n".join(output)


def render_page_nav(slug: str) -> str:
    position = next((i for i, doc in enumerate(DOCS) if doc["slug"] == slug), None)
    if position is None:
        return ""
    previous_doc = DOCS[position - 1] if position > 0 else None
    next_doc = DOCS[position + 1] if position + 1 < len(DOCS) else None
    output = ['<nav class="page-nav" aria-label="Chapter navigation">']
    if previous_doc:
        output.append(
            f'<a class="page-nav-link page-nav-prev" href="{previous_doc["slug"]}.html">'
            f'<span>Previous chapter</span><strong>{html.escape(previous_doc["nav"])}</strong></a>'
        )
    if next_doc:
        output.append(
            f'<a class="page-nav-link page-nav-next" href="{next_doc["slug"]}.html">'
            f'<span>Next chapter</span><strong>{html.escape(next_doc["nav"])}</strong></a>'
        )
    output.append("</nav>")
    output.append(
        '<p class="print-row"><button type="button" class="print-button" data-print>Print this page</button></p>'
    )
    return "\n".join(output)


def render_template(
    *,
    title: str,
    description: str,
    nav: str,
    content: str,
    aside: str = "",
    layout_class: str = "layout",
) -> str:
    return PAGE_TEMPLATE.substitute(
        title=html.escape(title, quote=True),
        description=html.escape(description, quote=True),
        nav=nav,
        content=content,
        aside=aside,
        layout_class=layout_class,
    )


def render_doc(doc: dict, index: int, docs_dir: Path = DOCS_DIR) -> str:
    path = docs_dir / f"{doc['slug']}.md"
    markdown = path.read_text(encoding="utf-8")
    body, headings = convert_markdown(markdown, doc["slug"])
    title = next((label for level, _heading_id, label in headings if level == 1), doc["nav"])
    description = extract_description(markdown, doc["desc"])
    content = (
        '<article class="prose">\n'
        f'<p class="page-kicker">Chapter {index:02d} &middot; {html.escape(doc["tag"])}</p>\n'
        f"{body}\n"
        f"{render_page_nav(doc['slug'])}\n"
        "</article>"
    )
    aside = f'<aside class="toc" aria-label="On this page">\n{render_toc(headings)}\n</aside>'
    return render_template(
        title=f"{title} · Free Screen Reader and Dictation Guide",
        description=description,
        nav=render_nav(doc["slug"]),
        content=content,
        aside=aside,
    )


def render_index() -> str:
    cards = [
        (
            "Desktop · Microsoft",
            "Windows 11",
            "02-windows",
            "Narrator, voice typing, Voice access, and Live captions.",
            ["Hear the screen", "Type with your voice", "Caption any audio"],
        ),
        (
            "Desktop · Apple",
            "macOS",
            "03-macos",
            "VoiceOver, Dictation, Voice Control, and Live Captions.",
            ["Hear the screen", "Dictate anywhere", "Caption calls and media"],
        ),
        (
            "Desktop · Open source",
            "Linux",
            "04-linux",
            "Orca, local-first dictation options, and Chrome Live Caption.",
            ["Hear the desktop", "Choose a dictation tool", "Know the honest gaps"],
        ),
        (
            "Mobile · Apple",
            "iPhone and iPad",
            "05-ios",
            "VoiceOver, Dictation, Voice Control, and Live Captions.",
            ["Hear the screen", "Type with your voice", "Caption nearby speech"],
        ),
        (
            "Mobile · Google",
            "Android",
            "06-android",
            "TalkBack, Gboard voice typing, Live Caption, and Live Transcribe.",
            ["Hear the screen", "Type with your voice", "Caption media and calls"],
        ),
        (
            "Practice · Any device",
            "Cross-platform skills",
            "07-dictation-playbook",
            "Get better results from any microphone, app, or meeting.",
            ["Dictation playbook", "Live captions playbook", "Printable checklists"],
        ),
    ]
    card_html = []
    for tag, name, slug, description, points in cards:
        point_html = "".join(f"<li>{html.escape(point)}</li>" for point in points)
        card_html.append(
            '<article class="device-card">'
            f'<p class="card-tag">{html.escape(tag)}</p>'
            f'<h3><a href="{slug}.html">{html.escape(name)}</a></h3>'
            f"<p>{html.escape(description)}</p>"
            f'<ul class="card-list">{point_html}</ul>'
            f'<a class="card-link" href="{slug}.html">Open this chapter</a>'
            "</article>"
        )

    content = f"""<section class="hero" aria-labelledby="hero-title">
  <p class="eyebrow">Free &middot; Built-in &middot; Beginner-friendly</p>
  <h1 id="hero-title">Your device already has tools that can read, type, and caption for you.</h1>
  <p class="lead">A calm, practical manual for the screen readers, dictation, and live captions built into Windows, macOS, Linux, iPhone, iPad, and Android.</p>
  <div class="hero-actions">
    <a class="button button-primary" href="00-start-here.html">Start here</a>
    <a class="button" href="09-setup-checklists.html">Print the checklists</a>
    <a class="button button-ghost" href="12-official-links.html">Official links</a>
  </div>
  <ul class="hero-facts">
    <li><strong>0</strong><span>subscriptions required</span></li>
    <li><strong>5</strong><span>platform families covered</span></li>
    <li><strong>14</strong><span>chapters, from setup to privacy</span></li>
  </ul>
</section>

<section class="section" aria-labelledby="devices-title">
  <div class="section-heading">
    <p class="eyebrow">Choose your starting point</p>
    <h2 id="devices-title">Read the chapter for your device</h2>
    <p>You do not have to read in order. Each chapter starts with the shortest useful setup and ends with a next step.</p>
  </div>
  <div class="card-grid">
    {''.join(card_html)}
  </div>
</section>

<section class="section split-section" aria-labelledby="start-title">
  <div>
    <p class="eyebrow">The first win</p>
    <h2 id="start-title">Get one useful thing working today</h2>
    <p>Pick the task that would help most right now. Then do only the first step. Accessibility setup is easier when it is small.</p>
    <ol class="step-list">
      <li><strong>Hear the screen.</strong> Turn on the built-in screen reader and practice three shortcuts.</li>
      <li><strong>Type with your voice.</strong> Test dictation in a private note, not an important document.</li>
      <li><strong>Follow the speech.</strong> Turn on live captions for a short video with clear audio.</li>
    </ol>
  </div>
  <div class="callout">
    <h3>Built to be read your way</h3>
    <p>Every page has a skip link, real headings, keyboard-friendly navigation, high-contrast colors, and a print stylesheet. The checklists remember what you have completed in this browser.</p>
    <p class="callout-note">No accounts, trackers, analytics, external fonts, or third-party scripts.</p>
  </div>
</section>

<section class="section" aria-labelledby="why-title">
  <div class="section-heading">
    <p class="eyebrow">What makes this guide different</p>
    <h2 id="why-title">Practical, honest, and free</h2>
  </div>
  <div class="feature-grid">
    <article class="feature"><h3>Built-in first</h3><p>Start with what already ships on your device. Add third-party tools only when they solve a real gap.</p></article>
    <article class="feature"><h3>Honest about limits</h3><p>Linux has no universal built-in dictation or live captions. Captions are not a substitute for an interpreter or a medical device.</p></article>
    <article class="feature"><h3>Privacy included</h3><p>Learn where audio goes, what gets stored, and when to stop before dictating sensitive information.</p></article>
    <article class="feature"><h3>Made for real use</h3><p>Setup drills, practice scripts, troubleshooting, printable checklists, and official links you can check yourself.</p></article>
  </div>
</section>

<section class="section closing-section" aria-labelledby="closing-title">
  <p class="eyebrow">Ready when you are</p>
  <h2 id="closing-title">Start with the tools you already own</h2>
  <p>No purchase, no account, and no perfect setup. Begin with one feature, one short practice, and one honest check of what works for you.</p>
  <p><a class="button button-primary" href="00-start-here.html">Read the introduction</a></p>
</section>
"""
    return render_template(
        title="Free Screen Reader and Dictation Guide",
        description="A free, beginner-friendly manual for built-in screen readers, voice dictation, and live captions on Windows, macOS, Linux, iPhone, iPad, and Android.",
        nav=render_nav(""),
        content=content,
        layout_class="layout layout-wide",
    )


def render_404() -> str:
    content = """<section class="not-found">
  <p class="eyebrow">404</p>
  <h1>That page is not here.</h1>
  <p>The link may be old, or the page may have moved. The guide home has every chapter.</p>
  <p><a class="button button-primary" href="index.html">Go to the guide home</a></p>
</section>"""
    return render_template(
        title="Page not found · Free Screen Reader and Dictation Guide",
        description="The requested page could not be found.",
        nav=render_nav(""),
        content=content,
        layout_class="layout layout-wide",
    )


def build(docs_dir: Path = DOCS_DIR, site_dir: Path = SITE_DIR, assets_dir: Path = ASSETS_DIR) -> list[Path]:
    if site_dir.exists():
        shutil.rmtree(site_dir)
    site_dir.mkdir(parents=True)
    shutil.copytree(assets_dir, site_dir / "assets")

    written: list[Path] = []
    index_path = site_dir / "index.html"
    index_path.write_text(render_index(), encoding="utf-8")
    written.append(index_path)

    for number, doc in enumerate(DOCS, start=1):
        path = site_dir / f"{doc['slug']}.html"
        path.write_text(render_doc(doc, number, docs_dir), encoding="utf-8")
        written.append(path)

    not_found = site_dir / "404.html"
    not_found.write_text(render_404(), encoding="utf-8")
    written.append(not_found)
    return written


def main() -> int:
    try:
        written = build()
    except Exception as error:
        print(f"Build failed: {error}", file=sys.stderr)
        return 1
    print(f"Built {len(written)} pages in {SITE_DIR.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
