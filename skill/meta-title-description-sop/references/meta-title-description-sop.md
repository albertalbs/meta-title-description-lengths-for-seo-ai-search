# Meta Title and Meta Description SOP

**For Google SERP, AI Overviews, AI Mode and Open Graph (social) previews**

| | |
|---|---|
| Version | 1.0.0 (26 Nov 2026) |
| Author | Albert Adaikkalam, [bestseo-tips](https://bestseo.tips) ([LinkedIn](https://www.linkedin.com/in/albertalbs/)) |
| Status | Approved, live |
| License | Text under CC BY 4.0 (see [LICENSE-CONTENT.md](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/LICENSE-CONTENT.md)), code under Apache 2.0 (see [LICENSE](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/LICENSE) and [NOTICE](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/NOTICE)) |
| Evidence | [Research v1](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/research-v1.md) and the [Nov 2026 live measurement](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/live-tests/2026-11-google-serp-aio-ai-mode.md) |

---

## 1. Objective

A better meta title and meta description can still win you more clicks (CTR) from the same position. They have little direct effect on rankings, and in Google they do not decide whether an AI Overview or AI Mode answer cites or mentions you. This SOP helps you get better CTR in Google SERPs, AI Overviews, AI Mode and social feeds, with one set of tags per URL.

**Fact check behind that statement**

| Claim | What the sources say |
|---|---|
| Meta description is not a ranking factor | Google said so in 2009. Its job is the snippet, which affects clicks. In 2023 John Mueller called the "155-160 characters from the Google algorithm" figures made up; Google sets no description length. |
| Title length is not a ranking factor | Google reads the title to understand the page and to build the title link, so a relevant title helps. Gary Illyes called title length "an externally made-up metric" (2021); Google's docs set no length limit and cut titles to fit the device. |
| Google AI Overview and AI Mode citations come from page content | Google says there are no extra requirements and no special markup for AI features; a page must be indexed and allowed to show a snippet. A study of 1,000 B2B SaaS keywords (TripleDart) found title and description length did not predict AIO citation. Your tags change how your source card looks once you are cited. |
| Bing is stricter | Bing's 2026 Webmaster Guidelines say missing, duplicate or very short titles and descriptions may reduce indexing reliability, ranking and eligibility for grounding and citations in Copilot. |
| Snippet controls can block AI citations | `nosnippet`, `data-nosnippet`, `max-snippet` and `noindex` apply to Google's AI features too. |
| AI assistants use your title as the label | Claude's web search passes the page title with each citation; ChatGPT search may show a blocked page as just its link and title. |

Sources for each line are in [Research v1, section 2](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/research-v1.md#2-what-google-and-other-platforms-officially-say).

## 2. Use cases

| Use case | What this SOP gives you |
|---|---|
| SEO | Titles and descriptions that show in full and earn the click in the classic SERP (desktop and mobile). |
| AI search optimization (AEO / GEO) | Clean source cards in AI Overviews and AI Mode, titles that read well as citation labels in ChatGPT, Claude, Perplexity and Copilot, and on-page answer placement that helps retrieval. |
| Social media CTR | Open Graph and X tags that preview well on LinkedIn, Facebook, X, WhatsApp and Slack. |
| AI agents and workflows | A machine-readable rule block ([section 13](#13-machine-readable-rules-for-ai-agents)) and a companion [agent skill](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/skill/meta-title-description-sop/SKILL.md) for content generation, SEO briefs, direct meta and OG tag creation, and on-page audits. |

Where to find each part: the rule block is [section 13](#13-machine-readable-rules-for-ai-agents) of this SOP; the agent skill, its checker scripts and its copy of this SOP are in [skill/meta-title-description-sop](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/skill/meta-title-description-sop/SKILL.md); install steps for each AI tool are in [INSTALL.md](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/INSTALL.md).

## 3. Quick reference: the numbers

All counts include spaces and punctuation. Google does not cut at a fixed character count: its docs say titles and snippets are shortened to fit the device, and Google staff say they do not measure titles in pixels either. In practice, pixel width is the best model we have of where the cuts land (see the live test), so these are safe ranges, not exact cutoffs. Check with a pixel preview when a title is close to the limit.

| Tag | Aim for | Upper limit | Zone 1 (must carry the message) | Why |
|---|---|---|---|---|
| **Meta title** (one title for SERP, AI Overviews and AI Mode) | **50-55 chars** (48-52 for video pages) | **60 chars** | first **45-48 chars** | Titles up to 63 chars showed in full in our test; most cut titles kept 50-62. Web page AI cards fit up to about 65 chars in 2 lines; video cards clip from about 52. |
| **Meta description**, page with no date shown | **145-155 chars** | about **158-160** | first **110-115 chars** (first **80** for AI cards) | Undated snippets that Google cut averaged 161 chars in our test. |
| **Meta description**, page that shows a date (blog posts, or pages with `datePublished` / `dateModified` that Google displays) | **130-145 chars** | **145** | first **105-110 chars** | The date plus separator takes 14-15 chars of the same ~160 char budget. |
| **og:title** | **47-55 chars** | 60 (X docs allow 70) | first **47 chars** | Keep it the same as, or close to, the meta title. Put the brand in `og:site_name`. |
| **og:description** | **80-110 chars** | 200 (X docs) | first **80 chars** | Most social cards show 1-2 lines. |
| **og:image** | **1200 x 630 px** | Platform limits (X: 5 MB) | Text inside the safe center | Keep the file light (under about 600 KB helps WhatsApp, community-reported). |

**Where the numbers come from** (live test on desktop, US results, 1536 px wide viewport, as of 26 Nov 2026):

* Organic titles are now set in **Google Sans at 20 px or 22 px** (both seen on the same day), on one line. Google shortens long titles on its side and adds " ...". Titles up to 63 chars showed in full; most cut titles kept 50-62 chars including the dots. Every title shown in full measured 554 px or less in Arial 20 px.
* AI Overview and AI Mode source cards set the title in **Google Sans 14 px, weight 500, 2 lines**. The text box is about **237-250 px** for normal web cards (90% of fitting titles were 65 chars or less; first clip at 68), about **194-208 px** for video cards with a wide thumbnail (clips from about 52 chars), and **307-326 px** for cards with no thumbnail.
* AI cards often keep the end brand that the organic title drops (one finance page: 50 chars in the SERP, 67 on the AI card), so a brand suffix uses AI card space.
* The snippet inside an AI card shows only about the **first 80 chars** (median 84 in web cards; Google Sans 12 px, 2 lines).
* Organic snippets are **Roboto 14 px**, two lines of 652 px. Google cuts them on its side at roughly 155-165 chars, including any date. That matches Portent's 2020 data (desktop peak at 156, drop after 165, dated snippets best at 138-148) and Screaming Frog's current estimates (561 px and 60 chars for titles, 985 px and 155 chars for descriptions) better than the older "920 px" figure.
* Google staff say they do not measure titles in pixels. Pixel widths are a good model of where cuts happen, not Google's own method.
* Very short titles get rewritten too: Zyppy found titles of 20 chars or fewer were changed more than half the time. Keep titles at **30 chars or more** and descriptions at **70 chars or more**.

**How the same tags look on a phone** (mobile round in phone emulation, 375 px wide, as of 27 Nov 2026):

The numbers in the table above stay the single source of truth for every surface, mobile included. The mobile round did not change them; it shows how they behave on a phone:

| On a phone | What the test showed | What to do |
|---|---|---|
| Organic title | Google Sans Flex 22 px, up to 2 lines in a 343 px box. All 90 titles of 60 chars or less showed in full; titles up to 68 fit. | Nothing extra: a 50-55 char title shows in full, usually on two lines. |
| Organic snippet | Roboto 14 px, 3 lines. Full up to 163 chars; cut ones kept about 140-167 chars, close to desktop. | Nothing extra: 145-155 chars (130-145 with a date) works on phones too. |
| AI Overview source card with a thumbnail | Google Sans 16 px in a 172 px box, 2 lines: about **43 title chars** fit; card snippets showed a median of 56 chars. | Accept the cut. Keep the keyword in the first 3-5 words and the promise right after it, as Zone 1 asks. |
| AI Overview card with no thumbnail | 260 px box: up to 60 title chars fit; snippets showed about 90 chars. | Nothing extra. |

**It is OK when a title or description gets cut on a phone.** Google's docs say titles and snippets are shortened to fit the device, and Google staff say a title shown shorter does not change ranking. What a cut can cost is clicks, and only when the words that survive do not carry the message. Zone 1 is the protection. (The ranking point is official; the click point is reasoning, not a measured result.)

Full method and data: [live test report](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/live-tests/2026-11-google-serp-aio-ai-mode.md), including the [mobile round](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/live-tests/2026-11-google-serp-aio-ai-mode.md#mobile-round).

## 4. The two-zone method

Write one title and one description per URL and split each into two zones.

| Zone | Title | Description | What goes here |
|---|---|---|---|
| **Zone 1: must survive** | first 45-48 chars | first 110-115 chars (and the first 80 carry the core) | Your primary keyword, your promise or proof, and what the page is about. This is what still shows on the smallest surfaces: AI source cards, video cards, mobile results and snippets that start with a date. |
| **Zone 2: extra** | chars 49-60 | chars 116-155 | Added context, a related (semantic) keyword, a call to action or the brand name. It is fine if Google cuts it. |

Test: read only Zone 1 out loud. If it does not make sense and give a reason to click on its own, rewrite it.

## 5. How to write the meta title

**Template**

```
Primary keyword: specific outcome, number or year
```

**Rules**

1. Use the primary keyword **once**, at the start (inside the first 3-5 words).
2. Pair it with something concrete: an outcome, a number, a format or a year. Use a year only if the page is really updated for it.
3. Use **one hyphen or colon** as the separator inside the title.
4. No square brackets, no emojis or check marks, no ALL CAPS and no full stop at the end. If you need a modifier, use parentheses: `(2027 Data)`, not `[2027 Data]`.
5. Keep the title close to the H1. They do not need to be identical, but the topic and main words should match. Google builds title links from the title element, the main visible title and headings, so when they agree Google has little reason to swap in other text. In Zyppy's data, numbers that appeared in both the title and the H1 were kept 97.3% of the time.
6. Describe what the page really covers. A title that promises something the page does not deliver gets rewritten, and loses the click after the visit too.

**Exception: going past 60 on purpose.** The 60-char limit is a display rule for clicks, not a ranking rule; Google's Gary Illyes and local SEO tests shared by Darren Shaw both say words past the cut still count. If you choose a longer title on purpose (for example a local page that lists service areas), keep Zone 1 complete, put the extra terms at the end, and accept that they will be cut and that Google rewrites long titles more often.

**Brand name**

* Add the brand only when there is room, at the end, after a pipe: `Pricing and Plans | BrandName`. The pipe is only used here, to separate what the page is from which site it belongs to.
* The whole title must stay **at or under 60 chars** with the brand.
* Good fits: home page, about us, contact us, pricing, login, product and brand-led pages.
* Leave it out on blog posts, guides and most content pages. Google already shows the site name above the organic title (from your `WebSite` structured data) and often trims the brand there, but AI source cards keep it, so the brand costs you 10-20 chars of AI card space for little gain.
* If Google swaps your pipe for a dash, that is fine; it sits in Zone 2.

**Examples**

| Weak | Why | Better | Length |
|---|---|---|---|
| `Meta Titles \| SEO \| Best Guide \| 2027 \| Tips & Tricks` | Stacked pipes, no promise, keyword stuffing | `Meta Title Length: Pixel Limits for SERP and AI Cards` | 53 |
| `[UPDATED] The Ultimate Guide to Everything About Meta Descriptions in 2027` | Brackets, filler words, 74 chars | `Meta Description Length: Write One That Gets Clicks` | 51 |
| `Home` | No keyword, no promise | `Project Tracking Software for Small Teams \| BrandName` | 53 |

## 6. How to write the meta description

**Template**

```
[Primary keyword in natural words + who it is for or what problem it solves + 1 proof point]. [1-2 related keywords + easy next step].
```

**Two parts**

| Part | Chars | What goes here |
|---|---|---|
| Part 1 | 1-115 (core in 1-80) | The keyword in natural words (Google may bold it), who the page is for or what problem it solves, and one hard proof point: a number, a sample size or a time frame. |
| Part 2 | 116-155 | One or two related keywords that the page really covers, and an easy next step such as "compare templates", "see the formula" or "no login needed". |

**Rules**

1. **Length:** 145-155 chars. If the page shows a date in Google, 130-145. Never under 70. Google's own doc suggests news and blog pages can mention the date or author in the description; do that only when Google is not already showing a date.
2. **Unique** for every URL. No shared boilerplate across pages.
3. **Match the page.** Summarize what is on the page. If the description talks about something the page does not cover, Google replaces it with page text (it already rewrites most descriptions).
4. **No keyword stuffing.** One primary keyword, one or two related ones, written as a normal sentence.
5. **Proof must be true** and visible on the page.
6. Avoid raw double quotes inside the tag (they can break the HTML attribute); use single quotes or `&quot;`.
7. Write a complete sentence that ends cleanly before 145-155 chars, so any cut falls after your main point.

**Example (153 chars)**

```
Meta description length: Google cuts most snippets near 155 chars, so put your keyword and proof first. See the pixel limits and a pre-publish checklist.
```

## 7. General best practices for both tags

| Do | Do not |
|---|---|
| Describe what the page actually says and does. | Add off-topic promises, discounts or features the page does not have. |
| Use one primary keyword and one or two related terms in plain language. | Repeat the keyword or list keyword variations. |
| Match the search intent of the page type (guide, product, category, tool, local page). | Use the same pattern on every page so they all look alike. |
| Keep each title and description unique per URL. | Leave titles like "Home", "Untitled" or "Page 2". |
| Use real numbers, dates and claims that the page backs up. | Change the year in the title without updating the content. |
| Use sentence case or Title Case, the same way across the site. | Use ALL CAPS, emojis, check marks or decorative symbols. |
| Write for the reader first; the click comes from clarity. | Write for a character counter only. |
| Check the longest values in templated or programmatic pages. | Ship templates without testing worst-case variable lengths. |
| For other languages, check pixel width, not character count (wide scripts such as Chinese, Japanese and Korean fit far fewer characters). | Reuse English character limits for every language. |

## 8. AI Overviews, AI Mode and AI search (AEO and GEO)

**What decides a citation:** page content, not meta length. Google says AI features use the same Search systems and have no extra requirements. So:

1. **Put the answer early.** The first 100 words, or the first screen, should answer the main question clearly. Do this because it helps readers; do not force an artificial "answer box" that reads like it was written for a bot.
2. **Keep the page eligible.** Indexed, crawlable by Googlebot, and no `nosnippet` or very small `max-snippet` on pages you want cited. Use `data-nosnippet` only on parts you really want kept out.
3. **Keep title, og:title and H1 aligned.** In our test AI Mode showed the full HTML title on its source cards (for example a 94-char title, clipped after 2 lines), while the SERP showed Google's shorter title link. A clean title under 60 chars looks right in both.
4. **Front-load the description.** AI cards show only about the first 80 chars of the snippet.
5. **Video pages** get a narrower card (wide thumbnail) that started clipping at 52 chars in our test, so keep their titles at 48-52 chars.

**Other AI assistants (ChatGPT search, Claude, Perplexity, Copilot)**

* Allow their search crawlers in robots.txt if you want to be cited: `OAI-SearchBot` (ChatGPT search), `Claude-SearchBot` (Claude), `PerplexityBot` (Perplexity), `bingbot` (Copilot).
* Your title is often the label of the citation. Claude's web search passes the page title with each citation, and ChatGPT search may show a page it cannot read as just its link and title. A clean, descriptive title under 60 chars reads well as a label.
* Bing says weak titles and descriptions (missing, duplicate or very short) can reduce eligibility for Copilot grounding and citations. Every page needs a unique, complete pair.

## 9. Open Graph and social tags

| Tag | Rule |
|---|---|
| `og:title` | 47-55 chars. Same as the meta title or a slightly more social version. No brand at the end; use `og:site_name`. |
| `og:description` | 80-110 chars. Core message in the first 80. |
| `og:image` | 1200 x 630 px (1.91:1). Meta: 1200 x 630 recommended, 600 x 315 minimum for large previews, 8 MB max. LinkedIn: at least 1200 x 627, 5 MB max. X `summary_large_image`: 2:1, at least 300 x 157, under 5 MB. Keep key text and faces in the center. Add `og:image:alt`. |
| `og:url` | The canonical URL. |
| `og:type` | `website` for most pages, `article` for posts. |
| `og:site_name` | Your brand name. |
| `twitter:card` | `summary_large_image` for articles and landing pages. X falls back to OG tags for title, description and image. |

Check every new template in each platform's own preview tool (LinkedIn Post Inspector, Facebook Sharing Debugger) before launch, and re-scrape after changes because platforms cache previews.

## 10. Pre-publish checklist gate

Run these checks on every new or updated high-priority URL. If you are not using the agent skill, this checklist is the manual route: go through the ten rows by hand before you publish.

| # | Check | Pass rule |
|---|---|---|
| 1 | Title length | 50-55 chars aimed, never over 60, never under 30. Video pages 48-52. |
| 2 | Title pixel width | Under about 560 px when measured in Arial 20 px; 600 px is the hard ceiling. Google now displays Google Sans, but where it cuts long titles still lines up with an Arial 20 px budget (every title shown in full in our test measured 554 px or less; Screaming Frog uses 561 px). |
| 3 | Zone 1 | First 45-48 chars of the title and first 110-115 of the description make a complete, persuasive thought. |
| 4 | Description length | 145-155 chars, or 130-145 if Google shows a date for the page. Never under 70. |
| 5 | Keyword use | Primary keyword once in the title (at the start) and once in the description (in Part 1). No stuffing. |
| 6 | Punctuation | One hyphen or colon in the title. Pipe only before an end brand. No brackets, emojis, check marks, ALL CAPS or trailing full stop. |
| 7 | Page match | Title matches the H1 topic; description summarizes what is really on the page; proof points are on the page. |
| 8 | Eligibility | No `nosnippet` or tiny `max-snippet` on pages you want cited; page is indexable. |
| 9 | Social | `og:title`, `og:description`, `og:image` (1200 x 630), `og:url`, `twitter:card` present and previewed. |
| 10 | Uniqueness | No other URL on the site has the same title or description. |

## 11. Audit workflow for existing pages

1. Crawl the site and export title, description, H1, og tags, indexability and word count.
2. Flag: missing, duplicate, over 60 chars (title), over 160 or under 70 chars (description), title and H1 mismatch, brackets, stacked pipes, emojis.
3. Pull Google Search Console data by page: impressions, clicks, CTR, average position.
4. Compare how Google displays the title (search the page's own query) with what you wrote. A rewrite usually points to a mismatch, a length problem or boilerplate.
5. Prioritize pages with high impressions, position 1-10 and CTR below the site's average for that position.
6. Rewrite with sections 5 and 6, pass the gate in section 10.
7. Log the change date, then compare CTR for the same queries after 4-6 weeks. Seasonality and ranking changes can hide the effect, so compare at the same average position.

## 12. What this SOP does not promise

* Google may still rewrite your title (61.6% in Zyppy's early 2022 data, 76.04% in John McAlpin's Q1 2025 data) or your description (62.78% in Ahrefs' 2020 study, 68% desktop and 71% mobile in Portent's). These rules lower the chance; they cannot remove it.
* Google changes its layout often. Our measurement is from one desktop day and one mobile day (phone emulation), one country, one browser. Re-check every 6 months; the [live test script](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test) is in this repo.
* Mobile was measured once, in phone emulation (375 and 412 px wide), not on a real phone. Older third-party mobile figures in research v1 are kept and marked as such.
* Some tests point the other way on descriptions: SEOTesting tests shared by Mark Williams-Cook (2025) found pages with no meta description gained about 3% organic traffic, because Google picks query-matched text instead. This SOP still asks for descriptions on important pages (Bing, social cards and AI search tools use them). On large templated page sets, test "no description" against a template description before you decide.

## 13. Machine-readable rules (for AI agents)

```yaml
sop: meta-title-description
version: 1.0.0
updated: 2026-11-26
title:
  aim_chars: [50, 55]
  aim_chars_video_pages: [48, 52]
  max_chars: 60
  min_chars: 30
  zone1_chars: 48
  pixel_check: {measure_font: "Arial", size_px: 20, safe_px: 560, hard_ceiling_px: 600, display_font_2026: "Google Sans 20-22px"}
  primary_keyword: {count: 1, position: "first 3-5 words"}
  separators_allowed: ["-", ":"]
  brand: {position: end, separator: "|", only_if_total_chars_lte: 60, use_on: [home, about, contact, pricing, login, product, brand-led]}
  banned: ["[", "]", emoji, check_mark, ALL_CAPS, trailing_period, stacked_pipes, repeated_keyword]
  h1_alignment: required
description:
  aim_chars_undated: [145, 155]
  max_chars_undated: 160
  aim_chars_dated: [130, 145]
  max_chars_dated: 145
  min_chars: 70
  zone1_chars: 115
  ai_card_core_chars: 80
  structure: ["primary keyword + audience or problem + one proof point", "1-2 related keywords + easy next step"]
  related_keywords: [1, 2]
  unique_per_url: true
  must_match_page_content: true
  avoid: [raw_double_quotes, keyword_stuffing, off_topic_claims, boilerplate]
open_graph:
  og_title_chars: [47, 55]
  og_description_chars: [80, 110]
  og_image_px: [1200, 630]
  required: [og:title, og:description, og:image, og:url, og:type, og:site_name, twitter:card]
ai_features:
  meta_affects_google_ai_citation: false
  bing_copilot_note: "missing, duplicate or very short titles and descriptions may reduce grounding and citation eligibility"
  title_is_citation_label: true
  allow_crawlers: [Googlebot, bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot]
  answer_in_first_100_words: true
  avoid_directives: [nosnippet, "max-snippet below 160"]
objective: "Better CTR in SERP, AI Overviews, AI Mode and social; not a ranking lever."
```

## 14. How this SOP changes

* Proposals go through an issue or pull request using the SOP template.
* A rule changes only when backed by an **official platform source** (Google Search Central, Bing Webmaster, OpenAI, Anthropic, Perplexity, Meta, X, LinkedIn docs) **or** a **reproducible measurement** with method and raw data published.
* The maintainer reviews every SOP change before it goes live. Research contributions follow a separate, lighter path ([CONTRIBUTING.md](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/CONTRIBUTING.md)).

---

Prepared by Albert Adaikkalam ([bestseo-tips](https://bestseo.tips)). If you reuse this SOP, keep the credit line and link back to this repository.
