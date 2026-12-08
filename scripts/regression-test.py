#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Regression checks on the site built into public/ by `make build`."""

import os
import sys

REQUIRED_FILES = (
    "robots.txt",
    "sitemap.xml",
    "manifest.json",
    "rss.xml",
    "search-index.json",
    "404.html",
    "llms.txt",
    "llms-full.txt",
    "sw.js",
    "humans.txt",
)
SECURITY_FIELDS = (
    "Contact:",
    "Expires:",
    "Canonical: https://frontmatter-gen.com/.well-known/security.txt",
)
ENGINE_MARKERS = (
    ("applyTheme", "Theme Switcher"),
    ("searchModal", "Search Engine"),
    ("navbarToggle", "Mobile Nav toggle"),
)
ESCAPED_MARKUP = ("&lt;span class=", "&lt;div class=", "&lt;details", "&lt;summary")
FAQ_IDS = (
    "faqSearchInput",
    "faqCountLabel",
    "faqToggleAllBtn",
    "faqNoResults",
    "faqResetBtn",
)
FAQ_CARDS = 16


def read(path):
    with open(path, encoding="utf-8", errors="ignore") as handle:
        return handle.read()


def check_required_files(site):
    return [
        f"Missing or empty essential file: {name}"
        for name in REQUIRED_FILES
        if not os.path.isfile(os.path.join(site, name))
        or os.path.getsize(os.path.join(site, name)) == 0
    ]


def check_security_txt(site):
    """RFC 9116: the file is served, complete, at both paths."""
    errors = []
    for rel in (".well-known/security.txt", "security.txt"):
        path = os.path.join(site, rel)
        text = read(path) if os.path.isfile(path) else ""
        errors += [f"{rel} is missing '{f}'" for f in SECURITY_FIELDS if f not in text]
    return errors


def check_engine(site):
    scripts = [
        f for f in os.listdir(site) if f.startswith("main.") and f.endswith(".js")
    ]
    if not scripts:
        return ["Missing client engine script (main.js)"]
    return [
        f"{name} is missing {label}"
        for name in scripts
        for marker, label in ENGINE_MARKERS
        if marker not in read(os.path.join(site, name))
    ]


def check_faqs(content):
    errors = []
    cards = content.count('<details class="faq-card"')
    if cards != FAQ_CARDS:
        errors.append(
            f'faqs/index.html expected {FAQ_CARDS} <details class="faq-card"> elements, found {cards}'
        )
    errors += [
        f'faqs/index.html missing required interactive element id="{i}"'
        for i in FAQ_IDS
        if f'id="{i}"' not in content
    ]
    return errors


def check_page(rel, content):
    errors = []
    if '<meta http-equiv="Content-Security-Policy"' not in content:
        errors.append(f"{rel} missing CSP meta tag")
    if 'class="skip-link"' not in content:
        errors.append(f"{rel} missing skip-link")
    if '<span class="text plain">' in content:
        errors.append(
            f'{rel} contains unintended Markdown <pre><code><span class="text plain"> block'
        )
    errors += [
        f"{rel} contains escaped HTML markup ({b})"
        for b in ESCAPED_MARKUP
        if b in content
    ]
    if rel == "faqs/index.html":
        errors += check_faqs(content)
    return errors


def glob_html(directory):
    return [
        os.path.join(root, name)
        for root, _, files in os.walk(directory)
        for name in files
        if name.endswith(".html")
    ]


def run_regression():
    repo_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    site = os.path.join(repo_path, "public")
    print(f"Running Automated Regression Test on: {repo_path}")
    errors = check_required_files(site) + check_security_txt(site) + check_engine(site)
    for page in glob_html(site):
        errors += check_page(os.path.relpath(page, site), read(page))
    if errors:
        print(f"\n[❌ ERRORS ({len(errors)})]:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
    print("\n[✅ PASSED]: 100% regression tests passed with zero errors!\n")


if __name__ == "__main__":
    run_regression()
