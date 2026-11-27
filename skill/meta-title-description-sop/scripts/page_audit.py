#!/usr/bin/env python3
"""
page_audit.py

Fetches one or more live URLs, reads the head tags that matter for SERP, AI
and social previews, and checks them with meta_check.py.

Reads: <title>, meta description, robots (and googlebot) meta, canonical,
H1s, Open Graph tags, Twitter/X tags, and JSON-LD dates (datePublished,
dateModified) that can make Google show a date before the snippet.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage
  py page_audit.py https://example.com/page [https://example.com/other ...]
  py page_audit.py --file urls.txt --keyword "primary keyword" --out audit.csv
  py page_audit.py https://example.com/page --json

Be polite: one request at a time with a short pause. Respect robots.txt and the
site's terms. Some sites block scripts (HTTP 403); check those in a browser.
"""
import argparse
import csv
import json
import re
import sys
import time
import urllib.request
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import meta_check  # noqa: E402

# An honest user agent; use --user-agent if your own site blocks unknown clients.
UA = "meta-title-description-sop/1.0 (+https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search)"
# Search result pages are off limits: search engines do not allow automated access to them.
SEARCH_PAGES = re.compile(r"^https?://([a-z0-9-]+\.)*(google\.[a-z.]+/search|bing\.com/search|duckduckgo\.com/|search\.yahoo\.com/|yandex\.[a-z]+/search|baidu\.com/s)", re.I)


class HeadParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.in_title = "", False
        self.h1s, self.in_h1, self.h1_buf = [], 0, ""
        self.metas, self.links = [], []
        self.jsonld, self.in_jsonld, self.js_buf = [], False, ""

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title" and not self.title:
            self.in_title = True
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "h1":
            self.in_h1 += 1
            self.h1_buf = ""
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self.in_jsonld, self.js_buf = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1" and self.in_h1:
            self.in_h1 -= 1
            text = re.sub(r"\s+", " ", self.h1_buf).strip()
            if text:
                self.h1s.append(text)
        elif tag == "script" and self.in_jsonld:
            self.in_jsonld = False
            self.jsonld.append(self.js_buf)

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_h1:
            self.h1_buf += data
        if self.in_jsonld:
            self.js_buf += data


def meta_value(metas, *names):
    for m in metas:
        key = (m.get("name") or m.get("property") or "").lower()
        if key in names:
            return re.sub(r"\s+", " ", unescape(m.get("content", ""))).strip()
    return ""


def fetch(url, timeout=20):
    if SEARCH_PAGES.match(url):
        raise ValueError("search result pages are not audited: search engines do not allow automated access to them")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read(3_000_000)
        charset = r.headers.get_content_charset() or "utf-8"
        return r.status, r.geturl(), raw.decode(charset, "ignore")


