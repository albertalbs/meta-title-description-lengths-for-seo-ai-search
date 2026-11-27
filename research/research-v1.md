# Meta Title and Meta Description Lengths: Research v1

**How Google SERP, AI Overviews, AI Mode, Bing and social platforms display titles and descriptions, with sources**

| | |
|---|---|
| Version | Research v1, 26 Nov 2026 |
| Author | Albert Adaikkalam, [bestseo-tips](https://bestseo.tips) ([LinkedIn](https://www.linkedin.com/in/albertalbs/)) |
| License | Text under CC BY 4.0. Credit "Albert Adaikkalam, bestseo-tips" with a link to this repository when you reuse it. |
| Related | [Final SOP](../sop/meta-title-description-sop.md), [Nov 2026 live test](live-tests/2026-11-google-serp-aio-ai-mode.md), [Community research (v2)](research-v2.md) |

## Sources and responsibility

Every source cited here belongs to its author or publisher. I summarize their work in my own words and link to the original. I am not responsible for the content, accuracy or later changes of any source; pages get updated, moved or removed. Please read the original before you quote a number from it. If you are the author of a cited source and something here is wrong, or you want it removed, open an issue in this repository and I will fix it.

## How to read this file

Every finding carries an evidence level, so you can see how much weight it can hold.

| Level | Meaning |
|---|---|
| **Official** | Platform documentation or a public statement by platform staff (Google, Bing, OpenAI, Anthropic, Meta, X, LinkedIn, Perplexity). |
| **Measured** | A reproducible test with the method published. Our own Nov 2026 browser measurement is in this group. |
| **Study** | A published dataset or analysis by a third party (Zyppy, Ahrefs, Portent, McAlpin and others). |
| **Tool** | A limit or estimate built into an SEO tool. Useful, but it is the vendor's model of Google. |
| **Community** | Blog posts, threads, videos and single-site observations without a published dataset. |
| **Model** | Calculated from font metrics or layout math, not observed on a live page. |

Reference numbers in square brackets, like [R3], point to [section 15](#15-references).

---

## 1. Summary of findings

1. **Google sets no length limit.** Its docs say titles and snippets are shortened to fit the device. Google staff call character limits an industry rule of thumb. *(Official)* [R1, R2, R13]
2. **Desktop titles are no longer drawn in Arial 20 px.** In the Nov 2026 test every organic title was in Google Sans, at 20 px or 22 px. *(Measured)* [R60]
3. **Google cuts long titles on its side, before the page reaches the browser,** and adds " ...". Titles up to 63 characters showed in full; most cut titles kept 50 to 62 characters. Every title shown in full measured 554 px or less in Arial 20 px, close to Screaming Frog's 561 px estimate. *(Measured)* [R60]
4. **AI Overview and AI Mode source cards** show the title in Google Sans 14 px across 2 lines. On normal web cards 90% of the titles that fit were 65 characters or less, and the first clip came at 68. Video cards with a wide thumbnail clip from about 52 characters, which matches the popular "53 characters for AIO" idea. AI cards also keep the end brand that organic titles drop. *(Measured)* [R60]
5. **Descriptions get cut at roughly 155 to 165 characters,** including any date in front, which takes 14 to 15 characters. The old "920 px" figure did not hold in the test; cut snippets measured 834 to 1,200 px in Arial 14 px. *(Measured, matches Portent's Study)* [R60, R31]
6. **Google rewrites most titles and descriptions.** Titles: 61.6% (Zyppy, early 2022), 76.04% (McAlpin, Q1 2025). Descriptions: 62.78% (Ahrefs, 2020), 68% desktop and 71% mobile (Portent, 2020). *(Study)* [R26, R27, R30, R31]
7. **Length does not decide AI citations in Google.** Google says AI features have no extra requirements, and a 1,000-keyword study found title and description length did not predict AI Overview citation. *(Official, Study)* [R4, R37]
8. **Bing is stricter.** Its 2026 guidelines say missing, duplicate or very short titles and descriptions can reduce eligibility for Copilot grounding and citations. *(Official)* [R9]
9. **Meta descriptions are not a ranking factor, and title length is not either.** The title text still helps Google understand the page. *(Official)* [R6, R13, R16, R17]
10. **A check mark is not "3 to 4 characters" to Google.** That figure compares it with the thinnest letter. Against an average letter it is about 1.5 to 1.6 letters wide. Byte-counting tools are the more likely source of the "3 to 6 characters" effect. *(Model)* [section 4]
11. **On a phone, titles and snippets show about as much as on desktop.** In phone emulation (375 px) every title of 60 characters or less showed in full over up to 2 lines, and cut snippets kept about 140 to 167 characters. AI source cards with a thumbnail are the exception: about 43 title characters fit. *(Measured)* [R60]

---

## 2. What Google and other platforms officially say

### Google Search Central

**Title links** [R1, last updated 10 Dec 2025]. There is no limit on how long a `<title>` can be; Google shortens title links to fit the device. Google builds the title link from several sources: the `<title>` element, the main visible title on the page, headings such as the H1, `og:title`, other large or styled text, anchor text on the page, the text of links pointing to the page, and `WebSite` structured data. The advice is to write descriptive, concise titles, avoid boilerplate and repeated text, avoid keyword stuffing, and brand titles concisely with the site name at the start or end after a delimiter. Google may drop a repeated site name.

**Snippets and meta descriptions** [R2, last updated 20 Apr 2026]. No length limit; snippets are cut to fit the device width. Snippets come mostly from page content, and Google uses the meta description when it describes the page better than on-page text. Write a unique description for each page (a site-level description is fine for the home page and aggregation pages), start with your most important URLs if time is short, and for news or blog pages consider including the date or author. Controls: `nosnippet`, `max-snippet`, `data-nosnippet`.

**Site names** [R3, last updated 10 Dec 2025]. The site name is shown separately from the title link. Use `WebSite` structured data on the home page (`name` and `url` required, `alternateName` recommended). Google also looks at `og:site_name`, the title element and headings. Subdomains can have their own site name; subdirectories cannot.

**AI features and your website** [R4, last updated 10 Dec 2025]. To appear as a supporting link in AI Overviews or AI Mode, a page must be indexed and eligible to show a snippet. There are no extra requirements and no special optimizations: no new machine-readable files, AI text files, markup or special schema. `nosnippet`, `data-nosnippet`, `max-snippet` and `noindex` all apply to AI features in Search. The page says nothing about titles, descriptions or how sources are displayed.

**How Google generates titles (2021)** [R5, R6]. Danny Sullivan's August 2021 post said titles no longer change with the query, the system leans on the visible headline, prominent text and anchor text, and HTML title content was still used more than 80% of the time. For very long titles Google may pick the most relevant part instead of cutting the end. The September 2021 follow-up raised that to about 87% and named four cases where Google replaces titles: half-empty, obsolete (for example an old year), inaccurate, and micro-boilerplate. Neither post gives a length figure.

**Keywords meta tag (2009)** [R7]. Matt Cutts confirmed Google does not use the keywords meta tag in ranking, and that the description meta tag is not used for ranking either; it is sometimes shown as the snippet.

**SEO Starter Guide** [R8, last updated 10 Dec 2025]. A good title is unique to the page, clear, concise and accurate, and may include the site or business name. A meta description is a short, unique, one or two sentence summary. No length numbers anywhere in the guide.

**Publication dates** [R25]. Google's byline date doc explains how dates are picked; I did not find snippet length detail there.

### Google staff statements

| Who | When | What was said | Source |
|---|---|---|---|
| Gary Illyes | Search Central LIVE Q&A, Feb 2021 (transcript posted 25 Mar 2021) | Titles longer than the display space still have value. On length he said: "The title length, that's an externally made-up metrics." He added that there is a technical limit tied to how the index is built, but it is not a small number, and a title that fills the screen is probably too long. | [R13], coverage [R14, R15] |
| Martin Splitt | Mar 2021 | Google does not measure titles in pixels. | [R16] |
| John Mueller | Office hours, covered 22 Nov 2021 | Google has no recommended title length; rankings do not change when a title is shown shorter. | [R17] |
| John Mueller | On X, 11 Sep 2023 | The "155-160 characters" description figures said to come from Google's algorithm are made up. (Search Engine Roundtable's write-up adds that length does not matter for ranking.) | [R18] |

### Bing

**Webmaster Guidelines** [R9, page has no date; rewrite covered by SEJ on 27 Feb 2026, R10]. Section 13, on structuring content with clear HTML, says missing, duplicate or very short titles and meta descriptions may reduce indexing reliability, ranking, and eligibility for grounding and citations (the Copilot answer layer). No character limits are given. `NOCACHE` limits Copilot to the URL, title and snippet; `NOSNIPPET` and `data-nosnippet` block captions. The page also names a "data-snippet" attribute for allowed text; check the live wording before relying on it.

**How Bing picks titles** [R11, 24 Jun 2014]. Bing uses the title tag, Open Graph, prominent page text, anchor text and, as a last resort, the URL. Long titles may be cut and mobile titles can be shorter. No limit is stated.

**Site Scan** [R12]. The help page lists no title or description thresholds. The 65 or 70 character title figures and the 160 character description figure you see in some tools are not in any Bing document I could find.

### Open Graph and social platforms

**Open Graph protocol** [R19]. Required: `og:title`, `og:type`, `og:image`, `og:url`. Optional: `og:description` (one to two sentences), `og:site_name`, and `og:image:alt` (recommended). No length limits or image sizes.

**Meta (Facebook)** [R20, R21]. Leave branding out of `og:title`; `og:description` is a short summary. Images are cached by URL, so a changed image needs a new URL; the Sharing Debugger re-scrapes. Image: 1200 x 630 px or larger recommended, 600 x 315 minimum for large previews, 200 x 200 absolute minimum, about 1.91:1, 8 MB max.

**X (Twitter) Cards** [R22, R23, archived copies from May 2025; the live pages now redirect]. `twitter:title` up to 70 characters, `twitter:description` up to 200. Image under 5 MB, JPG, PNG, WEBP or GIF (no SVG), alt text up to 420 characters. X falls back to `og:title` and `og:description`. `summary_large_image` uses 2:1, at least 300 x 157, at most 4096 x 4096.

**LinkedIn** [R24, "last updated 3 years ago"]. Reads `og:title`, `og:image`, `og:description` and `og:url`. Image: at least 1200 x 627, 1.91:1, 5 MB max; images under 401 px wide show as a small thumbnail. No character limits.

**WhatsApp** [R54, listed in earlier research, not re-verified]. Meta's WhatsApp link preview doc is reported to say about 80 characters of description is enough, that OG markup should sit early in the HTML, and that large images may not show. Treat the 600 KB image figure as Community until verified.

### AI assistants outside Google

**OpenAI** [R32, R33]. `OAI-SearchBot` powers ChatGPT search, `GPTBot` is for training, `ChatGPT-User` acts for users and is not used for search inclusion. If you block `OAI-SearchBot` you drop out of ChatGPT search answers but may still show as a navigational link. robots.txt changes take about 24 hours. The publisher FAQ (archived copy, 28 Feb 2026; the live URL now redirects) said a disallowed page may be shown as just its link and page title, and `utm_source=chatgpt.com` is added to referral links. Nothing on title or description length.

**Anthropic** [R34, R35]. `ClaudeBot` is for training, `Claude-User` fetches pages for users, `Claude-SearchBot` indexes for search quality; control is through robots.txt. Claude's web search tool returns the URL, title and page age of each result, and citations carry the URL, title and up to 150 characters of cited text. So your page title becomes the citation label.

**Perplexity** [R36]. `PerplexityBot` surfaces and links sites in Perplexity search and is not used for model training; `Perplexity-User` acts for users. Nothing on titles or meta tags.

---

## 3. How Google displays titles and descriptions

### What was measured on desktop (US results)

*As of 26 Nov 2026.*

| Element | Font | Box | How it is cut | Evidence |
|---|---|---|---|---|
| Organic title | Google Sans 20 px (54 of 116) or 22 px (62 of 116) | One line, up to about 614 px on screen | By Google, with " ..." in the text | Measured [R60] |
| Organic snippet | Roboto 14 px | Two lines of 652 px (484 px next to an image) | By Google, with "..." in the text; no CSS clipping seen | Measured [R60] |
| AI card title | Google Sans 14 px, weight 500 | 2 lines; 237-250 px (web), 194-208 px (video), 307-326 px (no thumbnail) | By CSS line clamp, sometimes after Google already shortened it | Measured [R60] |
| AI card snippet | Google Sans 12 px | 2 lines | About the first 80 characters show (median 84 in web cards) | Measured [R60] |

The important part is the second column of the last row: Google decides most cuts on its servers. The browser only clips the AI cards.

### What was measured on a phone (phone emulation, US results)

*As of 27 Nov 2026.*

| Element | Font | Box | How it is cut | Evidence |
|---|---|---|---|---|
| Organic title | Google Sans Flex 22 px | Up to 2 lines of 343 px (380 px at a 412 px screen) | Rarely: all 90 titles of 60 characters or less showed in full; titles up to 68 fit; a few longer ones were cut by Google or by the 2-line clamp | Measured [R60] |
| Organic snippet | Roboto 14 px | 3 lines of 343 px | Full up to 163 characters; cut 3-line snippets kept 143 to 166 (140 to 167 with a date) | Measured [R60] |
| AI card title, with thumbnail | Google Sans 16 px, weight 500 | 2 lines of 172 px | Up to 43 characters fit; clipping from 44 | Measured [R60] |
| AI card title, no thumbnail | Google Sans 16 px, weight 500 | 2 lines of 260 px | Up to 60 characters fit; clipping from 67 | Measured [R60] |
| AI card snippet | Google Sans 12 px | 2 lines | Median 56 visible characters (172 px cards), 90 (260 px cards) | Measured [R60] |

A phone showed as much of the organic title as desktop, or more, for 75 of 76 pages found on both. Mobile AI source cards with a thumbnail are the tightest surface measured anywhere in this research. Zyppy's current guide also says mobile can show longer titles than desktop, often up to about 70 to 80 characters [R85]. Full detail: the mobile round in [the live test report](live-tests/2026-11-google-serp-aio-ai-mode.md#mobile-round).

### Older figures and where they come from

| Figure | Surface | Where it comes from | Evidence | Status in Nov 2026 |
|---|---|---|---|---|
| 580-600 px at Arial 20 px | Desktop title | Most SERP preview tools [R39, R40] | Tool | A bit generous: every title shown in full measured 554 px or less in Arial 20 px, and the display font changed |
| 561 px and 60 characters | Desktop title | Screaming Frog warning thresholds [R41] | Tool | Closest to what was measured; good as an audit flag |
| 920-960 px at Arial 14 px | Desktop description | Older preview tools and guides [R39, R40] | Tool | Did not hold: cut snippets measured 834-1,200 px |
| 985 px and 155 characters | Desktop description | Screaming Frog [R42] | Tool | Closer to what was measured |
| Peak 156, drop after 165; dated 138-148 | Desktop description | Portent, 30,000 keywords [R31] | Study | Matches the measurement |
| Peak 118, drop after 121; dated cut after about 105 | Mobile description | Portent [R31] | Study | Did not hold in the mobile round: cut 3-line snippets kept 140 to 167 characters [R60] |
| About 105-120 characters | Mobile description | SignalScaler and other tools [R39] | Tool | Too low in the mobile round (see the row above) [R60] |
| Mobile titles wrap to 2 lines | Mobile title | NitroSERP, Spotibo and others [R40, R43] | Tool, Community | Confirmed: up to 2 lines, and every title of 60 characters or less showed in full [R60] |

Screaming Frog itself says its thresholds are estimates that track Google's pixel cut, which Google changes often [R41, R42].

### Two layers of cutting

People often talk about "truncation" as one thing. On today's Google there are two:

1. **Server-side shortening.** Google sends a title or snippet that already ends in "...". Your CSS-free text never reaches the browser in full. This is what decides the organic title and snippet you see.
2. **CSS line clamping.** The browser hides whatever does not fit in the box (`-webkit-line-clamp: 2`). This only showed up on AI Overview and AI Mode source cards.

Both are driven by width, not by a fixed character count, which is why the same number of characters can fit in one title and get cut in another.

---

## 4. Character and pixel widths

Arial and Helvetica share the same widths, so the numbers below are standard. At 20 px, 1 em is 20 px.

| Character | Width at Arial 20 px | Times the letter "i" | Times an average letter (about 10.5 px) |
|---|---|---|---|
| i, l | 4.44 px | 1.0 | 0.4 |
| pipe (\|) | 5.20 px | 1.2 | 0.5 |
| space, full stop, t | 5.56 px | 1.3 | 0.5 |
| hyphen (-) | 6.66 px | 1.5 | 0.6 |
| s | 10.00 px | 2.3 | 1.0 |
| a, e, o | 11.12 px | 2.5 | 1.1 |
| A | 13.34 px | 3.0 | 1.3 |
| w | 14.44 px | 3.3 | 1.4 |
| G | 15.56 px | 3.5 | 1.5 |
| check mark (U+2713), drawn from a fallback font | about 16.60 px | 3.7 | 1.6 |
| m, M | 16.66 px | 3.8 | 1.6 |
| W | 18.88 px | 4.3 | 1.8 |
| em dash (U+2014) | 20.00 px | 4.5 | 1.9 |
| emoji check mark (U+2705) | about 23.44 px | 5.3 | 2.2 |

*(Model, from standard font metrics; the two check marks depend on the fallback font on each device.)*

**The "a tick counts as 3 to 4 characters" idea.** It is true only if you compare the check mark with "i" or "l", the thinnest letters. Against a normal letter like "a" (11.12 px), the check mark (U+2713) is about 1.5 letters and the emoji (U+2705) about 2.1. So on screen a check mark costs you one or two characters of room, not three or four.

**Where "3 to 6 characters" really comes from.** Text encoding. Plain letters take 1 byte in UTF-8. A check mark (U+2713) takes 3 bytes, and emoji forms with the variation selector (U+FE0F), such as a heavy check mark followed by U+FE0F, take 6 bytes and count as 2 in JavaScript's `.length`. A CMS field, plugin or database that counts bytes or code units will charge you 2 to 6 "characters" for one symbol. *(Model, from the Unicode encoding rules)*

**Practical point.** Check marks and emojis also get filtered out of titles by Google often, especially when they look promotional. Trademark symbols (TM, R) survive more often. *(Community, from tool vendors and agencies [R44, R45, R46])*

**Other scripts.** Chinese, Japanese and Korean characters are full width, about twice a Latin letter, so a 60-character English limit becomes roughly 30 characters there. Check pixel width for every language. *(Model)*

**Bold query terms are wider.** Google may bold words that match the query. Bold text in common sans fonts runs roughly 10-13% wider, so a description that is right at the limit can lose a few characters when several words are bolded. *(Model)*

---

## 5. Title rewrites

### Zyppy (Cyrus Shepard), data from early 2022 [R26, coverage R28]

80,959 titles across 2,370 sites. Google changed 61.6% of them in some way. *(Study)*

| Factor | Finding |
|---|---|
| Length 51-60 characters | Lowest rewrite rate, 39-42% |
| Over 60 characters | More than 76% rewritten |
| Over 70 characters | 99.9% rewritten |
| 20 characters or fewer | More than half rewritten |
| 1-5 characters | 96.6% rewritten |
| Square brackets | 77.6% rewritten, 32.9% removed |
| Parentheses | 61.9% rewritten, 19.7% removed |
| Dashes as separators | Removed 19.7% of the time |
| Pipes as separators | Removed or replaced 41.0% of the time |
| Number in title but not in H1 | Number lost 25.8% of the time |
| Number in both title and H1 | Number kept 97.3%, removed 2.3% |

A "20.6% rewrite rate when the H1 matches the title" is quoted widely, including in research I started from. I could not find it in the study's text; it may be in a chart image. Treat it as unconfirmed. The direction is still supported by Google's own doc (the H1 is one of the sources for title links) and by the number data above.

### John McAlpin, Q1 2025 [R27, R29]

24,886 observations: 18,924 changed, 5,962 unchanged, so **76.04%** changed. Unchanged titles averaged **44.47 characters** and 7.39 words; changed ones averaged **62.58 characters** and 10.40 words. Changed titles kept 35.02% of their original words, and an average of 2.71 words were removed. 84.87% of unchanged titles were 30-60 characters long, and length management explained 8.3% of changes. *(Study)*

One discrepancy to know about: the Search Engine Land version says only the top 20 results were analyzed, while McAlpin's own page says the first 50 pages of results. The Search Engine Land version also dates Shepard's study to 2023.

Further breakdowns quoted from McAlpin's data in industry coverage [R47]: brand names were the most common removal (63% of changed titles), rewrite rates rose with search volume (75.17% at 101-1,000 searches to 79.23% at 100,000+), commercial and informational titles were changed at almost the same rate (75.97% and 76.17%), and YMYL titles kept the target keyword less often (19.63%) than other topics (26.35%). *(Study, listed in earlier research, not re-verified)*

### Other numbers

* **Moz (Dr. Pete Meyers):** 57,832 titles, 58% rewritten; Moz advises keeping titles under 60 characters, which displays correctly about 90% of the time. *(Study, Tool)* [R38]
* **Google, Sep 2021:** the title element is used about 87% of the time. The "13% replaced" figure you sometimes see is only the implied remainder; Google did not state it. *(Official)* [R6]

### Why titles get rewritten

Putting the official and study sources together, the common causes are: the title is too long or too short; it is boilerplate repeated across pages; it is out of date (an old year); it does not match the visible H1 or content; it stacks separators or brackets; it repeats keywords; or it carries a brand name that Google already shows as the site name. *(Official, Study)* [R1, R6, R26, R27]

### Separators: pipe or dash?

The evidence points both ways, so do not treat either as a rule.

* **Semrush SplitSignal** [R48, 3 Nov 2021]: an Australian ecommerce site changed the pipe before its brand to a dash on 400 product pages for 21 days. Clicks rose 9%, with no significant change in rankings or impressions. CTR went up, but no percentage or confidence level is published. *(Study)*
* **Koozai** [R49, 15 Aug 2022]: 20 pages over 3 months. Google rewrote 30% of dash titles and 80% of pipe titles, but CTR was higher with pipes (0.91% against 0.81%), and Koozai ended up recommending pipes. *(Study, small sample)*

My reading: a dash or colon inside the title is the safer default because Zyppy's and Koozai's data both show fewer rewrites. A pipe before an end brand is fine; if Google swaps it, nothing important is lost.

---

## 6. Meta description rewrites

### Ahrefs, 2020 [R30]

Across 20,000 keywords, Google rewrote **62.78%** of meta descriptions (59.65% for high-volume terms, 65.62% for long tail). On 192,656 pages, descriptions that were too long were rewritten 61.46% of the time and those within limits 63.69%, so length barely changed the outcome. 40.61% of descriptions were too long, and 25.02% of top-ranking pages had no meta description at all. *(Study)*

### Portent, 2020 [R31]

30,000 non-brand keywords tracked in STAT. Google rewrote **71%** of page-one descriptions on mobile and **68%** on desktop. The "70.87%" figure quoted in some articles does not appear in the study. *(Study)*

Portent's length data is the best published source on dates in snippets:

* Desktop: displayed snippets peak at 156 characters and fall away after 165. A second bump at 142 comes from snippets that start with a date. Without a date, 150-160 characters is fully displayable; with a date, Portent recommends 138-148.
* Mobile: undated snippets peak at 118 and fall after 121; dated snippets are mostly cut after about 105.

**What this means.** Description length is not what makes Google rewrite. Relevance is: Google swaps in page text when it matches the query better. Length only decides where your own text gets cut when Google does use it.

---

## 7. AI Overviews and AI Mode (AEO and GEO)

### What Google says

Only that AI features use the same eligibility as Search snippets, need nothing extra, and respect the snippet controls [R4]. Google has published nothing about how source cards display titles.

### What was public before this research

I found **no public, measured, reproducible study** of how AI Overview or AI Mode source cards cut titles. The figures in circulation are either layout models (for example, "a 235 px column at 16 px fits about 53 characters", a calculation that turned out to use the wrong font size) or anecdotes. One blog claims a 38-character visible budget for the inline citation chip label, based on 19 client sites, without publishing data [R56]. *(Community)*

UI tests reported in 2025 and 2026 include hover pop-up links in AI Overviews and AI Mode, and citation cards moved to the bottom of the AI Overview [R50, R51]. *(Community, listed in earlier research, not re-verified)* These show the card layout is a moving target.

### Does length affect citation?

TripleDart studied 1,000 US B2B SaaS keywords [R37]. Cited pages had titles averaging 57.5 characters and skipped pages 56.5; descriptions averaged 148.6 and 150.1. The difference was inside the study's noise range. Title and description length did not predict who got cited. *(Study)*

### What was measured

See section 13 for detail. In short: AI cards use Google Sans 14 px over 2 lines; on web cards 90% of fitting titles were 65 characters or less and the first clip came at 68; video cards clip from about 52 characters; cards without a thumbnail fit up to 82; the card snippet shows about 80 characters; AI cards keep the end brand that organic titles drop; and AI Mode once showed a page's full 98-character HTML title on its card while the SERP showed a 54-character title link. *(Measured)* [R60]

### Answer placement

A common recommendation in the SEO community is a "40-60 word direct answer block" under the H1. Google does not ask for this. A more natural version of the same idea: **answer the main question in the first 100 words or the first screen, naturally, not as an artificial block.** That serves readers and gives retrieval systems a clean passage to quote. *(Community)* [R57, R58, R59]

---

## 8. Other AI assistants and AI search optimization

| Assistant | Crawler to allow | What it does with your title | Evidence |
|---|---|---|---|
| ChatGPT search | `OAI-SearchBot` | A page it cannot read may still show as its link and title | Official (archived FAQ) [R32, R33] |
| Claude | `Claude-SearchBot` (search), `Claude-User` (user fetches) | The title is passed with every citation as its label | Official [R34, R35] |
| Perplexity | `PerplexityBot` | Not documented | Official [R36] |
| Copilot | `bingbot` | Missing, duplicate or very short titles and descriptions can reduce grounding and citation eligibility | Official [R9] |

None of these platforms publish a title or description length. The practical takeaway is that a clean, descriptive title under 60 characters works as a citation label everywhere.

---

## 9. Open Graph and social previews

| Platform | Title | Description | Image | Evidence |
|---|---|---|---|---|
| Open Graph protocol | Required, no limit | Optional, one to two sentences | Required, no size | Official [R19] |
| Facebook | Leave branding out | Short summary | 1200 x 630 recommended, 600 x 315 min for large, 8 MB max | Official [R20, R21] |
| X | Up to 70 characters | Up to 200 characters | 2:1, at least 300 x 157, under 5 MB | Official, archived [R22, R23] |
| LinkedIn | No limit stated | No limit stated | At least 1200 x 627, 5 MB max | Official [R24] |
| WhatsApp | About 65-81 characters seen in 2 lines | About 80 characters | Small file sizes preview more reliably (600 KB is often quoted) | Community [R52, R54] |
| X in the browser (2023) | About 47 characters visible | About 85 characters visible | n/a | Community [R52] |
| LinkedIn compact cards | About 70-119 characters visible | Often hidden | n/a | Community [R53] |

What you see on X has changed since 2023: link cards now often show the image with only a short headline or the domain overlaid, so do not rely on the description being shown there. *(Community)*

**Model for one set of tags:** keep `og:title` at 47-55 characters with the core message in the first 47, `og:description` at 80-110 with the core in the first 80, and an image of 1200 x 630 with key content in the center. That fits every platform above. *(Model)*

---

## 10. Title tests, case studies and practitioner views

Controlled tests are rare and vendor-run, so read each as one site's result.

| Test | What changed | Result | Source |
|---|---|---|---|
| SearchPilot, Jan 2022 | Brand name moved to the front of city-page titles | More than 15% more organic traffic | [R61] |
| SearchPilot, Feb 2023 | Brand name plus "Canada" appended | +9%, below 95% confidence | [R62] |
| SearchPilot, Jul 2022 | Cut-off travel titles shortened (removed "Find", "Book" and state names) | +11%; the price became visible in the SERP | [R63] |
| SearchPilot, Dec 2020 | Current month and year added to listing titles | +5%, described as conclusive | [R64] |
| Semrush SplitSignal, Nov 2021 | Pipe before brand changed to a dash, 400 product pages | +9% clicks | [R48] |
| Koozai, Aug 2022 | Pipes against dashes, 20 pages | Fewer rewrites with dashes, higher CTR with pipes | [R49] |

Two lessons show up more than once: making sure the important part is not cut off pays (the shortening test), and freshness signals like a month or year can help when the content really is current.

### What well-known SEO practitioners say

I looked for public statements on titles and descriptions from well-known practitioners many SEOs follow. Each item is my summary; follow the link for the original.

* **Lily Ray** (Amsive, Aug 2021) [R73] described Google's Aug 2021 title change as far wider than earlier rewrites, with Google swapping in H1s and other page text. She cited RankRanger data showing the average mobile title length in results fell from 55.6 to 53.9 characters on 17 Aug 2021, and noted the HTML title still counts for ranking. In Apr 2023 she said Google had become "much more aggressive with re-writing and shortening" title links [R74]. *(Community)*
* **Rand Fishkin** (Moz Whiteboard Friday, Mar 2015) [R75] showed that headlines that win social clicks, headlines that rank and headlines that convert barely overlap, so decide which job a page's title has to do before you write it. *(Community)*
* **Mark Williams-Cook** (LinkedIn, Jul 2025) [R76, coverage R77] shared SEOTesting tests in which pages with no meta description got a small, statistically significant organic traffic lift of about 3%. He estimates Google replaces about 80% of descriptions and advises against writing them by hand. His tips collection [R78] adds that the right title length is whatever describes the page uniquely and briefly, that the brand goes after the page description, and that descriptions affect clicks, not rankings. *(Study for the tests, Community for the tips)*
* **Chris Long** (LinkedIn, Oct 2025) [R79] argued that meta descriptions still matter for AI search, because ChatGPT search results carry a snippet field that sometimes comes from the meta description. A commenter disputed how he read that field, so treat it as an open question. *(Community)*
* **Darren Shaw** (Whitespark, Apr 2021) [R80] recommends local page titles built from top keywords, then locations (nearby cities and neighborhoods), then something catchy. He calls 50-60 characters a display limit, not a ranking limit: words past the cut still count. He suggests small businesses leave the brand out, since Google may add it. He cites Joel Headley's test (16% more ranking keywords after adding five localities) and a Moz title cleanup with a 20% traffic uplift. His Oct 2025 newsletter [R81] repeats the advice to add neighborhood names. *(Community, citing tests)*
* **Barry Schwartz** (Search Engine Roundtable) has reported most of Google's statements on this topic: the Aug 2021 title change and the "more than 80% HTML title" figure [R82], Gary Illyes on longer titles having value [R14], titles not being measured in pixels [R16], Eric Wu's 2023 sample with 70% of page-one titles rewritten and 60% of rewrites removing the brand [R74], og:title as a title link source (2024) [R83], and John Mueller (Feb 2026) saying a title unrelated to the content can confuse Google [R84]. *(Community reporting of Official statements)*

**How these views shape the SOP**

* **Going past 60 characters on purpose.** Darren Shaw and Gary Illyes both say words past the display cut still count. The SOP's 60-character limit is a display rule for CTR, so the SOP now allows a deliberate exception (for example local pages that list service areas), as long as Zone 1 is complete and you accept the cut and a higher rewrite rate (over 76% for titles over 60 characters in Zyppy's data).
* **Pages without a description.** The SEOTesting result is real counter-evidence. The SOP still asks for descriptions on important pages, because Bing says missing descriptions can reduce Copilot citation eligibility [R9], social cards use them, and AI search tools may use them (Chris Long). For large templated page sets, testing "no description" against "template description" is a fair experiment.
* **Brand on rewrites.** Eric Wu's 60% brand-removal figure fits our own finding that organic titles drop the brand while AI cards keep it.

---

## 11. Writing best practices the sources agree on

These come from Google's docs [R1, R2, R8], Bing's guidelines [R9], and the guides and studies listed in section 15. Where sources disagree, I note it.

* **One primary keyword,** placed early in the title and used once. Repeating it or listing variations is keyword stuffing, which Google names as a reason to rewrite.
* **One or two related (semantic) terms** in the description, written as a normal sentence, so it covers the topic without repeating the title.
* **Match the page.** The title and description should describe what the page actually says. Mismatch is one of Google's four named rewrite cases ("inaccurate").
* **Unique per URL.** Boilerplate and repeated patterns get replaced; Bing calls out duplicates directly.
* **Match intent and page type.** A how-to, a product page, a category and a local page need different promises.
* **Use proof.** A number, a time frame or a sample size that the page backs up gives a reason to click.
* **Brand with restraint.** Google shows the site name separately, so on content pages the brand often costs space for nothing. On brand-led pages (home, about, contact, pricing, product), a short brand after a delimiter is fine. SearchPilot found brand-first titles helped city pages for one site, so brand position is worth testing, not assuming.
* **No boilerplate words** such as "Home", "Untitled" or "Welcome".
* **Dates only when updated.** An old year is one of Google's "obsolete" rewrite cases; a new year on unchanged content is misleading.
* **Clean formatting.** One separator, parentheses rather than brackets, no ALL CAPS, no emojis or decorative symbols.
* **Write for the reader.** The click is earned by clarity, not by hitting a character count exactly.

---

## 12. Corrections to commonly repeated claims

| Claim you will see | What I found | Evidence | Source |
|---|---|---|---|
| Google titles are displayed in Arial 20 px | Google Sans at 20 or 22 px in Nov 2026; the cut point still fits an Arial 20 px model (full titles at most 554 px) | Measured | [R60] |
| Descriptions are cut at about 920 px | Cut snippets measured 834-1,200 px; the cut behaves like roughly 155-165 characters | Measured | [R60] |
| AI Overview cards cut titles at 53 characters | Only video cards (wide thumbnail, first clip at 52); on web cards 90% of fitting titles were 65 characters or less, first clip at 68 | Measured | [R60] |
| The AI card shows the same title as the organic result | AI cards often keep the end brand that the organic title drops (one finance page: 50 characters in the SERP, 67 on the AI card) | Measured | [R60] |
| "Google rewrites 76% of titles when they exceed 60 characters" | Two studies merged: 76.04% is McAlpin's overall Q1 2025 rate; "over 76% for titles over 60 characters" is Zyppy's early 2022 data | Study | [R26, R27] |
| A check mark counts as 3-4 characters | Only compared with "i"; about 1.5 to 1.6 letters against an average letter; byte counters explain bigger counts | Model | section 4 |
| Portent found 70.87% of descriptions rewritten | The study says 71% mobile and 68% desktop | Study | [R31] |
| Matching the H1 cuts rewrites to 20.6% (Zyppy) | Not in the study text; unconfirmed | Study | [R26] |
| Google said it replaces 13% of titles | Google said titles are used about 87% of the time; 13% is only implied | Official | [R6] |
| Zyppy's study is from 2021 | Data from early 2022 | Study | [R26, R28] |
| `og:image` feeds AI Overview card thumbnails | No source found that confirms this | Not confirmed | n/a |
| Bing limits titles to 65 or 70 characters and descriptions to 160 | Third-party tools only; not in any Bing document | Tool | [R12] |
| Google added a Search Console opt-out for AI features in June 2026 | Not found in any source I checked | Not confirmed | n/a |
| Pipes to dashes gave "+9% CTR" | It was +9% clicks; no CTR percentage or confidence level was published | Study | [R48] |
| Google measures titles in pixels | Google staff say they do not; pixels are a good model of where cuts land | Official | [R16] |

---

## 13. Our own research (live measurement)

*As of 26 and 27 Nov 2026.*

Google's rendering was measured directly in a live browser test on 26 Nov 2026 (no crawler, scraping service or search API; results reviewed by the author): 16 search pages, 116 organic titles, 116 organic snippets, 160 AI Overview source cards, and 3 AI Mode pages with 30 source cards, US results in English. The full method, tables and limits are in [the live test report](live-tests/2026-11-google-serp-aio-ai-mode.md). The script is [`src/live-test/serp-layout-inspector.js`](../src/live-test/serp-layout-inspector.js), every row is in [`src/live-test/data/2026-11-26-google-serp-ai-cards.json`](../src/live-test/data/2026-11-26-google-serp-ai-cards.json), and [`src/live-test/analyze.py`](../src/live-test/analyze.py) recomputes every count and length from it; the card fonts and the real titles of cut results were read separately. *(Measured)*

On 27 Nov 2026 a mobile round was added in phone emulation (375 and 412 px wide, the same 16 queries). Its results are in [section 3](#what-was-measured-on-a-phone-phone-emulation-us-results) and in the live test report; the rows are in [`src/live-test/data/2026-11-27-google-mobile-serp.json`](../src/live-test/data/2026-11-27-google-mobile-serp.json) and [`src/live-test/analyze_mobile.py`](../src/live-test/analyze_mobile.py) recomputes them. *(Measured)*

### Title font and width

All organic titles were Google Sans: 54 at 20 px and 62 at 22 px. Both sizes appeared on different queries in the same session, which points to an ongoing layout test. Titles stay on one line and never wrapped.

### Where Google cuts titles

104 titles showed in full, up to 63 characters. 12 were cut by Google; most kept 50-62 characters including " ...". Measured in Arial 20 px, every title shown in full was 554 px or less, and every cut title with its dots was 540 px or less. Two short cuts (45 and 46 characters) came from very long titles: the Federal Reserve's 104-character title was cut to 45, so Google seems to cut those at an earlier word boundary.

Live checks against the real `<title>`:

| Page | Real title | Shown in the SERP |
|---|---|---|
| bestversionmedia.com | 66 characters | 55, cut |
| axismaxlife.com (BMI calculator) | 87 characters | 59, cut |
| swansonsnursery.com | 91 characters | 52, cut |
| federalreserve.gov | 104 characters | 45, cut |

### AI cards keep the end brand

This was the surprise of the test. Google shows the site name separately above organic results, so it often trims the brand from the organic title. The AI card keeps it. Charles Schwab's inflation page showed 50 characters in the organic result and 67 on the AI card, ending in "- Charles Schwab". Chase showed 36 against 44, Yoast 37 against 45 and FIU 35 against 59. An end brand that costs nothing in the organic result uses up AI card space.

### AI card widths by type

| Card type | Cards | Text box | Fits (largest seen) | 90% of fitting titles | First clip seen |
|---|---|---|---|---|---|
| Web page, square thumbnail | 84 | 237-250 px x 2 lines | 75 characters | 65 characters or less | 68 characters |
| Video, wide thumbnail | 53 | 194-208 px x 2 lines | 57 characters | 52 characters or less | 52 characters |
| No thumbnail | 9 | 307-326 px x 2 lines | 82 characters | 72 characters or less | none seen |

30 of the 160 cards were clipped by CSS and 8 had already been cut by Google. AI Mode used the same card design: its web cards fit up to 68 characters and first clipped at 77; video cards fit up to 57 and clipped from 64; no-thumbnail cards fit up to 72.

### AI card snippets

The snippet under each card title is Google Sans 12 px over 2 lines. Across 192 truncated card snippets the visible text had a median of 83 characters (range 21-122); in web page cards the median was 84 (range 68-95). Some card snippets were page text rather than the meta description, including heading markup. Do not count on your description appearing there, but if it does, only about the first 80 characters show.

### AI Mode titles

For Google's own snippet documentation page, the SERP and the AI Overview card showed the 54-character title link "How to Write Meta Descriptions | Google Search Central", while the AI Mode card showed the full HTML title (98 characters raw, 94 after collapsing spaces) and clipped it after 2 lines. One example is not a rule, but it means AI Mode may show your raw `<title>`, so the raw title needs to read well too.

### Snippet budget and dates

Organic snippets are Roboto 14 px in two lines of 652 px (two results with an image had a 484 px box); none were clipped by CSS. Undated snippets shown in full ran up to 163 characters; cut ones kept 143-199 (average 161). The date plus separator took 14-15 characters, and dated snippets shown in full were at most 158 characters including the date, leaving about 143-144 for the description. Cut dated snippets averaged 159 characters.

### The 920 px figure

Cut snippets measured 834-1,200 px in Arial 14 px, a wide spread that sits mostly above the 920 px figure many guides repeat. A character budget of roughly 155-165, as in Screaming Frog's 155 characters and Portent's peak at 156 with a drop after 165, describes the measured data better than any single pixel width.

---

## 14. Open questions and what to test next

* **Mobile on a real phone.** Mobile was measured once, in phone emulation on 27 Nov 2026 (see the live test). A round on a real Android phone and in Safari on an iPhone would confirm the widths, especially the 172 px AI card.
* **Other countries and languages.** All data is US English. Card widths and cut points may differ by market and script.
* **Where AI Mode gets its card title.** One page showed the raw HTML title; others showed Google's title link. A larger sample with live `<title>` checks would settle it.
* **How often AI cards keep the brand.** At least six pages kept an end brand on the AI card that the organic title dropped (including Charles Schwab, Chase, Yoast and FIU, plus a price-to-earnings page and a Roth IRA page). A larger sample would show whether this is the rule, and whether a short brand placed first behaves differently.
* **Card widths at other viewports.** The viewport was 1536 px. The right-rail cards may be narrower or wider on other screens.
* **The 20 px and 22 px title test.** If Google settles on 22 px Google Sans, fewer characters will fit on screen, but the server-side cut may stay where it is. Worth re-checking every few months.
* **Whether `og:image` is used for AI card thumbnails.** No source confirms it; a controlled test on a few pages could.
* **Bing and Copilot display.** No measurement of Bing title and snippet widths has been published recently.

If you test any of these, please send it through [research v2](research-v2.md).

---

## 15. References

Status key: **verified 26 Nov 2026** or **27 Nov 2026** (fetched and checked), **archived copy** (live page moved, checked through an Internet Archive snapshot of the URL shown; open it via web.archive.org), **listed in earlier research, not re-verified** (appeared in research I started from, not re-checked), **found during source check, not opened**. A few entries (for example R55 and R65 to R72) are background reading and are not cited in the text.

### Official

| # | Title or topic | Author or org | Date | URL | Status |
|---|---|---|---|---|---|
| R1 | Influencing your title links in search results | Google Search Central | updated 10 Dec 2025 | https://developers.google.com/search/docs/appearance/title-link | verified 26 Nov 2026 |
| R2 | Control your snippets in search results (meta descriptions) | Google Search Central | updated 20 Apr 2026 | https://developers.google.com/search/docs/appearance/snippet | verified 26 Nov 2026 |
| R3 | Provide a site name to Google Search | Google Search Central | updated 10 Dec 2025 | https://developers.google.com/search/docs/appearance/site-names | verified 26 Nov 2026 |
| R4 | AI features and your website | Google Search Central | updated 10 Dec 2025 | https://developers.google.com/search/docs/appearance/ai-features | verified 26 Nov 2026 |
| R5 | An update to how we generate web page titles | Danny Sullivan, Google | 24 Aug 2021 | https://developers.google.com/search/blog/2021/08/update-to-generating-page-titles | verified 26 Nov 2026 |
| R6 | More information on how Google generates titles for web page results | Danny Sullivan, Google | 17 Sep 2021 | https://developers.google.com/search/blog/2021/09/more-info-about-titles | verified 26 Nov 2026 |
| R7 | Google does not use the keywords meta tag in web ranking | Matt Cutts, Google | 21 Sep 2009 | https://developers.google.com/search/blog/2009/09/google-does-not-use-keywords-meta-tag | verified 26 Nov 2026 |
| R8 | SEO Starter Guide | Google Search Central | updated 10 Dec 2025 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | verified 26 Nov 2026 |
| R9 | Bing Webmaster Guidelines | Microsoft Bing | no date on page | https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a | verified 26 Nov 2026 (read in a browser) |
| R10 | Bing adds GEO to official guidelines, expands AI abuse definitions | Matt G. Southern, Search Engine Journal | 27 Feb 2026 | https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/ | verified 26 Nov 2026 |
| R11 | How does Bing choose the title for my web page? | Bing Captions Team | 24 Jun 2014 | https://blogs.bing.com/webmaster/June-2014/How-Does-Bing-Choose-The-Title-For-My-Web-Page/ | verified 26 Nov 2026 |
| R12 | Site Scan help | Microsoft Bing | no date | https://www.bing.com/webmasters/help/site-scan-623520c9 | verified 26 Nov 2026 |
| R13 | Search Off the Record, episode 15 (Search Central LIVE Q&A), transcript | Google | posted 25 Mar 2021 | https://traffic.libsyn.com/secure/search-off-the-record/Search_Off_the_Record_-_15th_episode_-_Search_Central_LIVE_episode.pdf | verified 26 Nov 2026 |
| R14 | Google: longer title tags (coverage of the Q&A) | Barry Schwartz, Search Engine Roundtable | 24 Feb 2021 | https://www.seroundtable.com/google-longer-title-tags-seo-30985.html | verified 26 Nov 2026 |
| R15 | Google says there's no limit on title tag length | Roger Montti, Search Engine Journal | 29 Mar 2021, updated 20 Sep 2024 | https://www.searchenginejournal.com/google-title-tag-length/400682/ | verified 26 Nov 2026 |
| R16 | Google does not measure title tags by pixels | Barry Schwartz, Search Engine Roundtable | 30 Mar 2021 | https://seroundtable.com/google-title-tags-by-pixels-no-31165.html | verified 26 Nov 2026 |
| R17 | What is the best title tag length for SEO? | Roger Montti, Search Engine Journal | 22 Nov 2021 | https://www.searchenginejournal.com/what-is-the-best-title-tag-length-for-seo/427938/ | verified 26 Nov 2026 |
| R18 | Google: meta description length does not matter for ranking | Barry Schwartz, Search Engine Roundtable | 13 Sep 2023 | https://www.seroundtable.com/google-meta-description-length-seo-36031.html | verified 26 Nov 2026 |
| R19 | The Open Graph protocol | ogp.me | n/a | https://ogp.me/ | verified 26 Nov 2026 |
| R20 | A Guide to Sharing for Webmasters | Meta for Developers | no date | https://developers.facebook.com/docs/sharing/webmasters/ | verified 26 Nov 2026 |
| R21 | Images in Link Shares | Meta for Developers | no date | https://developers.facebook.com/docs/sharing/webmasters/images/ | verified 26 Nov 2026 |
| R22 | Cards markup reference | X Developer Platform | snapshot 30 May 2025 | http://web.archive.org/web/20250530130917/https://developer.x.com/en/docs/x-for-websites/cards/overview/markup | archived copy |
| R23 | Summary card with large image | X Developer Platform | snapshot 31 May 2025 | http://web.archive.org/web/20250531182428/https://developer.x.com/en/docs/x-for-websites/cards/overview/summary-card-with-large-image | archived copy |
| R24 | Make your website shareable on LinkedIn | LinkedIn Help | "updated 3 years ago" | https://www.linkedin.com/help/linkedin/answer/a521928 | verified 26 Nov 2026 |
| R25 | Influencing byline dates in Google Search | Google Search Central | updated 10 Dec 2025 | https://developers.google.com/search/docs/appearance/publication-dates | verified 26 Nov 2026 |
| R32 | Overview of OpenAI crawlers | OpenAI | no date | https://developers.openai.com/api/docs/bots | verified 26 Nov 2026 |
| R33 | Publishers and developers FAQ | OpenAI Help Center | snapshot 28 Feb 2026 | https://help.openai.com/en/articles/12627856-publishers-and-developers-faq | archived copy (live URL now redirects) |
| R34 | Does Anthropic crawl data from the web, and how can site owners block the crawler? | Anthropic | updated early Nov 2026 | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | verified 26 Nov 2026 |
| R35 | Web search tool | Anthropic (Claude Platform docs) | no date | https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool | verified 26 Nov 2026 |
| R36 | Perplexity crawlers | Perplexity | no date | https://docs.perplexity.ai/docs/resources/perplexity-crawlers | verified 26 Nov 2026 |
| R54 | Link previews (WhatsApp Business Messaging) | Meta for Developers | no date | https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews | listed in earlier research, not re-verified |

### Studies

| # | Title or topic | Author or org | Date | URL | Status |
|---|---|---|---|---|---|
| R26 | Google Rewrites 61% of Page Title Tags | Cyrus Shepard, Zyppy | data early 2022 | https://zyppy.com/seo/google-title-rewrite-study/ | verified 26 Nov 2026 |
| R27 | How Often Does Google Change Title Tags and Why? | John McAlpin | 7 Apr 2025 | https://www.johnmcalpin.com/seo-data-study-how-often-google-changes-title-tags-and-why/ | verified 26 Nov 2026 |
| R28 | Google changes more than 61 percent of title tags | Search Engine Journal | 31 Jan 2022 | https://www.searchenginejournal.com/google-changes-more-than-61-percent-of-title-tags/435618/ | verified 26 Nov 2026 |
| R29 | Google changed 76% of title tags in Q1 2025: here's what that means | John McAlpin, Search Engine Land | 1 May 2025 | https://searchengineland.com/google-changed-76-of-title-tags-in-q1-2025-heres-what-that-means-454847 | verified 26 Nov 2026 (read in a browser) |
| R30 | How Often Does Google Rewrite Meta Descriptions? | Michal Pecánek, Ahrefs | 25 Mar 2020, updated 9 Oct 2020 | https://ahrefs.com/blog/meta-description-study/ | verified 26 Nov 2026 |
| R31 | Study: How Often Google Ignores and Rewrites Our Meta Descriptions | Evan Hall, Portent | 10 Sep 2020 | https://portent.com/blog/seo/how-often-google-ignores-our-meta-descriptions.htm | verified 26 Nov 2026 |
| R37 | How AI Overview chooses what to cite | TripleDart | no date | https://www.tripledart.com/research/how-ai-overview-chooses-what-to-cite | verified 26 Nov 2026 |
| R47 | Google rewrites title tags: how to survive | SerpClix | n/a | https://serpclix.com/blog/google-rewrites-title-tags-how-to-survive | listed in earlier research, not re-verified |
| R48 | Case study: should you add pipes or dashes to your title tag? | Brian Moseley, Semrush | 3 Nov 2021 | https://www.semrush.com/blog/case-study-should-you-add-pipes-or-dashes-to-your-title-ag-/ | verified 26 Nov 2026 |
| R49 | The meta title showdown: pipes vs. dashes test results | Koozai | 15 Aug 2022 | https://www.koozai.com/blog/search-marketing/pipes-vs-dashes-in-meta-titles/ | verified 26 Nov 2026 |
| R60 | Live test: how Google displays titles and descriptions (Nov 2026) | Albert Adaikkalam | 26 Nov 2026 (desktop), 27 Nov 2026 (mobile) | [live-tests/2026-11-google-serp-aio-ai-mode.md](live-tests/2026-11-google-serp-aio-ai-mode.md); raw data [src/live-test/data/2026-11-26-google-serp-ai-cards.json](../src/live-test/data/2026-11-26-google-serp-ai-cards.json) and [src/live-test/data/2026-11-27-google-mobile-serp.json](../src/live-test/data/2026-11-27-google-mobile-serp.json); analysis [src/live-test/analyze.py](../src/live-test/analyze.py) and [src/live-test/analyze_mobile.py](../src/live-test/analyze_mobile.py) | this repository (method, raw data and analysis script published) |
| R61 | SEO split test lessons: placing the brand name first in title tags | Rida Abidi, SearchPilot | 13 Jan 2022 | https://www.searchpilot.com/resources/case-studies/seo-split-test-lessons-placing-the-brand-name-first-in-title-tags | verified 26 Nov 2026 |
| R62 | Appending brand name and location to the title tag | SearchPilot | 9 Feb 2023 | https://www.searchpilot.com/resources/case-studies/appending-brand-name-and-location-to-title-tag | verified 26 Nov 2026 |
| R63 | Shortening title tags and removing keywords | SearchPilot | 5 Jul 2022 | https://www.searchpilot.com/resources/case-studies/shortening-title-tags-and-removing-keywords | verified 26 Nov 2026 |
| R64 | SEO split test lessons: adding month and year to title tags | Sam Nemzer, SearchPilot | 3 Dec 2020 | https://www.searchpilot.com/resources/case-studies/seo-split-test-lessons-adding-month-year-to-title-tags | verified 26 Nov 2026 |
| R85 | The Best Title Tag Length for SEO (Latest Data) | Cyrus Shepard, Zyppy | updated 1 Jul 2026 | https://zyppy.com/title-tags/meta-title-tag-length/ | verified 27 Nov 2026 |

### Tools

| # | Title or topic | Author or org | Date | URL | Status |
|---|---|---|---|---|---|
| R38 | What are title tags? | Moz | modified 31 Mar 2025 | https://moz.com/learn/seo/title-tag | verified 26 Nov 2026 |
| R39 | Meta title length checker with Google preview | SignalScaler | n/a | https://signalscaler.com/free-tools/serp-snippet-checker | listed in earlier research, not re-verified |
| R40 | Google SERP pixel width, height and character limits (2026) | NitroSERP | 2026 | https://www.nitroserp.com/blog/serp-pixel-width-height-character-limits-2026 | listed in earlier research, not re-verified |
| R41 | Issues: page titles over 561 pixels | Screaming Frog | modified 23 Feb 2024 | https://www.screamingfrog.co.uk/seo-spider/issues/page-titles/over-561-pixels/ | archived copy (16 Oct 2026; live page behind a bot check) |
| R42 | Issues: meta description over 985 pixels | Screaming Frog | modified 23 Feb 2024 | https://www.screamingfrog.co.uk/seo-spider/issues/meta-description/over-985-pixels/ | archived copy (16 Oct 2026) |
| R43 | Google SERP checker, snippet preview tool | Spotibo | n/a | https://spotibo.com/serp-preview-tool/ | listed in earlier research, not re-verified |
| R44 | Free SEO title optimizer: title tag and meta description in pixels | COSEOM | n/a | https://www.coseom.com/resources/seo-title-optimizer/ | listed in earlier research, not re-verified |
| R45 | Meta title checker | PageLint | n/a | https://pagelint.app/meta-title-checker/ | listed in earlier research, not re-verified |
| R46 | Title length checker | Keywords Everywhere | n/a | https://keywordseverywhere.com/tools/title-length-checker/ | listed in earlier research, not re-verified |
| R52 | What is the maximum length of og:title and og:description? | OGTester | 2023 | https://ogtester.com/blog/what-is-maximum-length-of-og-title-and-og-description | listed in earlier research, not re-verified |
| R53 | LinkedIn OG tags: link preview guide | TechCompare | 2026 | https://www.techcompare.app/open-graph-viewer/linkedin-og-tags | listed in earlier research, not re-verified |
| R65 | og:title is too long: optimal length and best practices | OpenGraph.to | n/a | https://www.opengraph.to/articles/title-too-long | listed in earlier research, not re-verified |
| R66 | Google AI Overviews preview tool | DefiniteSEO | n/a | https://definiteseo.com/seo-tools/google-ai-overviews-preview-tool/ | listed in earlier research, not re-verified |

### Community

| # | Title or topic | Author or org | Date | URL | Status |
|---|---|---|---|---|---|
| R50 | Hover pop-up links official in Google AI Overviews and AI Mode | Search Engine Roundtable | 2026 | https://www.seroundtable.com/google-hover-pop-up-links-in-ai-overviews-ai-mode-40948.html | listed in earlier research, not re-verified |
| R51 | Google AI Overviews testing citation cards at bottom again | Search Engine Roundtable | 2026 | https://www.seroundtable.com/google-ai-overviews-citations-cards-bottom-42177.html | listed in earlier research, not re-verified |
| R55 | Title tags and SEO: everything you need to know in 2027 | Search Engine Land | 2026 | https://searchengineland.com/title-tags-seo-everything-you-need-to-know-2027-451233 | listed in earlier research, not re-verified |
| R56 | AI Overview citation anchor text (2026) | J. Ho, rankseo.studio | 25 May 2026 | https://rankseo-4k0.pages.dev/blog/ai-overview-citation-anchor-text-2026/ | verified 26 Nov 2026 (no dataset published) |
| R57 | How to structure content for Google AI Overviews | Writesonic | n/a | https://writesonic.com/blog/how-to-structure-content-for-google-ai-overviews | listed in earlier research, not re-verified |
| R58 | How do Google's AI Overviews choose which sources to cite? | BlueTree Digital | n/a | https://bluetree.digital/how-google-ai-overviews-choose-sources/ | listed in earlier research, not re-verified |
| R59 | How to get cited in Google AI Overviews | Miraa | n/a | https://www.miraa.io/blog/get-cited-in-google-ai-overviews | listed in earlier research, not re-verified |
| R67 | How to write meta descriptions and why they matter | Katie Spencer, Portent | 3 Sep 2020 | https://portent.com/blog/seo/how-to-write-meta-descriptions-and-why-they-matter.htm | verified 26 Nov 2026 (advice only, no study) |
| R68 | How to write the perfect meta description | Ahrefs | 29 Sep 2020 | https://ahrefs.com/blog/meta-description/ | verified 26 Nov 2026 (how-to; the study is R30) |
| R69 | How to write the perfect meta description for SEO | SEO Sherpa | n/a | https://seosherpa.com/meta-descriptions/ | listed in earlier research, not re-verified |
| R70 | Meta description length in 2026 | Okara | 2026 | https://okara.ai/blog/meta-description-length | listed in earlier research, not re-verified |
| R71 | Title tags and meta descriptions that earn the click | SEO StarterPack | 2026 | https://seostarterpack.net/articles/title-tags-and-meta-descriptions.html | listed in earlier research, not re-verified |
| R72 | Google Sans | Google Fonts | n/a | https://fonts.google.com/specimen/Google+Sans | listed in earlier research, not re-verified |

### Practitioners

| # | Title or topic | Author or org | Date | URL | Status |
|---|---|---|---|---|---|
| R73 | Is Google Showing Different Organic Titles in August 2021? | Lily Ray, Amsive | 22 Aug 2021, updated 26 Aug 2021 | https://www.amsive.com/insights/seo/is-google-showing-different-organic-titles-in-august-2021/ | verified 27 Nov 2026 |
| R74 | Is Google Search Rewriting More Titles Again? (quotes Lily Ray and Eric Wu) | Barry Schwartz, Search Engine Roundtable | 26 Apr 2023 | https://seroundtable.com/google-search-rewriting-more-titles-35286.html | verified 27 Nov 2026 |
| R75 | Headline Writing and Title Tag SEO in a Clickbait World (Whiteboard Friday) | Rand Fishkin, Moz | 20 Mar 2015 | https://moz.com/blog/headline-writing-title-tag-seo-clickbait-world-whiteboard-friday | verified 27 Nov 2026 |
| R76 | LinkedIn post: meta descriptions and the SEOTesting tests | Mark Williams-Cook | Jul 2025 | https://www.linkedin.com/posts/markseo_seo-activity-7346536552962945024-PIhv | verified 27 Nov 2026 |
| R77 | Coverage of the no-meta-description tests | Search Engine Journal | 4 Jul 2025 | https://www.searchenginejournal.com/seo-rockstar-proves-you-dont-need-meta-descriptions/550490/ | found during source check, not opened |
| R78 | Unsolicited SEO Tips | Mark Williams-Cook, Candour | page dated 6 Aug 2021 | https://withcandour.co.uk/blog/unsolicited-seo-tips | verified 27 Nov 2026 |
| R79 | SEO Tip: Meta descriptions are still important for AI search (LinkedIn post) | Chris Long | Oct 2025 | https://www.linkedin.com/posts/chris-long-marketing_seo-tip-meta-descriptions-are-still-important-activity-7388555714991906816-D1Ys/ | verified 27 Nov 2026 |
| R80 | Title Tags for Local SEO | Darren Shaw, Whitespark | 21 Apr 2021 | https://whitespark.ca/blog/title-tags-for-local-seo/ | verified 27 Nov 2026 |
| R81 | This is what your title tags are missing (Local Insider newsletter) | Darren Shaw, Whitespark | 6 Oct 2025 | https://whitespark.beehiiv.com/p/this-is-what-your-title-tags-are-missing | verified 27 Nov 2026 |
| R82 | Google Confirms Titles Did Change To Not Use The Searcher's Query | Barry Schwartz, Search Engine Roundtable | 25 Aug 2021 | https://seroundtable.com/google-titles-change-query-31982.html | verified 27 Nov 2026 |
| R83 | Google Now May Use Your OG Title For Title Links | Barry Schwartz, Search Engine Roundtable | 26 Aug 2024 | https://www.seroundtable.com/google-title-og-title-37973.html | verified 27 Nov 2026 |
| R84 | Google: We Do Not Have A Bad Title Algorithm Filter Of Sorts | Barry Schwartz, Search Engine Roundtable | 19 Feb 2026 | https://www.seroundtable.com/google-bad-title-algorithm-filter-40944.html | verified 27 Nov 2026 |

---

Prepared by Albert Adaikkalam ([bestseo-tips](https://bestseo.tips)). Reuse is welcome under CC BY 4.0 with credit and a link back to this repository.
