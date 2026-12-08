#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Reduce the built site to what Cloudflare Workers static assets serve.

- ssg writes sitemap.xml, rss.xml, news-sitemap.xml, robots.txt and
  manifest.json into every page directory as well as the root; pages
  link only the root copies, so the nested ones are removed. The news
  sitemap (the site has no news articles) is removed everywhere.
- Generator state and host files are not part of the website: .meta/,
  .ssg-cache/, .ssg-plugin-cache.json, the CNAME only GitHub Pages
  read, and _headers (the Cloudflare zone sets the security headers).
- The 404 page is published only as the root 404.html (written by
  post-build.py), so /404/ is not a 200 page that search engines report
  as a soft 404; the noindex pages are dropped from the feeds.

Running it twice gives the same tree.

Usage: prune-output.py <output-dir>
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

NESTED_COPIES = (
    "sitemap.xml",
    "rss.xml",
    "news-sitemap.xml",
    "robots.txt",
    "manifest.json",
)
DROPPED_FILES = ("news-sitemap.xml", "CNAME", ".ssg-plugin-cache.json", "_headers")
DROPPED_DIRS = (".meta", ".ssg-cache", ".ssg", "404")
NOINDEX = ("404", "offline", "thanks")
FEEDS = (
    ("rss.xml", "item", r"<link>([^<]+)</link>"),
    ("atom.xml", "entry", r'<link href="([^"]+)"'),
)


def drop_unpublished(out: Path) -> int:
    """Remove nested copies, generator state and host-only files."""
    removed = 0
    for page in out.rglob("index.html"):
        if page.parent == out:
            continue
        for name in NESTED_COPIES:
            copy = page.parent / name
            if copy.is_file():
                copy.unlink()
                removed += 1
    for name in DROPPED_FILES:
        (out / name).unlink(missing_ok=True)
    for name in DROPPED_DIRS:
        shutil.rmtree(out / name, ignore_errors=True)
    return removed


def is_noindex(url: str) -> bool:
    """True for a URL of a page that is kept out of feeds and sitemaps."""
    return url.rstrip("/").rsplit("/", 1)[-1] in NOINDEX


def prune_xml_feed(path: Path, tag: str, link: str) -> None:
    """Drop the items of noindex pages from one RSS or Atom feed."""

    def keep(match: re.Match[str]) -> str:
        found = re.search(link, match.group(0))
        return "" if found and is_noindex(found.group(1)) else match.group(0)

    text = re.sub(
        rf"\s*<{tag}>.*?</{tag}>",
        keep,
        path.read_text(encoding="utf-8"),
        flags=re.DOTALL,
    )
    path.write_text(text, encoding="utf-8")


def prune_feeds(out: Path) -> None:
    """Drop the noindex pages from the RSS, Atom and JSON feeds."""
    for name, tag, link in FEEDS:
        if (out / name).is_file():
            prune_xml_feed(out / name, tag, link)
    feed_path = out / "feed.json"
    if feed_path.is_file():
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
        feed["items"] = [
            i for i in feed.get("items", []) if not is_noindex(i.get("url", ""))
        ]
        feed_path.write_text(
            json.dumps(feed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        sys.exit(__doc__.strip().splitlines()[-1])
    out = Path(argv[1])
    if not (out / "404.html").is_file():
        sys.exit(f"prune-output: {out}/404.html is missing (run post-build.py)")
    removed = drop_unpublished(out)
    prune_feeds(out)
    print(f"prune-output: removed {removed} nested copies; 404 served as 404.html")


if __name__ == "__main__":
    main(sys.argv)
