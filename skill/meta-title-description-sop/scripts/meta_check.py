#!/usr/bin/env python3
"""
meta_check.py

Checks meta titles and meta descriptions against the Meta Title and Meta
Description SOP (v1.0.0): length in characters, width in pixels, Zone 1 text,
keyword use, punctuation and duplicates.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage
  py meta_check.py --title "..." --description "..." [--keyword "..."] [--h1 "..."] [--dated] [--video]
  py meta_check.py --csv crawl.csv [--out report.csv | report.xlsx | report.json]
  py meta_check.py --title "..." --json

CSV input: column names are matched loosely, so Screaming Frog exports work
(Address, Title 1, Meta Description 1, H1-1). Optional columns: keyword,
dated (yes/no), video (yes/no).

Only the Python standard library is needed. openpyxl is used for .xlsx output
when it is installed.
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

SOP_VERSION = "1.0.0"
CREDITS = [
    ("Prepared with", "Meta Title and Description SOP v" + SOP_VERSION),
    ("Author", "Albert Adaikkalam (bestseo-tips)"),
    ("Website", "https://bestseo.tips"),
    ("LinkedIn", "https://www.linkedin.com/in/albertalbs/"),
    ("License", "Apache 2.0 for code, CC BY 4.0 for SOP text. Keep this credit when you share the output."),
]

RULES = {
    "title_aim": (50, 55),
    "title_aim_video": (48, 52),
    "title_max": 60,
    "title_min": 30,
    "title_zone1": 48,
    "title_px_safe": 560,
    "title_px_max": 600,
    "desc_aim": (145, 155),
    "desc_max": 160,
    "desc_aim_dated": (130, 145),
    "desc_max_dated": 145,
    "desc_min": 70,
    "desc_zone1": 115,
    "desc_ai_core": 80,
    "keyword_first_words": 5,
}

# Arial advance widths in units of 1/1000 em (identical to the Helvetica core
# metrics). Checked against Arial on Windows. Title width is measured at
# 20 px and description width at 14 px.
_ASCII = (
    "278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 "
    "556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 "
    "1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 "
    "667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 "
    "333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 "
    "556 556 333 500 278 556 500 722 500 500 500 334 260 334 584"
)
WIDTHS = {32 + i: int(w) for i, w in enumerate(_ASCII.split())}
WIDTHS.update({
    0x00A0: 278, 0x2013: 556, 0x2014: 1000, 0x2026: 1000, 0x2018: 222,
    0x2019: 222, 0x201C: 333, 0x201D: 333, 0x2022: 350, 0x00B7: 333,
    0x00A9: 737, 0x00AE: 737, 0x2122: 1000, 0x00D7: 584, 0x20AC: 556,
    0x00A3: 556, 0x2713: 830, 0x2714: 830,
})

STOPWORDS = set("a an and are as at be by for from how in into is it of on or the to what when why with your you".split())


def char_width(ch):
    cp = ord(ch)
    if cp in WIDTHS:
        return WIDTHS[cp]
    if unicodedata.category(ch).startswith("M") or cp in (0xFE0F, 0x200D):
        return 0
    base = unicodedata.normalize("NFD", ch)[0]
    if base != ch and ord(base) in WIDTHS:
        return WIDTHS[ord(base)]
    if is_emoji(ch):
        return 1172
    if unicodedata.east_asian_width(ch) in ("W", "F"):
        return 1000
    return 556


def px(text, size):
    return round(sum(char_width(c) for c in text) * size / 1000.0, 1)


def is_emoji(ch):
    cp = ord(ch)
    return cp >= 0x1F000 or 0x2600 <= cp <= 0x27BF or 0x2B00 <= cp <= 0x2BFF


def zone(text, n):
    if len(text) <= n:
        return text
    cut = text[:n]
    space = cut.rfind(" ")
    return cut[:space] if space > n * 0.6 else cut


def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


def count_phrase(text, phrase):
    if not phrase:
        return 0
    return len(re.findall(r"(?<![a-z0-9])" + re.escape(phrase.lower()) + r"(?![a-z0-9])", text.lower()))


def check_title(title, keyword="", h1="", video=False):
    issues = []
    t = (title or "").strip()
    n = len(t)
    width = px(t, 20)
    lo, hi = RULES["title_aim_video"] if video else RULES["title_aim"]

    def add(level, code, msg):
        issues.append({"level": level, "code": code, "message": msg})

    if not t:
        add("FAIL", "T_MISSING", "Title is missing.")
        return {"chars": 0, "px_arial20": 0, "zone1": "", "issues": issues}
    if n > RULES["title_max"]:
        add("FAIL", "T_TOO_LONG", f"{n} chars. Keep it at or under {RULES['title_max']}.")
    elif n > hi:
        add("WARN", "T_ABOVE_AIM", f"{n} chars. Aim for {lo}-{hi}{' (video page)' if video else ''}.")
    elif n < RULES["title_min"]:
        add("FAIL", "T_TOO_SHORT", f"{n} chars. Very short titles get rewritten; use at least {RULES['title_min']}.")
    elif n < lo:
        add("INFO", "T_BELOW_AIM", f"{n} chars. Room for a concrete outcome, number or year (aim {lo}-{hi}).")
    if width > RULES["title_px_max"]:
        add("FAIL", "T_PX_OVER", f"{width} px in Arial 20 px. Google will likely cut it (budget about {RULES['title_px_max']} px).")
    elif width > RULES["title_px_safe"]:
        add("WARN", "T_PX_TIGHT", f"{width} px in Arial 20 px. Close to the cut point; prefer under {RULES['title_px_safe']} px.")
    if "[" in t or "]" in t:
        add("FAIL", "T_BRACKETS", "Square brackets raise the rewrite rate. Use parentheses if you need a modifier.")
    pipes = t.count("|")
    if pipes > 1:
        add("FAIL", "T_STACKED_PIPES", "More than one pipe. Use one hyphen or colon inside the title; a pipe only before an end brand.")
    elif pipes == 1 and len(t.split("|")[-1].strip()) > 25:
        add("WARN", "T_PIPE_INSIDE", "Pipe used inside the title. Use a hyphen or colon; keep the pipe for an end brand only.")
    if any(is_emoji(c) for c in t):
        add("FAIL", "T_EMOJI", "Emoji, check mark or decorative symbol found. Remove it.")
    if chr(0x2014) in t or chr(0x2013) in t:
        add("WARN", "T_LONG_DASH", "Use a plain hyphen or a colon as the separator.")
    seps = len(re.findall(r" [-|:] | [" + chr(0x2013) + chr(0x2014) + r"] |: ", t))
    if seps > 2:
        add("WARN", "T_MANY_SEPARATORS", f"{seps} separators. One hyphen or colon (plus an optional end brand) reads cleaner.")
    letters = [c for c in t if c.isalpha()]
    if len(letters) >= 10 and sum(c.isupper() for c in letters) / len(letters) > 0.7:
        add("FAIL", "T_ALL_CAPS", "Mostly capital letters. Use sentence case or Title Case.")
    if t.endswith(".") and not t.endswith("..."):
        add("FAIL", "T_TRAILING_PERIOD", "Remove the full stop at the end.")
    if keyword:
        k = count_phrase(t, keyword)
        if k == 0:
            add("WARN", "T_KEYWORD_MISSING", f"Primary keyword '{keyword}' not found as an exact phrase.")
        else:
            pos = t.lower().find(keyword.lower())
            before = len(t[:pos].split())
            if before >= RULES["keyword_first_words"]:
                add("WARN", "T_KEYWORD_LATE", f"Keyword starts after word {before}. Put it in the first 3-5 words.")
            if pos + len(keyword) > RULES["title_zone1"]:
                add("FAIL", "T_KEYWORD_OUTSIDE_ZONE1", "Keyword ends after char 48, outside Zone 1.")
            if k > 1:
                add("WARN", "T_KEYWORD_REPEAT", f"Keyword used {k} times. Use it once.")
    if h1:
        tw, hw = set(words(t)), set(words(h1))
        if hw:
            overlap = len(tw & hw) / len(hw)
            if overlap < 0.5:
                add("WARN", "T_H1_MISMATCH", f"Only {round(overlap * 100)}% of H1 words appear in the title. Align the topic and main words.")
    return {"chars": n, "px_arial20": width, "zone1": zone(t, RULES["title_zone1"]), "issues": issues}


def check_description(desc, keyword="", dated=False):
    issues = []
    d = (desc or "").strip()
    n = len(d)
    lo, hi = RULES["desc_aim_dated"] if dated else RULES["desc_aim"]
    mx = RULES["desc_max_dated"] if dated else RULES["desc_max"]

    def add(level, code, msg):
        issues.append({"level": level, "code": code, "message": msg})

    if not d:
        add("FAIL", "D_MISSING", "Meta description is missing. Google will pick page text, and Bing may treat the page as weaker.")
        return {"chars": 0, "px_arial14": 0, "zone1": "", "ai_core": "", "issues": issues}
    if n > mx:
        add("FAIL", "D_TOO_LONG", f"{n} chars. Keep it at or under {mx}{' for a page that shows a date' if dated else ''}.")
    elif n > hi:
        add("WARN", "D_ABOVE_AIM", f"{n} chars. Aim for {lo}-{hi}.")
    elif n < RULES["desc_min"]:
        add("FAIL", "D_TOO_SHORT", f"{n} chars. Use at least {RULES['desc_min']}.")
    elif n < lo:
        add("INFO", "D_BELOW_AIM", f"{n} chars. Room for a related keyword or a next step (aim {lo}-{hi}).")
    if '"' in d:
        add("WARN", "D_DOUBLE_QUOTES", "Raw double quotes can break the HTML attribute. Use single quotes or &quot;.")
    if any(is_emoji(c) for c in d):
        add("WARN", "D_EMOJI", "Emoji or decorative symbol found. Google may drop it and it looks spammy.")
    if keyword:
        k = count_phrase(d, keyword)
        if k == 0:
            add("WARN", "D_KEYWORD_MISSING", f"Keyword '{keyword}' not found. Use it once in natural words in the first 115 chars.")
        else:
            if d.lower().find(keyword.lower()) + len(keyword) > RULES["desc_zone1"]:
                add("WARN", "D_KEYWORD_LATE", "Keyword appears after char 115 (outside Zone 1).")
            if k > 2:
                add("FAIL", "D_KEYWORD_STUFFING", f"Keyword used {k} times. Once is enough, twice at most.")
    if not re.search(r"\d", d[: RULES["desc_zone1"]]):
        add("INFO", "D_NO_PROOF", "No number in the first 115 chars. A number, sample size or time frame makes a good proof point.")
    return {
        "chars": n,
        "px_arial14": px(d, 14),
        "zone1": zone(d, RULES["desc_zone1"]),
        "ai_core": zone(d, RULES["desc_ai_core"]),
        "issues": issues,
    }


def status(issues):
    levels = {i["level"] for i in issues}
    return "FAIL" if "FAIL" in levels else "WARN" if "WARN" in levels else "PASS"


def truthy(v):
    return str(v or "").strip().lower() in ("1", "y", "yes", "true", "dated", "video")


COLUMN_ALIASES = {
    "url": ["url", "address", "page", "landing page", "page url"],
    "title": ["title", "title 1", "meta title", "page title", "title tag"],
    "description": ["description", "meta description", "meta description 1", "meta desc"],
    "h1": ["h1", "h1-1", "h1 1", "heading 1"],
    "keyword": ["keyword", "primary keyword", "targeting keyword", "focus keyword", "target keyword"],
    "dated": ["dated", "shows date", "date shown"],
    "video": ["video", "is video"],
}


def map_columns(header):
    lower = {h.strip().lower(): h for h in header}
    found = {}
    for key, names in COLUMN_ALIASES.items():
        for name in names:
            if name in lower:
                found[key] = lower[name]
                break
    return found


def check_row(row):
    t = check_title(row.get("title", ""), row.get("keyword", ""), row.get("h1", ""), truthy(row.get("video")))
    d = check_description(row.get("description", ""), row.get("keyword", ""), truthy(row.get("dated")))
    return {"url": row.get("url", ""), "title": row.get("title", ""), "description": row.get("description", ""), "title_check": t, "description_check": d,
            "status": status(t["issues"] + d["issues"])}


def add_duplicates(results):
    for field, code in (("title", "T_DUPLICATE"), ("description", "D_DUPLICATE")):
        seen = {}
        for r in results:
            v = (r[field] or "").strip().lower()
            if v:
                seen.setdefault(v, []).append(r)
        for group in seen.values():
            if len(group) > 1:
                for r in group:
                    target = r["title_check" if field == "title" else "description_check"]
                    target["issues"].append({"level": "FAIL", "code": code, "message": f"Same {field} on {len(group)} URLs."})
                    r["status"] = "FAIL"


def flat(r):
    t, d = r["title_check"], r["description_check"]
    return {
        "url": r["url"], "status": r["status"],
        "title": r["title"], "title_chars": t["chars"], "title_px_arial20": t["px_arial20"], "title_zone1": t["zone1"],
        "title_issues": "; ".join(f"{i['level']} {i['code']}: {i['message']}" for i in t["issues"]),
        "description": r["description"], "description_chars": d["chars"], "description_px_arial14": d["px_arial14"],
        "description_zone1": d["zone1"], "description_ai_core": d["ai_core"],
        "description_issues": "; ".join(f"{i['level']} {i['code']}: {i['message']}" for i in d["issues"]),
    }


def write_output(results, out):
    rows = [flat(r) for r in results]
    p = Path(out)
    if p.suffix.lower() == ".json":
        p.write_text(json.dumps({"sop_version": SOP_VERSION, "credits": dict(CREDITS), "results": results}, indent=2, ensure_ascii=False), encoding="utf-8")
    elif p.suffix.lower() == ".xlsx":
        try:
            from openpyxl import Workbook
        except ImportError:
            sys.exit("openpyxl is not installed; use a .csv or .json output instead.")
        wb = Workbook()
        ws = wb.active
        ws.title = "Meta Check"
        ws.append(list(rows[0].keys()) if rows else ["no rows"])
        for r in rows:
            ws.append(list(r.values()))
        cr = wb.create_sheet("Credits")
        for k, v in CREDITS:
            cr.append([k, v])
        wb.save(p)
    else:
        with p.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["url"])
            w.writeheader()
            w.writerows(rows)
    return p


def print_text(results):
    for r in results:
        t, d = r["title_check"], r["description_check"]
        print("=" * 72)
        if r["url"]:
            print("URL:", r["url"])
        print(f"STATUS: {r['status']}")
        print(f"Title ({t['chars']} chars, {t['px_arial20']} px Arial 20): {r['title']}")
        print(f"  Zone 1: {t['zone1']}")
        for i in t["issues"]:
            print(f"  {i['level']:4} {i['code']}: {i['message']}")
        print(f"Description ({d['chars']} chars, {d['px_arial14']} px Arial 14): {r['description']}")
        if d["chars"]:
            print(f"  First 80 (AI cards): {d['ai_core']}")
            print(f"  Zone 1 (115): {d['zone1']}")
        for i in d["issues"]:
            print(f"  {i['level']:4} {i['code']}: {i['message']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check meta titles and descriptions against the Meta Title and Description SOP.")
    ap.add_argument("--title", default="")
    ap.add_argument("--description", default="")
    ap.add_argument("--keyword", default="")
    ap.add_argument("--h1", default="")
    ap.add_argument("--dated", action="store_true", help="The page shows a date in Google results.")
    ap.add_argument("--video", action="store_true", help="Video page (narrower AI card).")
    ap.add_argument("--csv", help="Input CSV (one row per URL).")
    ap.add_argument("--out", help="Output file: .csv, .json or .xlsx")
    ap.add_argument("--json", action="store_true", help="Print JSON to stdout.")
    a = ap.parse_args(argv)

    if a.csv:
        with open(a.csv, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            cols = map_columns(reader.fieldnames or [])
            if "title" not in cols and "description" not in cols:
                sys.exit("Could not find a title or description column. Found: " + ", ".join(reader.fieldnames or []))
            rows = [{k: (raw.get(c) or "") for k, c in cols.items()} for raw in reader]
        results = [check_row(r) for r in rows]
        add_duplicates(results)
    else:
        if not (a.title or a.description):
            ap.error("give --title and/or --description, or --csv")
        results = [check_row({"title": a.title, "description": a.description, "keyword": a.keyword, "h1": a.h1,
                              "dated": "yes" if a.dated else "", "video": "yes" if a.video else ""})]

    if a.out:
        p = write_output(results, a.out)
        counts = {s: sum(r["status"] == s for r in results) for s in ("PASS", "WARN", "FAIL")}
        print(f"Wrote {p} ({len(results)} rows: {counts['PASS']} pass, {counts['WARN']} warn, {counts['FAIL']} fail)")
    elif a.json:
        print(json.dumps({"sop_version": SOP_VERSION, "results": results}, indent=2, ensure_ascii=False))
    else:
        print_text(results)
    print("Checked with the Meta Title and Description SOP v" + SOP_VERSION + " by bestseo-tips (https://bestseo.tips)")


if __name__ == "__main__":
    main()
