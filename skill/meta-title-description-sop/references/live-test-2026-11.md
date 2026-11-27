# Live test: how Google displays titles and descriptions in the SERP, AI Overviews and AI Mode

Author: Albert Adaikkalam ([bestseo-tips](https://bestseo.tips)) | Test dates: 26 Nov 2026 (desktop) and 27 Nov 2026 (mobile) | Status: first round | Raw data: [`src/live-test/data/2026-11-26-google-serp-ai-cards.json`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/data/2026-11-26-google-serp-ai-cards.json) (desktop) and [`src/live-test/data/2026-11-27-google-mobile-serp.json`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/data/2026-11-27-google-mobile-serp.json) (mobile)

Most published length limits for titles and descriptions are calculated from font metrics, or copied from older studies. The goal here was to see what Google actually renders today, so this test measured it in the browser, element by element, and saved every row.

## Key findings

1. **Desktop organic titles are no longer Arial 20 px.** Every title checked was set in **Google Sans**, at **20 px** (54 of 116 titles) or **22 px** (62 of 116). Both sizes showed up in the same session on different queries, so Google is likely still testing.
2. **Google cuts long titles on its side, not with CSS.** The cut text ends in " ..." inside the HTML. Titles up to **63 characters** showed in full. Most cut titles kept **50 to 62 characters** including the dots.
3. **Google's cut point still behaves like an Arial 20 px budget.** Every title that showed in full measured **554 px or less in Arial 20 px**, even though it is drawn in Google Sans. Every cut title, dots included, measured **540 px or less**. That lines up with Screaming Frog's 561 px estimate.
4. **AI Overview source cards** set the title in **Google Sans 14 px, weight 500, clamped to 2 lines**. The width depends on the card type:
   * Web page card with a square thumbnail: **237 to 250 px** text box. 90% of the titles that fit were **65 characters or less**; the first clip was at **68 characters**.
   * Video card with a wide thumbnail: **194 to 208 px**. Clipping starts at about **52 characters**; nothing over 57 characters fit. This matches the popular "53 characters for AIO" observation.
   * Card with no thumbnail: **307 to 326 px**. Up to 82 characters fit; no clipping seen.
5. **AI cards show only about the first 80 characters of the snippet.** In web page cards the median was 84 visible characters (range 68 to 95), set in Google Sans 12 px over 2 lines.
6. **AI cards often keep the brand that the organic title drops.** Charles Schwab's inflation page showed **50 characters** in the organic result and **67** on the AI card ("... - Charles Schwab"). Chase showed 36 vs 44, Yoast 37 vs 45 and FIU 35 vs 59. Google shows the site name separately above organic results, so it trims the brand there, but the AI card keeps it. An end brand uses up AI card space.
7. **AI Mode uses the same card design** and widths. It showed Google's own snippet doc with its **full HTML title** (98 characters raw, 94 after spaces were collapsed, clipped after 2 lines), while the normal SERP and the AI Overview card showed a 54-character title link.
8. **Organic snippets are Roboto 14 px, two lines of 652 px** (114 of 116; the other 2 were Google Sans 16 px). None were clipped by CSS. Google cut them on its side: undated snippets that were cut kept **143 to 199 characters (average 161)**, and undated snippets up to **163 characters** showed in full.
9. **A date in the snippet uses the same budget.** The date plus separator took **14 to 15 characters**. Dated snippets that showed in full were at most **158 characters including the date**, so the description itself had about **143 to 144**. Cut dated snippets averaged 159 characters.
10. **The famous 920 px description limit did not hold.** Cut snippets measured **834 to 1,200 px in Arial 14 px**. Google's cut behaves more like a budget of roughly 155 to 165 characters.

## What this means for the SOP

| Old rule (from third-party reports) | What was measured | SOP decision |
|---|---|---|
| Title font is Arial 20 px, 600 px wide | Google Sans 20 or 22 px; every title shown in full measured 554 px or less in Arial 20 px | Keep titles at or under 60 characters, aim 50-55, keep under about 560 px in Arial 20 px |
| AIO cards cut at about 53 characters | True only for video cards; web cards fit up to about 65 | Aim 50-55; 48-52 for video pages; Zone 1 in the first 45-48 |
| Descriptions cut at 920 px of Arial 14 px | Cut at roughly 155-165 characters (834-1,200 px) | Aim 145-155, upper limit about 160 |
| Dated snippets lose about 15 characters | Confirmed: 14-15 characters | 130-145 for pages that show a date |
| (not covered) | AI cards show about 80 characters of the snippet | Put the core message in the first 80 characters |
| (not covered) | AI cards keep the end brand that organic titles drop | Brand only if the whole title, brand included, stays at or under 60 |

## Setup

| Item | Value |
|---|---|
| Date | 26 Nov 2026 |
| Browser | Google Chrome, desktop, Windows 11, personalized results off (`pws=0`) |
| Viewport | 1536 CSS px wide, device pixel ratio 1.25 |
| Location and language | `gl=us`, `hl=en`, `pws=0`, plus a UULE parameter for United States |
| AI Mode | Same kind of queries with `udm=50` |
| Method | Live browser test, one results page at a time; results reviewed by the author. No crawler, scraping service or search API. |

**Queries (Search):** what is a credit score; how to write a good meta description; what is inflation; how does compound interest work; what is technical seo; how to calculate bmi; benefits of intermittent fasting; how to start a vegetable garden; what is a price to earnings ratio; how to lower blood pressure naturally; what is a roth ira and how does it work; how to improve sleep quality; what is schema markup; how does a heat pump work; how to reduce screen time; what is content marketing.

**Queries (AI Mode):** what is inflation; how to write a good meta description; benefits of intermittent fasting.

**Sample:** 16 Search pages, 116 organic titles, 116 organic snippets, 160 AI Overview source cards (after clicking "Show all"), 3 AI Mode pages with 30 source cards, and 192 truncated card snippets.

## Method

The script in [`src/live-test/serp-layout-inspector.js`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/serp-layout-inspector.js) was run on each results page after the AI Overview finished loading. For every title and snippet it reads the computed font, the box width and the line clamp, measures the text width with the page's own font through the Canvas API, and records two kinds of cut:

* **Cut by Google:** the text itself ends with "..." (shortened before it reached the browser).
* **Clipped by CSS:** the element's content is taller than its box (`-webkit-line-clamp` hid the rest).

To compare with the old pixel rules, it also measures every title in Arial 20 px and every snippet in Arial 14 px. For card snippets it counts how many characters are actually visible. For a few cut titles, the live page was opened to read the real `<title>`.

All rows are in the [raw data file](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/data/2026-11-26-google-serp-ai-cards.json). [`src/live-test/analyze.py`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/analyze.py) recomputes every count and length in this report from it. Three things were read separately and are not in the data file: the card fonts (14 px weight 500 titles, 12 px snippets), the 98-character raw title of Google's snippet doc, and the real titles of the cut results in the examples table.

**What the published data leaves out.** The title and snippet text, URL paths and user agent strings were removed from both raw data files before publishing, because that text belongs to the sites that wrote it and no number in this report needs it. Character counts, pixel widths, fonts, line counts, cut and clip flags, queries and host names are all kept, and both analysis scripts give the same results on the published files.

## Results in detail

### Organic titles (116)

| Group | Count | Characters | Width on screen | Width in Arial 20 px |
|---|---|---|---|---|
| Shown in full | 104 | 9 to 63 | up to 614 px | up to 554 px |
| Cut by Google | 12 | 45 to 62 (with " ...") | 396 to 596 px | 391 to 540 px |

The two short cuts (45 and 46 characters) were very long titles; for example the Federal Reserve's 104-character title was cut to 45. Google seems to cut those at an earlier word boundary.

Examples checked against the live page:

| Page | Real title | Shown in the SERP | Shown on the AI card |
|---|---|---|---|
| bestversionmedia.com | 66 chars | 55 chars, cut | not cited |
| axismaxlife.com (BMI calculator) | 87 chars | 59 chars, cut | not cited |
| swansonsnursery.com | 91 chars | 52 chars, cut | not cited |
| federalreserve.gov | 104 chars | 45 chars, cut | not cited |
| developers.google.com (snippet doc) | 98 chars | 54 chars (Google's own title link) | AI Overview: 54 chars, fits. AI Mode: full title, clipped after 2 lines |
| schwab.com (inflation) | not fetched | 50 chars, brand dropped | 67 chars with "- Charles Schwab" |

### Organic snippets (116)

| Group | Count | Characters | Width in Arial 14 px |
|---|---|---|---|
| Undated, shown in full | 33 | 41 to 163 (average 134) | 280 to 1,034 px |
| Undated, cut by Google | 41 | 143 to 199 (average 161) | 834 to 1,200 px |
| Dated, shown in full | 13 | 127 to 158 (average 147, including 14-15 date characters) | 812 to 1,005 px |
| Dated, cut by Google | 29 | 152 to 165 (average 159, including date) | 934 to 1,036 px |

112 snippets sat in a 652 px box; 2 results with an image on the right had a 484 px box. 114 of the 116 were set in Roboto 14 px; 2 were Google Sans 16 px.

### AI Overview source cards (160)

| Card type | Cards | Text box | Longest title that fit | 90% of fitting titles | Shortest title that clipped |
|---|---|---|---|---|---|
| Web page, square thumbnail | 84 | 237 to 250 px x 2 lines | 75 chars (483 px) | 65 chars or less | 68 chars (467 px) |
| Video, wide thumbnail | 53 | 194 to 208 px x 2 lines | 57 chars (371 px) | 52 chars or less | 52 chars (377 px) |
| No thumbnail | 9 | 307 to 326 px x 2 lines | 82 chars (527 px) | 72 chars or less | none seen |
| Short title (box shrinks to the text) | 14 | 94 to 276 px | 41 chars (276 px) | | none |

Widths in brackets belong to that same card. Character counts and widths overlap between fitting and clipped titles because the clip depends on where the line breaks fall: in video cards one title fit at 391 px while another clipped at 372 px.

30 of the 160 cards were clipped by CSS and 8 had already been cut by Google.

The spread inside each group comes from letter widths and from where the line breaks fall. A title with many wide letters (W, M, capitals) clips earlier than one with many narrow letters (i, l, t).

### AI Mode source cards (30)

| Card type | Cards | Longest title that fit | Shortest title that clipped |
|---|---|---|---|
| Web page, 250 px | 14 | 68 chars (433 px) | 77 chars (511 px) |
| Video, 194 to 197 px | 7 | 57 chars (365 px) | 64 chars (433 px) |
| No thumbnail, 326 px | 6 | 72 chars (476 px) | none seen |

### AI card snippets (192 truncated)

Visible characters: median 83 (range 21 to 122) across all card types; median 84 (range 68 to 95) in web page cards. Some card snippets were page text rather than the meta description.

## Mobile round

*As of 27 Nov 2026.*

The day after the desktop round, the same 16 Search queries were measured in Chrome's phone emulation, then 6 of them again at a wider phone width. Raw data: [`src/live-test/data/2026-11-27-google-mobile-serp.json`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/data/2026-11-27-google-mobile-serp.json). [`src/live-test/analyze_mobile.py`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/analyze_mobile.py) recomputes every number below from it and pairs each phone result with the same page in the desktop data.

| Item | Value |
|---|---|
| Date | 27 Nov 2026 |
| Browser | Chrome with mobile device emulation (Android 14, Pixel 8 user agent), device pixel ratio 2, personalized results off (`pws=0`) |
| Viewports | 375 x 812 CSS px (16 queries); 412 x 915 CSS px (6 of the same queries again) |
| Location and language | Same as the desktop round |
| Method | Live browser test, one results page at a time; results reviewed by the author. No crawler, scraping service or search API. |

### Mobile key findings

1. **Titles get two lines on a phone.** Organic titles are set in Google Sans Flex 22 px in a 343 px box, clamped to 2 lines. All 90 titles of 60 characters or less showed in full, titles up to 68 characters fit, and the shortest title not shown in full had 61. Of the 101 titles shown in full, 34 used one line and 67 used two.
2. **A phone usually shows as much of the title as desktop, or more.** Of 76 results found on both, 68 showed the same title, 7 showed more on the phone (the Federal Reserve page: 45 characters on desktop, 69 on the phone) and 1 showed fewer.
3. **Google's own title cut moves with the screen width.** At 375 px only 4 titles were cut by Google with " ..." (61 to 78 characters as served), and 5 more were clipped by the 2-line limit (67 to 71 characters, 54 to 64 visible). At 412 px the box grows to 380 px: all 28 titles of 60 characters or less still showed in full, titles up to 71 fit, and none were clipped.
4. **Snippets show about as much as on desktop.** Roboto 14 px, 3 lines in a 343 px box. Undated snippets up to 163 characters showed in full, and normal 3-line snippets that were cut kept 143 to 166 visible characters (average 156). With a date (13 to 15 characters), full snippets reached 158 and cut 3-line ones kept 140 to 167 (average 154). Paired with desktop: 45 of 76 showed the same, 29 a little less on the phone and 2 more. The often quoted mobile figure of about 118 to 121 characters (Portent, 2020) did not hold in this round.
5. **AI Overview source cards are narrower on a phone.** On mobile, "Show more" opens the AI Overview full screen with the source cards in a carousel. Titles are Google Sans 16 px, weight 500, 2 lines. Cards with a thumbnail have a 172 px title box: titles up to **43 characters** fit and clipping started at 44 (99 cards). Cards without a thumbnail (260 px) fit up to 60 and clipped from 67 (17 cards). Card snippets showed a median of 56 visible characters at 172 px and 90 at 260 px. These widths did not change at 412 px.
6. **Video results** in the result list use Google Sans 16 px in a 192 px box: titles up to 48 characters fit, and 22 of 37 were clipped.

### What it means for the SOP

The SOP numbers stay as they are; they remain the single source of truth for every surface. On a phone:

* a 50-55 character title (never over 60) showed in full in the normal result list, usually on two lines;
* a 145-155 character description showed in full or was cut near its end, close to where desktop cuts;
* AI source cards with a thumbnail show only about the first 43 title characters. That cut is fine as long as the keyword and promise lead the title, which is what Zone 1 already asks for.

Google's docs say titles and snippets are shortened to fit the device, and Google staff say a title shown shorter does not change ranking [research R1, R2, R17]. So a cut on a phone costs nothing in ranking; whether it costs clicks depends on what survives, which is why Zone 1 matters. That last point is reasoning, not a measured click result.

### Limits of the mobile round

* Phone emulation in desktop Chrome, not a real phone. One day, US results.
* AI Overview cards were identified by their style (16 px, weight 500, 2-line clamp, 172 or 260 px), not by their container. Visible title characters are missing for the first query and for the AI cards of the second.
* A round on a real Android phone and on Safari for iPhone is still open.

## Limits of this test

* One day, one country (US results), one desktop browser, one viewport width.
* Mobile was measured the next day in phone emulation, not on a real phone; see the mobile round above. Mobile layouts wrap titles onto more lines and use different widths.
* Google runs layout experiments all the time; the 20 px and 22 px title sizes on different queries in the same session show that.
* The samples per card type are small (53 video cards, 9 no-thumbnail cards). Treat the card numbers as a strong signal, not a constant.
* Some pages could not be opened for this check (HTTP 403), so the real title was compared for only a few cut results.

## Reproduce it

1. Open a Google results page with the parameters above and wait for the AI Overview.
2. Paste [`serp-layout-inspector.js`](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/src/live-test/serp-layout-inspector.js) into the DevTools Console.
3. Collect the JSON from your clipboard for each query.
4. Type each search yourself. Do not automate the searches or loop the script over a list of queries.
5. Use the script at your own risk, and follow each search engine's terms. It is provided as is, without warranty (see the license).

**A note on search engine policies.** The script only reads the page that is already open in your browser: it sends no queries and downloads nothing, much like inspecting a page in DevTools. Automated searching is a different matter. Google's spam policies treat scraping results for rank checking, and other "automated access to Google Search conducted without express permission", as a violation of its policies and Terms of Service, its Terms forbid automated access that goes against robots.txt, and both google.com and bing.com disallow `/search` in robots.txt. If you reproduce this, follow each search engine's terms and use an official API where one exists.

**This repository does not scrape Google or any other search engine.** It contains no code that sends searches, fetches result pages or automates a browser. The layout inspector reads only the page already open in your browser (the one action it takes is clicking that page's own "Show all" button so every source card is visible), and `page_audit.py` refuses search result URLs. The script keeps the text it reads so you can check your own results; remove the `t` fields before you share your data.

If you run it in another country, on mobile emulation or in a later month, please share your data through a [research contribution](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/research/research-v2.md).
