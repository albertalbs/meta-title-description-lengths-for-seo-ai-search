/*
 * SERP and AI card layout inspector
 * Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
 * License: Apache 2.0 (see LICENSE and NOTICE in the repository root)
 *
 * What it does
 *   Measures how Google renders titles and snippets on the page you are looking at:
 *   organic titles, organic snippets, AI Overview / AI Mode source cards and the
 *   snippets inside those cards. For each item it records the font, the box width,
 *   the text width in pixels, and whether the text was cut by Google ("...") or
 *   clipped by CSS line clamping. The output has the same shape as the records in
 *   data/2026-11-26-google-serp-ai-cards.json, so analyze.py can read your data too.
 *
 * How to use it
 *   1. Open a Google results page (normal results, or AI Mode with udm=50).
 *      For US results the test used: &gl=us&hl=en&pws=0 plus a UULE location parameter.
 *   2. Wait until the AI Overview has finished loading.
 *   3. Open DevTools (F12), paste this whole file into the Console and press Enter.
 *   4. It clicks "Show all" in the source panel if present, prints a summary,
 *      copies this page's record to your clipboard and adds it to a list in
 *      localStorage ("serpcards").
 *   5. After your last query, run: copy(JSON.stringify({runs: JSON.parse(localStorage.serpcards)}))
 *      and paste the result into a .json file. Then: localStorage.removeItem('serpcards')
 *      Before you share the file, remove the text fields ("t"): that text belongs to the
 *      sites in the results, and no number in the analysis needs it.
 *   6. Type every search yourself, in your normal browser. Do not automate the searches or
 *      loop this script over queries: Google's spam policies and Terms of Service do not allow
 *      automated queries or scraping of results without express permission, and Bing's
 *      robots.txt blocks /search as well. This script sends no queries and downloads nothing;
 *      it only reads the page that is already open on your screen.
 *
 * Notes
 *   Google changes class names often, so this script avoids them. It finds card
 *   titles by style (line-clamped, 14px, weight 500), card snippets by style
 *   (line-clamped, 12px) and organic titles by the h3 elements inside #rso.
 */
(async () => {
  const showAll = [...document.querySelectorAll('div[role=button],button,span,a')]
    .find(e => e.innerText && e.innerText.trim() === 'Show all' && e.getBoundingClientRect().width);
  if (showAll) {
    showAll.click();
    await new Promise(r => setTimeout(r, 1800));
  }

  const ELLIPSIS = String.fromCharCode(8230);
  const DATE_SEP = String.fromCharCode(8212);
  const DATE_RE = new RegExp('^([A-Z][a-z]{2} \\d{1,2}, \\d{4}|\\d+ (?:days?|hours?) ago) ' + DATE_SEP + ' ');
  const ctx = document.createElement('canvas').getContext('2d');
  const fontOf = s => `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
  const width = (text, font) => { ctx.font = font; return Math.round(ctx.measureText(text).width); };
  const clean = t => (t || '').replace(/\s+/g, ' ').trim();
  const isClamped = s => s.webkitLineClamp && s.webkitLineClamp !== 'none';
  const cutByGoogle = t => t.endsWith('...') || t.endsWith(ELLIPSIS);
  const family = s => s.fontFamily.split(',')[0].replace(/"/g, '');
  const visibleChars = el => {
    const box = el.getBoundingClientRect();
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const range = document.createRange();
    let n, count = 0;
    while ((n = walker.nextNode())) {
      for (let i = 0; i < n.length; i++) {
        range.setStart(n, i);
        range.setEnd(n, i + 1);
        const r = range.getClientRects();
        if (r.length && r[0].top < box.bottom - 2) count++;
      }
    }
    return count;
  };

  const queryBox = document.querySelector('textarea[name=q], input[name=q]');
  const record = {
    q: queryBox ? queryBox.value : new URLSearchParams(location.search).get('q') || '',
    mode: /udm=50/.test(location.search) ? 'aimode' : 'search',
    viewport: innerWidth,
    capturedAt: new Date().toISOString(),
    aio: [],   // AI Overview or AI Mode source card titles
    snip: [],  // snippets inside those cards
    org: []    // organic results
  };

  const seen = new Set();
  document.querySelectorAll('body *').forEach(el => {
    if (el.tagName === 'H3' || el.closest('#rso h3')) return;
    const s = getComputedStyle(el);
    if (!isClamped(s)) return;
    const box = el.getBoundingClientRect();
    if (!box.width) return;
    const text = clean(el.innerText);
    if (text.length < 10) return;
    if (s.fontSize === '14px' && s.fontWeight === '500') {
      if (seen.has(text)) return;
      seen.add(text);
      record.aio.push({c: text.length, w: width(text, fontOf(s)), b: Math.round(box.width),
        clip: el.scrollHeight > el.clientHeight + 1, dots: cutByGoogle(text), t: text});
    } else if (s.fontSize === '12px' && !el.closest('#rso')) {
      if (seen.has('snip:' + text)) return;
      seen.add('snip:' + text);
      record.snip.push({c: text.length, v: visibleChars(el), b: Math.round(box.width)});
    }
  });

  document.querySelectorAll('#rso h3').forEach(h => {
    const s = getComputedStyle(h);
    if (!h.getBoundingClientRect().width) return;
    const title = clean(h.innerText);
    const link = h.closest('a');
    const row = {c: title.length, w: width(title, fontOf(s)), a20: width(title, '20px arial'),
      fs: s.fontSize, ff: family(s), cut: cutByGoogle(title),
      host: link ? link.hostname : '', path: link ? link.pathname.slice(0, 90) : '', t: title, sn: null};
    const block = h.closest('div.MjjYud') || h.closest('[data-hveid]');
    if (block) {
      const clamped = [...block.querySelectorAll('div,span')]
        .filter(e => isClamped(getComputedStyle(e)) && clean(e.innerText).length > 40);
      if (clamped.length) {
        const e = clamped[clamped.length - 1];
        const x = getComputedStyle(e);
        const text = clean(e.innerText).replace(/\s*Read more$/, '');
        const date = text.match(DATE_RE);
        row.sn = {c: text.length, a14: width(text, '14px arial'), w: width(text, fontOf(x)),
          b: Math.round(e.getBoundingClientRect().width), fs: x.fontSize, ff: family(x),
          date: date ? date[0].length : 0, cut: cutByGoogle(text)};
      }
    }
    record.org.push(row);
  });

  try {
    const list = JSON.parse(localStorage.getItem('serpcards') || '[]');
    list.push(record);
    localStorage.setItem('serpcards', JSON.stringify(list));
  } catch (e) { /* storage may be blocked; the clipboard copy still works */ }

  console.table(record.aio.map(c => ({chars: c.c, px: c.w, box: c.b, clipped: c.clip, title: c.t})));
  console.table(record.org.map(o => ({chars: o.c, arial20: o.a20, cut: o.cut, snippet: o.sn && o.sn.c, title: o.t})));
  if (typeof copy === 'function') copy(JSON.stringify(record, null, 2));
  return `${record.mode} | ${record.q} | cards ${record.aio.length} | organic ${record.org.length}`;
})();