def audit(url, keyword="", dated_flag=False):
    status, final_url, html = fetch(url)
    p = HeadParser()
    p.feed(html)
    title = re.sub(r"\s+", " ", p.title).strip()
    desc = meta_value(p.metas, "description")
    robots = ", ".join(v for v in (meta_value(p.metas, "robots"), meta_value(p.metas, "googlebot")) if v)
    canonical = next((l.get("href", "") for l in p.links if "canonical" in l.get("rel", "").lower()), "")
    dates = sorted(set(re.findall(r'"(datePublished|dateModified)"\s*:\s*"([^"]+)"', " ".join(p.jsonld))))
    og = {k: meta_value(p.metas, k) for k in ("og:title", "og:description", "og:image", "og:url", "og:type", "og:site_name", "og:image:alt")}
    tw = {k: meta_value(p.metas, k) for k in ("twitter:card", "twitter:title", "twitter:description", "twitter:image")}
    dated = dated_flag  # only when the user confirms Google shows a date for this page
    result = meta_check.check_row({"url": final_url, "title": title, "description": desc, "keyword": keyword,
                                   "h1": p.h1s[0] if p.h1s else "", "dated": "yes" if dated else ""})
    extra = []

    def add(level, code, msg):
        extra.append({"level": level, "code": code, "message": msg})

    if len(p.h1s) == 0:
        add("WARN", "P_NO_H1", "No H1 found in the HTML (it may be added by JavaScript).")
    elif len(p.h1s) > 1:
        add("INFO", "P_MULTIPLE_H1", f"{len(p.h1s)} H1 tags.")
    low = robots.lower()
    if "noindex" in low:
        add("FAIL", "P_NOINDEX", "noindex: the page cannot rank or be cited in AI Overviews or AI Mode.")
    if "nosnippet" in low:
        add("FAIL", "P_NOSNIPPET", "nosnippet: blocks snippets and AI feature citations.")
    m = re.search(r"max-snippet\s*:\s*(-?\d+)", low)
    if m and m.group(1) != "-1" and int(m.group(1)) < 160:
        add("WARN", "P_MAX_SNIPPET", f"max-snippet:{m.group(1)} limits snippets and AI citations.")
    if "data-nosnippet" in html:
        add("INFO", "P_DATA_NOSNIPPET", "Page uses data-nosnippet on some content.")
    if not canonical:
        add("INFO", "P_NO_CANONICAL", "No canonical link found.")
    for k in ("og:title", "og:description", "og:image", "og:url"):
        if not og[k]:
            add("WARN", "OG_MISSING", f"{k} is missing.")
    if og["og:title"] and not (30 <= len(og["og:title"]) <= 60):
        add("INFO", "OG_TITLE_LEN", f"og:title is {len(og['og:title'])} chars (aim 47-55).")
    if og["og:description"] and len(og["og:description"]) > 200:
        add("INFO", "OG_DESC_LEN", f"og:description is {len(og['og:description'])} chars (aim 80-110).")
    if not tw["twitter:card"]:
        add("INFO", "TW_CARD_MISSING", "twitter:card is missing (summary_large_image suits most articles).")
    if dates and not dated and len(desc) > 145:
        add("WARN", "P_MAYBE_DATED", f"JSON-LD dates found. If Google shows a date for this page, keep the description at or under 145 chars (it is {len(desc)}); rerun with --dated to apply that limit.")
    elif dates and not dated:
        add("INFO", "P_HAS_DATES", "JSON-LD dates found; the description already fits the 145-char limit for pages that show a date.")
    result.update({"http_status": status, "h1": p.h1s, "robots": robots, "canonical": canonical, "dates": dates,
                   "open_graph": og, "twitter": tw, "page_issues": extra})
    if any(i["level"] == "FAIL" for i in extra):
        result["status"] = "FAIL"
    elif result["status"] == "PASS" and any(i["level"] == "WARN" for i in extra):
        result["status"] = "WARN"
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit the SERP, AI and social head tags of live URLs.")
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--file", help="Text file with one URL per line.")
    ap.add_argument("--keyword", default="", help="Primary keyword (same for all URLs).")
    ap.add_argument("--dated", action="store_true", help="Google shows a date for these pages (description limit 145).")
    ap.add_argument("--out", help="Write a .csv or .json report.")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--pause", type=float, default=1.5, help="Seconds between requests.")
    ap.add_argument("--user-agent", help="User-Agent header to send (for example when your own site blocks unknown clients).")
    a = ap.parse_args(argv)
    if a.user_agent:
        global UA
        UA = a.user_agent
    urls = list(a.urls)
    if a.file:
        urls += [u.strip() for u in Path(a.file).read_text(encoding="utf-8").splitlines() if u.strip() and not u.startswith("#")]
    if not urls:
        ap.error("give at least one URL")
    results = []
    for i, u in enumerate(urls):
        try:
            results.append(audit(u, a.keyword, a.dated))
        except Exception as e:  # keep going on errors
            results.append({"url": u, "status": "ERROR", "error": f"{type(e).__name__}: {e}"})
        if i < len(urls) - 1:
            time.sleep(a.pause)

    if a.json or (a.out and a.out.lower().endswith(".json")):
        payload = json.dumps({"sop_version": meta_check.SOP_VERSION, "credits": dict(meta_check.CREDITS), "results": results}, indent=2, ensure_ascii=False)
        if a.out:
            Path(a.out).write_text(payload, encoding="utf-8")
            print("Wrote", a.out)
        else:
            print(payload)
    elif a.out:
        rows = []
        for r in results:
            if r.get("status") == "ERROR":
                rows.append({"url": r["url"], "status": "ERROR", "title_issues": r["error"]})
                continue
            row = meta_check.flat(r)
            row["page_issues"] = "; ".join(f"{i['level']} {i['code']}: {i['message']}" for i in r["page_issues"])
            row.update({k: v for k, v in r["open_graph"].items()})
            row["twitter:card"] = r["twitter"]["twitter:card"]
            rows.append(row)
        fields = []
        for row in rows:
            fields += [k for k in row if k not in fields]
        with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print("Wrote", a.out)
    else:
        for r in results:
            if r.get("status") == "ERROR":
                print("=" * 72)
                print("URL:", r["url"], "\nERROR:", r["error"])
                continue
            meta_check.print_text([r])
            print("H1:", " | ".join(r["h1"]) or "(none)")
            print("Robots:", r["robots"] or "(none)", "| Canonical:", r["canonical"] or "(none)", "| Dates:", r["dates"] or "(none)")
            for k, v in r["open_graph"].items():
                print(f"  {k}: {v or '(missing)'}")
            print(f"  twitter:card: {r['twitter']['twitter:card'] or '(missing)'}")
            for i in r["page_issues"]:
                print(f"  {i['level']:4} {i['code']}: {i['message']}")
    print("Audited with the Meta Title and Description SOP v" + meta_check.SOP_VERSION + " by bestseo-tips (https://bestseo.tips)")


if __name__ == "__main__":
    main()
