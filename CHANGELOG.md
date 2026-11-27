# Changelog

All notable changes to the SOP, research, skill and site. Versions follow semantic versioning for the SOP and skill (see Versioning in the README).

## SOP 1.0.0, skill 1.0.0, research v1 (26 Nov 2026)

First public release.

**SOP**
* Title: aim 50-55 chars (48-52 for video pages), never over 60 or under 30, Zone 1 in the first 45-48 chars, under about 560 px in Arial 20 px (600 px hard ceiling). A deliberate exception for longer titles (for example local pages) as long as Zone 1 is complete.
* Description: 145-155 chars (130-145 when Google shows a date), never over 160 or under 70, Zone 1 in the first 110-115, core message in the first 80 for AI source cards.
* Open Graph: og:title 47-55, og:description 80-110, og:image 1200 x 630 with per-platform limits.
* Brand rule: end of title after a pipe, only when the total stays at or under 60, mainly on brand-led pages.
* Two-zone method, writing rules, AI features and other AI assistants, social tags, 10-point pre-publish checklist gate, audit workflow, machine-readable rule block, change control.

**Research**
* Research v1 with 15 sections, evidence levels and 85 references, including what well-known SEO practitioners have said on titles and descriptions.
* Live test (26 Nov 2026): 16 Google queries and 3 AI Mode queries, 116 organic titles and snippets, 190 AI source cards, measured in the browser; raw data and `analyze.py` included.
* Mobile round (27 Nov 2026): the same 16 queries in phone emulation at 375 px and 6 at 412 px; raw data and `analyze_mobile.py` included. The SOP numbers did not change; the SOP now shows how they look on a phone and why a mobile cut is OK.
* Research v2 opened for community contributions.

**Skill and tools**
* `meta-title-description-sop` skill with 10 workflows, a Step 0 that finds the page content before writing (files, live page, calling agent, then the user), and a light-by-default rule for when to read the full SOP or the research.
* One-line installers: `install.ps1` and `install.cmd` (Windows), `install.sh` (Mac and Linux). They put the skill into the global skills folder of every desktop and CLI AI tool they find.
* `meta_check.py`, `page_audit.py`, `make_tags.py` (standard library only; Credits tab in Excel output).
* `page_audit.py` sends an honest user agent (change it with `--user-agent`) and refuses search result pages, which search engines do not allow tools to fetch.
* `src/live-test/serp-layout-inspector.js`, `src/build.py`, `src/lint_text.py`, `src/make_og_image.py`, tests.

**Site**
* Interactive GitHub Pages version with a live meta checker, SERP and AI card previews and charts of the measured data, and a draggable character ruler on the surface chart that shows which surfaces fit a given length.
