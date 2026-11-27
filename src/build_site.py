#!/usr/bin/env python3
"""
build_site.py

Builds docs/index.html (the GitHub Pages site) from the repository markdown
(SOP, research v1, live test, research v2, SKILL.md, README, CONTRIBUTING,
CHANGELOG, LICENSE-CONTENT, NOTICE) plus the page template, CSS, script and
chart widgets in src/site/. Every line of those markdown files lands on the
page; the interactive parts (meta lab, charts, filters) come from src/site/.

After building it checks the output and exits with code 1, without writing,
when it finds:
  - off-topic words this project keeps out of the repository, or
  - literal en or em dashes, arrows, check marks, the single-character
    ellipsis or invisible characters.

The measured numbers for the charts live in one object, MEASURED, at the top
of src/site/app.js. Update it after a new live test.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage: py src/build_site.py            (python3 on Mac and Linux)
       py src/build_site.py --check    build in memory and run the checks only
"""
import html
import os
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT
HERE = ROOT / "src" / "site"
GH_BLOB = "https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/"
GH_TREE = "https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/tree/main/"

DOCS = {
    "sop/meta-title-description-sop.md": "sop",
    "research/research-v1.md": "research",
    "research/live-tests/2026-11-google-serp-aio-ai-mode.md": "live",
    "research/research-v2.md": "v2",
    "skill/meta-title-description-sop/SKILL.md": "skill",
    "README.md": "readme",
    "CONTRIBUTING.md": "contributing",
    "LICENSE-CONTENT.md": "license",
    "CHANGELOG.md": "changelog",
    "INSTALL.md": "install",
}
# README sections are routed to page parts; these anchors map README headings to page ids
README_ROUTES = {
    "why-this-exists": "about",
    "what-makes-this-different": "about",
    "what-is-inside": "repo",
    "key-findings-in-one-minute": "about",
    "use-the-agent-skill-to-automate-your-seo-workflow": "skill",
    "repository-structure": "repo",
    "versioning": "repo",
    "license-and-credits": "license",
    "disclaimer": "license",
}

LEVELS = ["Official", "Measured", "Study", "Tool", "Community", "Model"]


def slug(text):
    t = re.sub(r"<[^>]+>", "", text)
    t = re.sub(r"[`*_]", "", t)
    t = t.strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


class Ctx:
    def __init__(self, path, prefix):
        self.path = path
        self.prefix = prefix
        self.headings = []  # (level, id, text)


def resolve(href, ctx):
    if re.match(r"^(https?:|mailto:)", href):
        return href, True
    if href.startswith("#"):
        return "#" + ctx.prefix + "-" + href[1:], False
    path, _, anchor = href.partition("#")
    base = posixpath.dirname(ctx.path)
    full = posixpath.normpath(posixpath.join(base, path)) if path else ctx.path
    if full in DOCS:
        pid = DOCS[full]
        return "#" + (pid + "-" + anchor if anchor else pid), False
    if path.endswith("/") or "." not in posixpath.basename(full):
        return GH_TREE + full.rstrip("/") + "/", True
    return GH_BLOB + full, True


def inline(text, ctx):
    store = []

    def keep(s):
        store.append(s)
        return "\x00%d\x00" % (len(store) - 1)

    text = text.replace("\\|", "|")
    text = re.sub(r"`([^`]+)`", lambda m: keep("<code>" + html.escape(m.group(1), quote=False) + "</code>"), text)
    text = html.escape(text, quote=False)

    def link(m):
        label, href = m.group(1), html.unescape(m.group(2))
        url, ext = resolve(href, ctx)
        attrs = ' target="_blank" rel="noopener"' if ext else ""
        return keep('<a href="%s"%s>%s</a>' % (html.escape(url), attrs, label))

    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)  # drop images (badges)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)

    def auto(m):
        url = m.group(0)
        trail = ""
        while url and url[-1] in ".,;:)":
            trail = url[-1] + trail
            url = url[:-1]
        u = html.unescape(url)
        return keep('<a href="%s" target="_blank" rel="noopener" class="raw-url">%s</a>' % (html.escape(u), url)) + trail

    text = re.sub(r"https?://[^\s<>\"]+", auto, text)

    def refs(m):
        inner = re.sub(r"R(\d+)", lambda r: '<a href="#ref-r%s" class="ref-link">R%s</a>' % (r.group(1), r.group(1)), m.group(1))
        return keep("[" + inner + "]")

    text = re.sub(r"\[(R\d+(?:,\s*R\d+)*)\]", refs, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\*\w])\*(?![\s*])(.+?)(?<![\s*])\*(?![\*\w])", r"<em>\1</em>", text)
    # evidence-level chips: <em>(Official ...)</em>
    def chip(m):
        inner = m.group(1)
        first = re.match(r"\((\w+)", inner)
        lvl = first.group(1) if first and first.group(1) in LEVELS else "Other"
        return '<span class="ev" data-level="%s">%s</span>' % (lvl.lower(), inner)
    text = re.sub(r"<em>(\((?:%s)[^<]*\))</em>" % "|".join(LEVELS), chip, text)
    for _ in range(3):
        text = re.sub(r"\x00(\d+)\x00", lambda m: store[int(m.group(1))], text)
    return text


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells, cur, in_code, i = [], "", False, 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if c == "`":
            in_code = not in_code
        if c == "|" and not in_code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += c
        i += 1
    cells.append(cur.strip())
    return cells


