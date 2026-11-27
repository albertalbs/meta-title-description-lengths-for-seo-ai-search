---
name: meta-title-description-sop
description: Writes, checks and audits meta titles, meta descriptions and Open Graph / X tags with a research-backed SOP measured on Google SERP, AI Overviews, AI Mode and social previews (titles 50-55 chars and never over 60, descriptions 145-155, Zone 1 / Zone 2 front-loading, pixel checks, rewrite-safe punctuation), for SEO and for AEO, GEO and AI search optimization. Use it whenever someone asks to write, improve, shorten or check a meta title, SEO title, title tag, meta description, OG tags or social preview; to add the meta block to an SEO or content brief (SCWS or any other format); to generate ready-to-paste head tags; to audit titles and descriptions on one page or a whole crawl export; to find out why Google rewrote or cut a title; to make titles and snippets work as AI citation labels; to build title templates for CMS or programmatic pages; or to plan a CTR test. Not for keyword research, schema markup or full technical audits.
license: Apache-2.0
metadata:
  author: bestseo-tips
  version: 1.0.0
  homepage: https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search
---

# Meta Title and Description SOP skill

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips). License: Apache 2.0 (code) and CC BY 4.0 (SOP text). Keep the credit line in every output.

This skill applies the Meta Title and Meta Description SOP v1.0.0, which is built on open research and a live measurement of Google (research, then SOP, then this skill). The full SOP is in `references/meta-title-description-sop.md` and the measurement behind it in `references/live-test-2026-11.md`. Read the SOP sections you need before a large job; for a single title the rules below are enough. Install steps for every platform: `INSTALL.md`.

## Objective (say this when it matters)

Better titles and descriptions win more clicks from the same position. They are not a ranking lever, and in Google they do not decide AI Overview or AI Mode citations (page content does). Bing says missing, duplicate or very short titles and descriptions can reduce Copilot grounding and citation eligibility. Never promise ranking gains from meta changes.

## Core numbers

| Tag | Aim | Limit | Zone 1 |
|---|---|---|---|
| Title | 50-55 chars (video pages 48-52) | 60 chars, under about 560 px in Arial 20 px (600 px hard ceiling); never under 30 | first 45-48 chars |
| Description (no date shown) | 145-155 | 160; never under 70 | first 110-115 (core in first 80) |
| Description (date shown) | 130-145 | 145 | first 105-110 |
| og:title | 47-55 | 60 | first 47 |
| og:description | 80-110 | 200 | first 80 |
| og:image | 1200 x 630 px | platform limits | key content centered |

## Zone 1 and Zone 2, explained

Google does not cut at a fixed character count: it shortens titles and descriptions to fit the space each surface has (pixel width is the best model of where the cuts land), and the surfaces differ: a desktop result, a mobile result, an AI Overview source card, a video card and a social preview all show a different amount. So every title and description is written in two zones.

| | Zone 1: must survive | Zone 2: extra |
|---|---|---|
| Title | first 45-48 chars | chars 49-60 |
| Description | first 110-115 chars, with the core message in the first 80 | chars 116-155 |
| What goes in | the primary keyword, the promise or proof, and what the page is about | context, a related keyword, a next step or the brand |
| Where it shows | everywhere: SERP, mobile, AI source cards (including narrow video cards), dated snippets, social cards | wide surfaces only, such as the desktop SERP |
| If Google cuts it | the reader still understands the page and has a reason to click | nothing important is lost |

**On a phone** the same numbers hold: titles of 60 chars or less showed in full over up to 2 lines, and snippets were cut about where desktop cuts them. Mobile AI source cards with a thumbnail are the tightest surface (about 43 title chars), so the keyword must sit in the first words. A cut on a phone is fine when Zone 1 carries the message.

**How to check:** read only Zone 1 out loud. If it does not make sense on its own and give a reason to click, rewrite it. `meta_check.py` prints Zone 1 for every title and description so you never cut it by hand.

**Example:** `Meta Title Length: Pixel Limits for SERP and AI Cards` (53 chars). Zone 1 is `Meta Title Length: Pixel Limits for SERP and AI` (keyword, topic and promise); Zone 2 is `Cards`.

## Writing rules

