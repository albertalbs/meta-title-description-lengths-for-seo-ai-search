#!/usr/bin/env python3
"""
analyze.py

Recomputes every number in the live test report from the raw data file, so
anyone can check the summary against the data.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage: py src/live-test/analyze.py [src/live-test/data/2026-11-26-google-serp-ai-cards.json]
"""
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = HERE / "data" / "2026-11-26-google-serp-ai-cards.json"


def card_type(box):
    if 225 <= box <= 262:
        return "web page (square thumbnail)"
    if 190 <= box <= 212:
        return "video (wide thumbnail)"
    if 300 <= box <= 340:
        return "no thumbnail"
    return "short title (box shrinks to text)"


def rng(values):
    return f"{min(values)}-{max(values)}" if values else "none"


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    data = json.loads(path.read_text(encoding="utf-8"))
    runs = data["runs"]
    search = [r for r in runs if r["mode"] == "search"]
    aimode = [r for r in runs if r["mode"] == "aimode"]
    print(f"Data: {path.name} | captured {data.get('capturedOn', 'n/a')} | {data.get('setup', 'n/a')}")
    print(f"Search queries: {len(search)} | AI Mode queries: {len(aimode)}")

    org = [o for r in search for o in r["org"]]
    full = [o for o in org if not o["cut"]]
    cut = [o for o in org if o["cut"]]
    fonts = Counter(f"{o['fs']} {o['ff']}" for o in org)
    print(f"\nORGANIC TITLES: {len(org)} | fonts {dict(fonts)}")
    print(f"  shown in full: {len(full)} | chars {rng([o['c'] for o in full])} | Arial 20 px max {max(o['a20'] for o in full)} | on screen max {max(o['w'] for o in full)}")
    print(f"  cut by Google: {len(cut)} | chars {rng([o['c'] for o in cut])} | Arial 20 px {rng([o['a20'] for o in cut])} | on screen {rng([o['w'] for o in cut])}")

    sn = [o["sn"] for o in org if o.get("sn")]
    groups = {
        "undated, shown in full": [s for s in sn if not s["date"] and not s["cut"]],
        "undated, cut by Google": [s for s in sn if not s["date"] and s["cut"]],
        "dated, shown in full": [s for s in sn if s["date"] and not s["cut"]],
        "dated, cut by Google": [s for s in sn if s["date"] and s["cut"]],
    }
    print(f"\nSNIPPETS: {len(sn)} | fonts {dict(Counter(s['fs'] + ' ' + s['ff'] + ' box ' + str(s['b']) for s in sn))}")
    for name, g in groups.items():
        if g:
            print(f"  {name}: {len(g)} | chars {rng([s['c'] for s in g])} (avg {round(statistics.mean(s['c'] for s in g))}) | Arial 14 px {rng([s['a14'] for s in g])}")
    print(f"  date prefix lengths: {sorted(set(s['date'] for s in sn if s['date']))}")

    for label, rs in (("AI OVERVIEW CARDS", search), ("AI MODE CARDS", aimode)):
        cards = [c for r in rs for c in r["aio"]]
        print(f"\n{label}: {len(cards)} | clipped by CSS {sum(c['clip'] for c in cards)} | cut by Google {sum(c['dots'] for c in cards)}")
        for t in ("web page (square thumbnail)", "video (wide thumbnail)", "no thumbnail", "short title (box shrinks to text)"):
            g = [c for c in cards if card_type(c["b"]) == t]
            if not g:
                continue
            fits = [c for c in g if not c["clip"]]
            clips = [c for c in g if c["clip"]]
            fit = sorted(c["c"] for c in fits)
            boxes = sorted(set(c["b"] for c in g))
            line = f"  {t}: {len(g)} | boxes {boxes[0]}-{boxes[-1]} px"
            if fits:
                longest = max(fits, key=lambda c: (c["c"], c["w"]))
                widest = max(fits, key=lambda c: c["w"])
                line += (f" | longest fit {longest['c']} chars ({longest['w']} px), widest fit {widest['w']} px ({widest['c']} chars),"
                         f" 90% of fits <= {fit[int(len(fit) * 0.9) - 1 if len(fit) > 1 else 0]} chars")
            if clips:
                shortest = min(clips, key=lambda c: (c["c"], c["w"]))
                narrowest = min(clips, key=lambda c: c["w"])
                line += (f" | shortest clip {shortest['c']} chars ({shortest['w']} px),"
                         f" narrowest clip {narrowest['w']} px ({narrowest['c']} chars)")
            print(line)

    snips = [s for r in runs for s in r["snip"] if s["c"] > s["v"] + 3]
    if snips:
        vis = sorted(s["v"] for s in snips)
        print(f"\nAI CARD SNIPPETS (truncated ones): {len(snips)} | visible chars min {vis[0]}, median {statistics.median(vis)}, max {vis[-1]}")
        web = sorted(s["v"] for s in snips if 225 <= s["b"] <= 262)
        if web:
            print(f"  in web page cards: {len(web)} | median {statistics.median(web)} | range {web[0]}-{web[-1]}")


if __name__ == "__main__":
    main()