def table_html(header, rows, ctx, hooks):
    for hook in hooks:
        out = hook(header, rows, ctx)
        if out is not None:
            return out
    h = "".join("<th scope=\"col\">%s</th>" % inline(c, ctx) for c in header)
    body = ""
    for r in rows:
        r = r + [""] * (len(header) - len(r))
        body += "<tr>" + "".join("<td>%s</td>" % inline(c, ctx) for c in r[: len(header)]) + "</tr>"
    empty_head = all(not c for c in header)
    thead = "" if empty_head else "<thead><tr>%s</tr></thead>" % h
    cls = "kv" if empty_head else ""
    return '<div class="table-wrap"><table class="%s">%s<tbody>%s</tbody></table></div>' % (cls, thead, body)


LIST_RE = re.compile(r"^(\s*)([*-]|\d+\.)\s+(.*)$")


def parse_list(lines, start, ctx):
    """Parse a (possibly nested) list starting at lines[start]. Returns (html, next_index)."""
    m = LIST_RE.match(lines[start])
    indent = len(m.group(1))
    ordered = m.group(2)[0].isdigit()
    items = []
    i = start
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            # blank line: continue list only if next non-blank is a list item at same indent
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                mj = LIST_RE.match(lines[j])
                if mj and len(mj.group(1)) == indent and (mj.group(2)[0].isdigit()) == ordered:
                    i = j
                    continue
            break
        mm = LIST_RE.match(line)
        cur_indent = len(line) - len(line.lstrip())
        if mm and cur_indent == indent:
            items.append([mm.group(3), ""])
            i += 1
            continue
        if mm and cur_indent > indent and items:
            sub, i = parse_list(lines, i, ctx)
            items[-1][1] += sub
            continue
        if cur_indent > indent and items and not mm:
            items[-1][0] += " " + line.strip()
            i += 1
            continue
        break
    tag = "ol" if ordered else "ul"
    out = "<%s>" % tag + "".join("<li>%s%s</li>" % (inline(t, ctx), sub) for t, sub in items) + "</%s>" % tag
    return out, i


