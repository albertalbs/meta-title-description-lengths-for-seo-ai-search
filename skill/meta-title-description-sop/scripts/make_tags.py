#!/usr/bin/env python3
"""
make_tags.py

Builds a ready-to-paste <head> block (title, meta description, canonical,
Open Graph and X tags) with correct HTML escaping, then runs the SOP checks on
the title and description.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage
  py make_tags.py --title "..." --description "..." --url https://example.com/page \
      --image https://example.com/og.png --site-name "Brand" [--og-title "..."] \
      [--og-description "..."] [--type article] [--image-alt "..."] [--keyword "..."]
"""
import argparse
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import meta_check  # noqa: E402


def short(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit]
    end = cut.rfind(". ")
    if end >= limit * 0.55:
        return cut[: end + 1]
    return cut[: cut.rfind(" ")].rstrip(",;:") if " " in cut else cut


def build(a):
    og_title = a.og_title or a.title
    og_desc = a.og_description or short(a.description, 110)
    e = lambda s: escape(s, quote=True)
    lines = [
        f"<title>{e(a.title)}</title>",
        f'<meta name="description" content="{e(a.description)}">',
    ]
    if a.url:
        lines.append(f'<link rel="canonical" href="{e(a.url)}">')
    lines += [
        f'<meta property="og:type" content="{e(a.type)}">',
        f'<meta property="og:title" content="{e(og_title)}">',
        f'<meta property="og:description" content="{e(og_desc)}">',
    ]
    if a.url:
        lines.append(f'<meta property="og:url" content="{e(a.url)}">')
    if a.site_name:
        lines.append(f'<meta property="og:site_name" content="{e(a.site_name)}">')
    if a.image:
        lines.append(f'<meta property="og:image" content="{e(a.image)}">')
        if a.image_width and a.image_height:
            lines += [
                f'<meta property="og:image:width" content="{a.image_width}">',
                f'<meta property="og:image:height" content="{a.image_height}">',
            ]
        if a.image_alt:
            lines.append(f'<meta property="og:image:alt" content="{e(a.image_alt)}">')
    lines.append('<meta name="twitter:card" content="summary_large_image">')
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build SOP-checked title, meta description, Open Graph and X tags.")
    ap.add_argument("--title", required=True)
    ap.add_argument("--description", required=True)
    ap.add_argument("--url", default="")
    ap.add_argument("--image", default="")
    ap.add_argument("--image-alt", default="")
    ap.add_argument("--site-name", default="")
    ap.add_argument("--og-title", default="")
    ap.add_argument("--og-description", default="")
    ap.add_argument("--type", default="website", choices=["website", "article", "product", "video.other", "profile"],
                    help="website for most pages, article for blog posts and news")
    ap.add_argument("--image-width", type=int, default=0, help="Real image width in px (only written when given).")
    ap.add_argument("--image-height", type=int, default=0, help="Real image height in px (only written when given).")
    ap.add_argument("--keyword", default="")
    ap.add_argument("--dated", action="store_true")
    a = ap.parse_args(argv)
    print(build(a))
    print()
    result = meta_check.check_row({"title": a.title, "description": a.description, "keyword": a.keyword,
                                   "dated": "yes" if a.dated else ""})
    meta_check.print_text([result])
    print("Tags built with the Meta Title and Description SOP v" + meta_check.SOP_VERSION + " by bestseo-tips (https://bestseo.tips)")


if __name__ == "__main__":
    main()
