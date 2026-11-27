# Contributing

Thanks for helping keep this research honest and current. There are two kinds of contribution, and they follow different rules on purpose: research should be open to anyone who can show their work, while the SOP should only change on strong evidence, because people and AI agents act on it directly.

## 1. Research contributions (research v2)

Add your findings to [`research/research-v2.md`](research/research-v2.md) with a pull request, using the template in that file.

**A proper case study is required.** Your entry must link to a published blog post or a public URL (a GitHub repository or a web page) that shows:

* what you tested and why,
* the method (tool, script or manual steps),
* sample size, dates, country or location, device and browser,
* raw data, screenshots or both,
* what you found and what you did not test.

Entries without a public case study will not be approved. Claims based on a single screenshot, a social post with no data, or "in my experience" are welcome as issues for discussion, not as research entries.

**Review statuses:** Submitted, Under review, Accepted, Rejected. Only Accepted entries are merged into research v2. The maintainer may ask for more data, label the evidence level (Official, Measured, Study, Tool, Community, Model) or summarize your entry in plain words. Your name and link stay on the entry.

## 2. SOP changes

Anyone can propose a change to [`sop/meta-title-description-sop.md`](sop/meta-title-description-sop.md) with the "SOP change" issue template or a pull request. A change goes live only when **both** of these are true:

1. **The evidence is strong.** One of:
   * an official platform source: Google Search Central (docs, blog or Search Off the Record), Bing Webmaster docs, OpenAI, Anthropic, Perplexity, Meta, X or LinkedIn documentation; or
   * a reproducible measurement: method and raw data published, ideally repeated by a second person or in a second location.
2. **The maintainer has reviewed and approved it.** SOP files are protected by CODEOWNERS; nothing merges without that review.

Why not official sources only? Google does not publish title or description lengths at all; its docs say snippets and titles are cut to fit the device. So the SOP's numbers can only come from careful measurement. Requiring an official source alone would freeze the SOP; requiring evidence plus review keeps it both current and safe.

Approved changes get a new SOP version (see Versioning in the README) and a CHANGELOG entry. The skill's references are rebuilt with `py src/build.py` (or `python3 src/build.py`).

## 3. Code (skill, scripts, site)

* Keep scripts on the Python standard library (openpyxl stays optional).
* Keep the width table in `meta_check.py` and the site in sync.
* Run the tests and the text lint before a pull request:

```bash
python3 -m unittest discover -s src/tests
python3 src/lint_text.py
python3 src/build.py
```

## 4. Writing style

* US English, plain and direct. Short paragraphs, real numbers, sources linked.
* No em dashes, en dashes, arrows, check marks or decorative symbols in your own text (`src/lint_text.py` checks this). Quoted titles or snippets captured from Google stay exactly as found.
* Paraphrase sources. Quote at most a short phrase, with a link.
* Label every claim with its evidence level.

## 5. Credit and license

By contributing you agree that your contribution is licensed under the same terms as the part you changed: CC BY 4.0 for text (SOP, research, docs) and Apache 2.0 for code. You keep credit for your work: research entries carry your name and link, and code contributors are listed in the CHANGELOG.

## 6. Conduct

Be kind and specific. Challenge data, not people. The maintainer may close discussions that turn personal or promotional.