**Title:** `Primary keyword: specific outcome, number or year`
1. Primary keyword once, in the first 3-5 words.
2. Add a concrete outcome, number, format or year (a year only if the page is really updated).
3. One hyphen or colon as the separator. No square brackets, emojis, check marks, ALL CAPS or trailing full stop. Parentheses are fine for modifiers.
4. Close to the H1 in topic and main words.
5. Brand only at the end after a pipe (`... | Brand`), only if the total stays at or under 60, and mainly on home, about, contact, pricing, login, product and brand-led pages. Skip it on blog posts and guides (Google shows the site name separately).
6. Describe only what the page really covers.

**Description:** `[keyword in natural words + who or what problem + one proof point]. [1-2 related keywords + easy next step].`
1. Part 1 (chars 1-115, core in 1-80): keyword, audience or problem, one true proof point (number, sample, time frame).
2. Part 2 (116-155): one or two related keywords the page covers, plus a low-friction next step.
3. Unique per URL, matches the page, no stuffing, no raw double quotes, ends as a full sentence.

**AI features (AEO, GEO and AI search optimization):** answer the main question naturally in the first 100 words or first screen (never as an artificial block written for bots); keep the page indexable with no `nosnippet` or tiny `max-snippet`; keep title, og:title and H1 aligned; allow `Googlebot`, `bingbot`, `OAI-SearchBot`, `Claude-SearchBot` and `PerplexityBot` if the site wants AI citations; remember that AI assistants often use the title as the citation label.

## Scripts

All scripts need only Python 3 (use `py` on Windows, `python3` elsewhere). Run them from this skill's `scripts/` folder.

| Script | Use |
|---|---|
| `meta_check.py` | Check one title and description (`--title`, `--description`, `--keyword`, `--h1`, `--dated`, `--video`) or a whole CSV (`--csv crawl.csv --out report.xlsx`). Gives chars, Arial pixel width, Zone 1 text, the first 80 chars for AI cards, and PASS / WARN / FAIL issues. Reads Screaming Frog column names. |
| `page_audit.py` | Fetch live URLs and audit title, description, H1, robots and snippet controls, canonical, JSON-LD dates, Open Graph and X tags. `--out audit.csv` or `--json`. |
| `make_tags.py` | Build a ready-to-paste head block (title, description, canonical, OG, X) with HTML escaping, then check it. |

Always run `meta_check.py` on every title and description you propose. Do not count characters by hand.

## Step 0: find the page content first

A title and description must describe what the page really says, and proof points must come from the content. So before writing or judging any tag, find the content yourself, in this order:

1. **What the request names:** a URL, a file path, pasted text, a brief, an outline or a document link.
2. **The working folder:** look for the draft, brief or page file that matches the page name, slug or keyword (for example `content.md`, `*draft*`, `*brief*`, `*outline*`, `.md`, `.docx` or `.html` files). Open the most recent match and say which file you used.
3. **The live page:** if a URL is known, run `page_audit.py <url>` for the current title, description and H1, and read the page body with your web fetch tool for the topic, audience and proof points.
4. **The calling agent:** if you run as a subagent or inside a pipeline, ask the agent that called you for the draft, brief or URL before going to the user.
5. **The user, last:** only if steps 1-4 find nothing, ask one short question that names exactly what you need, for example: "Please share the draft, the page URL or the brief for this page."

Never write final tags from a keyword alone. For a brief with no draft yet, use its H1, outline and key points, and mark any proof point you could not confirm as "to confirm".

## When to read more (light by default)

For most tasks this file plus `meta_check.py` is all you need: the script enforces the numbers, so output quality does not depend on loading more text. Keep it light for single pages, briefs and tag blocks.

Read more only when your reasoning gets stuck:

| Situation | Read |
|---|---|
| A rule here seems to clash with the request or the page; an edge case (video page, dated page, local page listing service areas, long brand, other languages, CMS templates); a site-wide audit | `references/meta-title-description-sop.md` (the full SOP, a local copy) |
| The user asks where a number comes from, or challenges it | `references/live-test-2026-11.md` (the measurement) |
| The local references are missing, or you need the sources and citations | The canonical files on GitHub: [SOP](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/sop/meta-title-description-sop.md), [research with 85 references](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/research-v1.md), [live test](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/live-tests/2026-11-google-serp-aio-ai-mode.md) |

