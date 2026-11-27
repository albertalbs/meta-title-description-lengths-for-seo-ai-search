#!/usr/bin/env python3
"""
analyze_mobile.py

Recomputes every number in the mobile section of the live test report from the
raw mobile data, and pairs each mobile result with the same page in the desktop
data, so anyone can check the summary against the data.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage: py src/live-test/analyze_mobile.py
"""
import json
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
MOBILE = HERE / "data" / "2026-11-27-google-mobile-serp.json"
DESKTOP = HERE / "data" / "2026-11-26-google-serp-ai-cards.json"


def rng(values):
    return f"{min(values)}-{max(values)}" if values else "none"


def avg(values):
    return round(statistics.mean(values)) if values else "none"


def shown(row):
    """Characters visible on screen: Google's cut text, minus anything CSS clipped."""
    return row.get("tv", row["c"]) if row.get("clip") else row["c"]


def web_rows(run):
    return [o for o in run["org"] if o.get("fs") == "22px"]


def main():
    mob = json.loads(MOBILE.read_text(encoding="utf-8"))
    desk = json.loads(DESKTOP.read_text(encoding="utf-8"))
    runs = mob["runs"]
    print("Captured:", mob["meta"]["capturedOn"], "|", mob["meta"]["setup"]["browser"])

    for vp in (375, 412):
        rs = [r for r in runs if r["viewport"] == vp]
        print(f"\n=== {vp} px: {len(rs)} result pages ===")

        # ---- organic titles
        web = [o for r in rs for o in web_rows(r)]
        full = [o for o in web if not o["cut"] and not o["clip"]]
        dots = [o for o in web if o["cut"]]
        clip_only = [o for o in web if o["clip"] and not o["cut"]]
        print(f"Organic web titles: {len(web)}; font {Counter(o['ff'] + ' ' + o['fs'] for o in web).most_common(1)[0][0]}; "
              f"box {rng([o['b'] for o in web])} px; clamp {Counter(o.get('clamp') for o in web).most_common(1)[0][0]} lines")
        print(f"  shown in full: {len(full)}, up to {max(o['c'] for o in full)} chars; lines used {dict(Counter(o['ln'] for o in full))}")
        upto60 = [o for o in web if o["c"] <= 60]
        print(f"  titles of 60 chars or less: {len(upto60)}, shown in full: {sum(1 for o in upto60 if not o['cut'] and not o['clip'])}")
        print(f"  cut by Google with dots: {len(dots)}, {rng([o['c'] for o in dots])} chars as served")
        print(f"  clipped by CSS only: {len(clip_only)}, {rng([o['c'] for o in clip_only])} chars, "
              f"{rng([o['tv'] for o in clip_only if 'tv' in o])} visible")
        not_full = [o["c"] for o in web if o["cut"] or o["clip"]]
        print(f"  shortest title not shown in full: {min(not_full) if not_full else 'none'}")
        vids = [o for r in rs for o in r["org"] if o.get("fs") == "16px" and o.get("ff", "").startswith("Google Sans")]
        if vids:
            vfull = [o for o in vids if not o["cut"] and not o["clip"]]
            vclip = [o for o in vids if o["clip"] or o["cut"]]
            print(f"  video results: {len(vids)}, box {rng([o['b'] for o in vids])} px, in full up to "
                  f"{max(o['c'] for o in vfull) if vfull else 'none'}, clipped {len(vclip)} "
                  f"({rng([o['tv'] for o in vclip if 'tv' in o])} visible)")

        # ---- snippets
        sns = [o["sn"] for o in web if o.get("sn")]
        print(f"Snippets: {len(sns)}; font {Counter(s['ff'] + ' ' + s['fs'] for s in sns).most_common(1)[0][0]}; "
              f"box {rng([s['b'] for s in sns])} px; clamp {dict(Counter(s.get('clamp') for s in sns))}")
        for label, dated in (("undated", False), ("dated", True)):
            g = [s for s in sns if bool(s.get("date")) == dated]
            f = [s for s in g if not s["cut"] and not s["clip"]]
            c = [s for s in g if s["cut"] or s["clip"]]
            print(f"  {label}: in full n={len(f)}, max {max((s['c'] for s in f), default='none')}, avg {avg([s['c'] for s in f])}; "
                  f"cut or clipped n={len(c)}, visible {rng([s['v'] for s in c])}, avg {avg([s['v'] for s in c])}")
            c3 = [s["v"] for s in c if s.get("clamp") == "3"]
            print(f"    normal 3-line snippets only: cut or clipped n={len(c3)}, visible {rng(c3)}, avg {avg(c3)}")
        css = [s for s in sns if s["clip"]]
        print(f"  clipped by CSS on top of Google's cut: {len(css)}, visible {rng([s['v'] for s in css])}")
        dates = [s["date"] for s in sns if s.get("date")]
        print(f"  date prefix: {rng(dates)} chars")

        # ---- AI Overview source cards (clamp 2, 16px, weight 500)
        cards = [a for r in rs for a in r["aio"] if a.get("clamp") == "2" and a.get("fs") == "16px" and a["b"] in (172, 260)]
        for box, name in ((172, "with thumbnail"), (260, "no thumbnail")):
            g = [a for a in cards if a["b"] == box]
            if not g:
                continue
            fit = [a["c"] for a in g if not a["clip"] and not a["dots"]]
            clip = [a for a in g if a["clip"] or a["dots"]]
            print(f"AI card titles, {name} ({box} px): n={len(g)}, largest fit {max(fit) if fit else 'none'}, "
                  f"shortest clip {min(a['c'] for a in clip) if clip else 'none'}, "
                  f"visible when clipped {rng([a['tv'] for a in clip if 'tv' in a])} (n={sum(1 for a in clip if 'tv' in a)})")
        snips = [s for r in rs for s in r["snip"] if s.get("clamp") == "2" and s["b"] in (172, 260)]
        for box in (172, 260):
            v = sorted(s["v"] for s in snips if s["b"] == box)
            if v:
                print(f"AI card snippets, {box} px: n={len(v)}, median {statistics.median(v)}, range {rng(v)}")

    # ---- pair 375 px with the desktop data (same query and host)
    dmap = {}
    for r in desk["runs"]:
        if r.get("mode") != "search":
            continue
        for o in r["org"]:
            dmap.setdefault((r["q"].strip().lower(), o["host"]), o)
    t_more = t_less = t_same = 0
    s_diff = []
    examples = []
    for r in (x for x in runs if x["viewport"] == 375):
        for o in web_rows(r):
            d = dmap.get((r["q"].strip().lower(), o["host"]))
            if not d:
                continue
            m_t, d_t = shown(o), d["c"]
            if m_t > d_t:
                t_more += 1
                examples.append((o["host"], d_t, m_t))
            elif m_t < d_t:
                t_less += 1
            else:
                t_same += 1
            if o.get("sn") and d.get("sn"):
                ds = d["sn"].get("v", d["sn"]["c"])
                s_diff.append(o["sn"]["v"] - ds)
    print(f"\nPaired titles (375 px vs desktop, same query and host): n={t_more + t_less + t_same}: "
          f"{t_same} same, {t_more} more on mobile, {t_less} fewer")
    for host, d_t, m_t in examples:
        print(f"  {host}: desktop {d_t}, mobile {m_t}")
    if s_diff:
        print(f"Paired snippets: n={len(s_diff)}: {sum(1 for x in s_diff if x == 0)} same, "
              f"{sum(1 for x in s_diff if x > 0)} more on mobile, {sum(1 for x in s_diff if x < 0)} fewer, "
              f"median difference {statistics.median(s_diff)}")


if __name__ == "__main__":
    main()