def convert(md, ctx, hooks=(), base_level=1, inserts=None, skip_h1=False):
    inserts = inserts or {}
    lines = md.replace("\r\n", "\n").split("\n")
    out = []
    i = 0
    para = []

    def flush():
        if para:
            text = " ".join(para)
            # "*As of 27 Nov 2026.*" on its own line: a small date note under a heading
            m = re.fullmatch(r"\*(As of [^*]+)\*", text.strip())
            if m:
                out.append('<p class="asof">%s</p>' % inline(m.group(1), ctx))
            else:
                out.append("<p>%s</p>" % inline(text, ctx))
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush()
            i += 1
            continue
        if s.startswith("<!--"):
            flush()
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            code = html.escape("\n".join(buf), quote=False)
            out.append('<div class="code-wrap"><pre class="code" data-lang="%s"><code>%s</code></pre></div>' % (html.escape(lang), code))
            continue
        hm = re.match(r"^(#{1,6})\s+(.*)$", s)
        if hm:
            flush()
            level = len(hm.group(1))
            text = hm.group(2).strip()
            hid = ctx.prefix + "-" + slug(text)
            if level == 1 and skip_h1:
                i += 1
                continue
            if hid in inserts:
                out.append(inserts.pop(hid))
            hl = min(6, level + base_level)
            ctx.headings.append((level, hid, re.sub(r"[`*]", "", text)))
            out.append('<h%d id="%s">%s<a class="anchor" href="#%s" aria-label="Link to this section">#</a></h%d>' % (hl, hid, inline(text, ctx), hid, hl))
            i += 1
            continue
        if re.match(r"^-{3,}$", s):
            flush()
            out.append("<hr>")
            i += 1
            continue
        if s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(buf), ctx))
            continue
        if s.startswith("|"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                buf.append(lines[i])
                i += 1
            header = split_row(buf[0])
            rows = [split_row(r) for r in buf[2:]] if len(buf) > 1 and re.match(r"^\|?\s*:?-", buf[1].strip()) else [split_row(r) for r in buf[1:]]
            out.append(table_html(header, rows, ctx, hooks))
            continue
        if LIST_RE.match(line):
            flush()
            h, i = parse_list(lines, i, ctx)
            out.append(h)
            continue
        para.append(s)
        i += 1
    flush()
    for hid, block in inserts.items():  # inserts whose heading never came
        out.append(block)
    return "\n".join(out)


# ---------------------------------------------------------------- hooks

def hook_checklist(header, rows, ctx):
    if len(header) == 3 and header[0] == "#" and header[1] == "Check":
        items = ""
        for r in rows:
            n, check, rule = r[0], r[1], r[2]
            cid = "gate-%s" % n
            items += ('<li><input type="checkbox" id="%s" data-gate="%s"><label for="%s"><span class="gate-n">%s</span>'
                      '<span class="gate-text"><strong>%s.</strong> %s</span></label></li>') % (cid, n, cid, n, inline(check, ctx), inline(rule, ctx))
        return ('<div class="checklist" id="gate"><div class="checklist-head"><p class="checklist-progress" id="gate-progress" aria-live="polite">0 of %d checks done</p>'
                '<button type="button" class="btn btn-quiet" id="gate-reset">Clear all</button></div><ol class="gate-list">%s</ol>'
                '<p class="note">Ticks are saved in this browser only, so you can work through a page and come back.</p></div>') % (len(rows), items)
    return None


def hook_corrections(header, rows, ctx):
    if header and header[0].startswith("Claim you will see"):
        out = '<div class="corrections">'
        for r in rows:
            claim, found, ev, src = (r + ["", "", "", ""])[:4]
            lvl = ev.split()[0] if ev.split() and ev.split()[0] in LEVELS else "other"
            out += ('<details class="corr"><summary><span class="corr-claim">%s</span><span class="ev" data-level="%s">%s</span></summary>'
                    '<div class="corr-body"><p><strong>What I found:</strong> %s</p><p class="corr-src">Source: %s</p></div></details>') % (
                inline(claim, ctx), lvl.lower(), inline(ev, ctx), inline(found, ctx), inline(src, ctx))
        out += "</div>"
        return out
    return None


def hook_examples(header, rows, ctx):
    # SOP title examples: show code cells as code even with pipes inside
    return None


# ---------------------------------------------------------------- references

def build_references(md_section, ctx):
    lines = md_section.split("\n")
    group = None
    refs = []
    intro = []
    for line in lines:
        s = line.strip()
        g = re.match(r"^###\s+(.*)$", s)
        if g:
            group = g.group(1).strip()
            continue
        if s.startswith("|") and group:
            cells = split_row(s)
            if cells and re.match(r"^R\d+$", cells[0]):
                refs.append({"n": cells[0], "title": cells[1], "org": cells[2], "date": cells[3], "url": cells[4], "status": cells[5], "group": group})
            continue
        if not s.startswith("##") and group is None and s:
            intro.append(s)
    level_of = {"Official": "Official", "Studies": "Study", "Tools": "Tool", "Community": "Community"}
    rows = ""
    for r in refs:
        lvl = "Measured" if r["n"] == "R60" else level_of.get(r["group"], "Community")
        st = r["status"].lower()
        stat = "verified" if st.startswith("verified") or st == "this repository" else "archived" if st.startswith("archived") else "unverified"
        url_html = inline(r["url"], ctx)
        rows += ('<tr id="ref-%s" data-group="%s" data-level="%s" data-status="%s"><td class="num">%s</td><td>%s</td><td>%s</td><td class="nowrap">%s</td>'
                 '<td class="url-cell">%s</td><td><span class="ev" data-level="%s">%s</span></td><td>%s</td></tr>') % (
            r["n"].lower(), html.escape(r["group"]), lvl.lower(), stat, r["n"], inline(r["title"], ctx), inline(r["org"], ctx), inline(r["date"], ctx),
            url_html, lvl.lower(), lvl, inline(r["status"], ctx))
    intro_html = "".join("<p>%s</p>" % inline(p, ctx) for p in intro)
    groups = list(dict.fromkeys(r["group"] for r in refs))  # every group in the research file, in order
    chips_g = "".join('<button type="button" class="chip-btn" data-filter-group="%s" aria-pressed="false">%s</button>' % (g, g) for g in groups)
    chips_s = "".join('<button type="button" class="chip-btn" data-filter-status="%s" aria-pressed="false">%s</button>' % (k, v) for k, v in
                      [("verified", "Verified"), ("archived", "Archived copy"), ("unverified", "Not verified")])
    return ('%s<div class="refs" id="refs"><div class="refs-controls">'
            '<label class="field-inline" for="ref-search"><span>Search</span><input type="search" id="ref-search" placeholder="Title, author, URL or R number" autocomplete="off"></label>'
            '<div class="chip-row" role="group" aria-label="Filter by group"><span class="chip-label">Group</span>%s</div>'
            '<div class="chip-row" role="group" aria-label="Filter by status"><span class="chip-label">Status</span>%s</div>'
            '<p class="refs-count" id="refs-count" aria-live="polite">Showing all %d references</p></div>'
            '<div class="table-wrap refs-wrap"><table class="refs-table"><thead><tr><th scope="col">#</th><th scope="col">Title or topic</th><th scope="col">Author or org</th>'
            '<th scope="col">Date</th><th scope="col">URL</th><th scope="col">Level</th><th scope="col">Status</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="note">Group follows the research file: Official, Studies, Tools, Community. Level is the evidence level used across this page.</p></div>') % (
        intro_html, chips_g, chips_s, len(refs), rows), len(refs)


# ---------------------------------------------------------------- output checks

# Optional private word list: set SITE_PRIVATE_TERMS to a text file outside the
# repository with one regular expression per line. Matching words block the build.
def private_terms():
    path = os.environ.get("SITE_PRIVATE_TERMS", "")
    if not path or not Path(path).is_file():
        return None
    lines = [l.strip() for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return re.compile(r"\b(" + "|".join(lines) + r")\b", re.I) if lines else None


BANNED_CHARS = {
    0x2013: "en dash", 0x2014: "em dash", 0x2015: "horizontal bar", 0x2190: "arrow", 0x2192: "arrow", 0x21D2: "arrow",
    0x2713: "check mark", 0x2714: "check mark", 0x2705: "emoji check mark", 0x2026: "ellipsis character",
    0x200B: "zero-width space", 0x200C: "zero-width non-joiner", 0x200D: "zero-width joiner", 0x2060: "word joiner",
    0xFEFF: "byte order mark", 0x00AD: "soft hyphen",
}


def check_page(page):
    problems = []
    hits = {}
    terms = private_terms()
    for m in (terms.finditer(page) if terms else []):
        hits[m.group(0)] = hits.get(m.group(0), 0) + 1
    if hits:
        problems.append("private word list matched in docs/index.html: %s" % ", ".join("%s (%d)" % kv for kv in sorted(hits.items())))
    found = {}
    for ch in page:
        name = BANNED_CHARS.get(ord(ch))
        if name:
            found[name] = found.get(name, 0) + 1
    if found:
        problems.append("banned characters in docs/index.html: %s" % ", ".join("%s (%d)" % kv for kv in sorted(found.items())))
    return problems


# ---------------------------------------------------------------- main

def read(rel):
    return (REPO / rel).read_text(encoding="utf-8")


def strip_frontmatter(md):
    if md.startswith("---"):
        end = md.find("\n---", 3)
        if end != -1:
            return md[end + 4:].lstrip("\n")
    return md


def split_h2(md):
    """Split markdown into [(heading_text or None, body)] at '## ' headings."""
    parts = []
    cur_h, buf = None, []
    for line in md.split("\n"):
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            parts.append((cur_h, "\n".join(buf)))
            cur_h, buf = m.group(1).strip(), [line]
        else:
            buf.append(line)
    parts.append((cur_h, "\n".join(buf)))
    return parts


def main():
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    css = (HERE / "style.css").read_text(encoding="utf-8")
    js = (HERE / "app.js").read_text(encoding="utf-8")
    widgets = {}
    for m in re.finditer(r"<!-- WIDGET:(\w+) -->(.*?)<!-- /WIDGET -->", (HERE / "widgets.html").read_text(encoding="utf-8"), re.S):
        widgets[m.group(1)] = m.group(2).strip()

    hooks = (hook_checklist, hook_corrections)
    toc = []

    def part(rel, inserts=None, skip_h1=True, md=None):
        prefix = DOCS[rel]
        ctx = Ctx(rel, prefix)
        body = convert(md if md is not None else read(rel), ctx, hooks, base_level=1, inserts=inserts, skip_h1=skip_h1)
        toc.append((prefix, [(hid, t) for lvl, hid, t in ctx.headings if lvl == 2]))
        return body

    # SOP
    sop_html = part("sop/meta-title-description-sop.md", inserts={"sop-4-the-two-zone-method": widgets["surface"]})

    # Research: split off references
    rmd = read("research/research-v1.md")
    cut = rmd.index("## 15. References")
    tail_split = rmd.index("\n---", cut)
    ctx_r = Ctx("research/research-v1.md", "research")
    research_main = convert(rmd[:cut], ctx_r, hooks, base_level=1, skip_h1=True, inserts={
        "research-5-title-rewrites": widgets["glyph"],
        "research-6-meta-description-rewrites": widgets["rewrite"],
    })
    refs_html, nrefs = build_references(rmd[cut:tail_split], ctx_r)
    ctx_r.headings.append((2, "research-15-references", "15. References"))
    research_html = (research_main + '\n<h3 id="research-15-references">15. References<a class="anchor" href="#research-15-references" aria-label="Link to this section">#</a></h3>\n'
                     + refs_html + "\n" + convert(rmd[tail_split:], ctx_r, hooks, base_level=1))
    toc.append(("research", [(hid, t) for lvl, hid, t in ctx_r.headings if lvl == 2]))

    live_html = part("research/live-tests/2026-11-google-serp-aio-ai-mode.md", inserts={"live-mobile-round": widgets["measured"]})
    v2_html = part("research/research-v2.md")
    skill_md = strip_frontmatter(read("skill/meta-title-description-sop/SKILL.md"))
    skill_html = part("skill/meta-title-description-sop/SKILL.md", md=skill_md)
    contrib_html = part("CONTRIBUTING.md")
    license_html = part("LICENSE-CONTENT.md")
    changelog_html = part("CHANGELOG.md")
    install_html = part("INSTALL.md")

    # README routing
    readme = read("README.md")
    ctx_md = Ctx("README.md", "readme")
    routed = {}
    for h, body in split_h2(readme):
        if h is None:
            continue
        key = slug(h)
        dest = README_ROUTES.get(key)
        if not dest:
            continue
        routed.setdefault(dest, []).append(convert(body, ctx_md, hooks, base_level=1))
    notice = html.escape(read("NOTICE"))

    # TOC
    toc_titles = {"sop": "The SOP", "research": "Research v1", "live": "Live test", "v2": "Community research (v2)"}
    toc_html = '<ol class="toc-list">'
    toc_html += '<li><a href="#about">About this research</a></li><li><a href="#lab">Meta lab</a></li>'
    for prefix, items in toc:
        if prefix not in toc_titles:
            continue
        sub = "".join('<li><a href="#%s">%s</a></li>' % (hid, html.escape(t)) for hid, t in items)
        toc_html += '<li><a href="#%s">%s</a>%s</li>' % (prefix, toc_titles[prefix], '<ol>%s</ol>' % sub if sub else "")
    toc_html += ('<li><a href="#skill">Agent skill and scripts for meta tags</a></li><li><a href="#install">Install the skill</a></li><li><a href="#repo">Repository</a></li>'
                 '<li><a href="#contributing">Contributing</a></li><li><a href="#license">License, credits, cite</a></li></ol>')

    page = tpl
    repl = {
        "{{CSS}}": css,
        "{{JS}}": js,
        "{{TOC}}": toc_html,
        "{{ABOUT}}": "\n".join(routed.get("about", [])),
        "{{SOP}}": sop_html,
        "{{RESEARCH}}": research_html,
        "{{LIVE}}": live_html,
        "{{V2}}": v2_html,
        "{{SKILL_README}}": "\n".join(routed.get("skill", [])),
        "{{SKILL}}": skill_html,
        "{{REPO}}": "\n".join(routed.get("repo", [])),
        "{{CHANGELOG}}": changelog_html,
        "{{INSTALL}}": install_html,
        "{{CONTRIB}}": contrib_html,
        "{{LICENSE_README}}": "\n".join(routed.get("license", [])),
        "{{LICENSE_CONTENT}}": license_html,
        "{{NOTICE}}": notice,
        "{{NREFS}}": str(nrefs),
    }
    for k, v in repl.items():
        page = page.replace(k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        sys.exit("unfilled placeholders: %s" % left)
    problems = check_page(page)
    if problems:
        for p in problems:
            print("FAIL", p)
        sys.exit(1)
    if "--check" in sys.argv:
        print("check passed:", len(page.encode("utf-8")), "bytes;", nrefs, "references")
        return
    out = REPO / "docs" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8", newline="\n")
    (REPO / "docs" / ".nojekyll").write_text("", encoding="utf-8")
    print("wrote", out, len(page.encode("utf-8")), "bytes;", nrefs, "references")


if __name__ == "__main__":
    main()