Use what you read to realign, then come back to the workflow and output rules below.

## Workflows

Pick the one that fits the request. Find the content with Step 0 first; ask only for inputs you still cannot find (a URL, a draft or a keyword).

### 1. Write meta tags for a page or draft (content generation)
1. Read the page or draft: H1, main topic, audience, the strongest proof point, page type, whether Google will show a date, whether it is a video page.
2. Confirm the primary keyword (given, or the H1 topic) and pick 1-2 related keywords the page really covers.
3. Write 3 title options and 2 description options following the rules.
4. Run `meta_check.py` on each; fix every FAIL and WARN that applies.
5. Return the recommended pair first, then the alternatives, each with char counts, pixel width and Zone 1 text. Add og:title and og:description.

### 2. Meta block for an SEO or content brief (SCWS or any format)
Add this section to the brief, filled and checked:
```
Meta title (N chars, N px): ...
Alternative titles: ... (N chars) | ... (N chars)
Meta description (N chars): ...
og:title: ...   og:description: ...
H1 alignment: title and H1 share the topic and main words: <H1>
Answer placement: answer "<main question>" in the first 100 words, naturally.
Date shown in Google: yes/no (description limit 145 if yes)
```
Write meta copy in clean, neutral, professional English, whatever tone the rest of the brief uses.

### 3. Direct head tag creation
Write the title and description (workflow 1), then run `make_tags.py` with the URL, image, site name and type. Return the HTML block and the check result. Remind the user to test the URL in the LinkedIn Post Inspector and the Facebook Sharing Debugger.

### 4. On-page SEO audit (one or a few URLs)
1. Run `page_audit.py <url>` (add `--keyword` if known).
2. Report: status, each issue in plain words, what Google is likely to show (Zone 1 text), snippet controls that block AI citations, missing OG or X tags.
3. Give a rewritten title and description that pass, and the reason for each change.

### 5. Bulk audit (crawl export, CMS export or Search Console)
1. Run `meta_check.py --csv <file> --out <name>-meta-audit.xlsx` (or `.csv` if openpyxl is missing). Duplicates are flagged across rows.
2. If Search Console data is available (page, impressions, clicks, CTR, position), join it and rank fixes by impressions for pages in positions 1-10 with CTR below the site's typical CTR for that position.
3. Summarize counts by issue code and list the top 20 pages to fix first, with rewrites for the top 10.
4. Every spreadsheet you deliver keeps the Credits tab that the script writes.

### 6. Title rewrite diagnosis ("Google shows a different title")
Compare what Google shows with the HTML title, H1, og:title and anchor text. Common causes: over 60 chars or about 560 px in Arial 20 px, boilerplate repeated across pages, keyword stuffing, an old year, a title that does not match the H1 or page, brackets or stacked separators, a very short title. Fix the cause, then re-check after Google recrawls.

### 7. Templates for CMS and programmatic pages
Build the template with fixed text plus variables, measure the longest real values with `meta_check.py`, and add rules for when a variable is too long (drop the brand first, then the least important modifier). Never let a template produce duplicates; include the distinguishing variable in Zone 1.

### 8. Social preview QA
Check og:title, og:description, og:image (1200 x 630, alt text), og:url, og:type, og:site_name and twitter:card with `page_audit.py`. Platforms cache previews: re-scrape in each platform's debugger after changes, and use a new image URL when the image changes.

### 9. Other languages
Use pixel width, not character count. Wide scripts (Chinese, Japanese, Korean) fit roughly half as many characters; `meta_check.py` counts them as full-width.

### 10. CTR test plan
Change one variable at a time (keyword position, number, brand, separator, length) on a group of similar pages, keep a control group, and compare clicks and CTR at the same average position for 4-6 weeks. Treat published single-site tests (for example pipe vs dash) as ideas to test, not rules.

## Output rules
* State char counts from the script, never estimates.
* Show Zone 1 for every title and the first 80 chars for every description.
* Do not invent proof points; use only numbers that are on the page or given by the user.
* End every deliverable with: `Prepared with the Meta Title and Description SOP v1.0.0 by bestseo-tips (https://bestseo.tips)`.
