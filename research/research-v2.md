# Community Research (v2)

**Case studies and measurements contributed by the SEO community**

| | |
|---|---|
| Maintainer | Albert Adaikkalam, [bestseo-tips](https://bestseo.tips) ([LinkedIn](https://www.linkedin.com/in/albertalbs/)) |
| Started | 26 Nov 2026 |
| License | Text under CC BY 4.0. Each contributor keeps credit for their own entry. |
| Builds on | [Research v1](research-v1.md) and the [Nov 2026 live test](live-tests/2026-11-google-serp-aio-ai-mode.md) |

Research v1 has one big gap: it is one person's work, in one country, on desktop, on one day. Google changes its layout often, and AI Overviews and AI Mode change even faster. This file is where other people's tests go, so the picture stays current and covers more markets, devices and page types.

## Who can contribute

Anyone who has tested how titles, descriptions or Open Graph tags behave: SEOs, content teams, developers, tool makers and researchers. You do not need a big dataset. A clean test on 20 pages with a clear method is more useful than a big claim with no data.

Good topics to start with (from [research v1, section 14](research-v1.md#14-open-questions-and-what-to-test-next)):

* Mobile title and snippet cut points
* AI Overview and AI Mode card widths in other countries, languages or viewports
* Where AI Mode gets the title it shows on its cards
* Bing and Copilot display widths
* CTR tests on title or description changes (separators, brand position, length, dates)
* Social preview behavior on LinkedIn, X, WhatsApp, Slack or Facebook

## What gets accepted

Every entry needs a **proper case study** that anyone can read and check. That means:

1. **A public URL.** A published blog post, a GitHub repository or gist, or a public web page that describes the work. Private documents, screenshots sent by message or claims in a social post alone are not enough.
2. **The method.** What you measured, how, and with what tool or script.
3. **The sample.** How many pages, queries, titles or cards, and how they were picked.
4. **Dates.** When the data was collected.
5. **Location and device.** Country, language, desktop or mobile, browser, and viewport if it matters.
6. **Raw data or screenshots.** A CSV, JSON, spreadsheet or dated screenshots that back up the numbers. Leave out other websites' title and snippet text; counts, widths and host names are enough.
7. **Clean collection.** Search results collected by hand in a live browser, one results page at a time, and reviewed by a person, or taken from an official API. Data from crawlers, scraping services or bulk automated querying is not accepted, because search engines' policies do not allow it.

Submissions without a case study that meets these points are not approved. You can still open a discussion issue to share an idea or an early observation; it just will not be listed here as a finding.

A few more things that help a review move fast:

* Say what could be wrong with your result (small sample, one site, seasonal traffic, a layout test running at the time).
* Disclose any connection to a tool or vendor you mention.
* Keep numbers exact and in your own words; do not copy other people's text.

## Evidence levels

Each accepted entry gets the same evidence level labels used in research v1:

| Level | Use it for |
|---|---|
| Official | A platform's own documentation or a public statement by its staff |
| Measured | A reproducible test where the method and raw data are published |
| Study | A published dataset or analysis |
| Tool | A limit or estimate from an SEO tool |
| Community | An observation without a full dataset (these stay in issues, not in this file) |
| Model | A calculation from font metrics or layout math, not a live observation |

Most contributions here will be **Measured** or **Study**.

## Review status

| Status | Meaning |
|---|---|
| Submitted | The issue or pull request is open and complete enough to review. |
| Under review | The maintainer is checking the method, data and links. You may get questions. |
| Accepted | The entry is listed below with its evidence level. |
| Rejected | The entry did not meet the rules above. The reason is given in the issue. You can resubmit after fixing it. |

Only **Accepted** entries appear in this file. Everything else stays in the issue tracker.

## How to submit

1. Open an issue using the **Research contribution** template, or open a pull request that adds your entry to the "Accepted contributions" section below using the template that follows.
2. Link your public case study and your raw data.
3. Wait for review. If accepted, your entry is merged with your name and link.

### Entry template

Copy this block, fill it in, and keep the headings.

```markdown
### C-000: [Short title of your finding]

| Field | Value |
|---|---|
| Contributor | Name, role or company (optional), link to profile |
| Case study URL | https://... |
| Raw data URL | https://... (CSV, JSON, spreadsheet or screenshot folder) |
| Data collected | DD Mon YYYY to DD Mon YYYY |
| Location and language | e.g. United Kingdom, English |
| Device and browser | e.g. Desktop Chrome, 1440 px viewport / Mobile Safari, iPhone 15 |
| Surface | SERP title / SERP snippet / AI Overview card / AI Mode card / Bing / Open Graph (name the platform) |
| Sample | Number of queries, pages, titles or cards, and how they were chosen |
| Evidence level | Measured / Study / Official |
| Conflicts of interest | None / describe |

**Method:** How you collected and measured the data, in a few sentences.

**Findings:** The main numbers, plainly stated.

**Limits:** What could make this result wrong or not general.

**What it means for the SOP (optional):** Which rule it supports, refines or contradicts.
```

## How accepted findings can change the SOP

An accepted entry does not change the [SOP](../sop/meta-title-description-sop.md) by itself. SOP rules change only with an **official platform source** or a **reproducible measurement**, plus the **maintainer's approval** ([SOP section 14](../sop/meta-title-description-sop.md#14-how-this-sop-changes)). If your case study supports a change, open an "SOP change" issue that links to it; approved changes ship in the next SOP version and credit you. This keeps the SOP stable for teams and AI agents while the research here moves faster.

## Accepted contributions

None yet. Be the first: see [How to submit](#how-to-submit).

---

Maintained by [Albert Adaikkalam](https://www.linkedin.com/in/albertalbs/). Contributors are credited on every accepted entry.
