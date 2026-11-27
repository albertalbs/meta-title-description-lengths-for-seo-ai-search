/* Meta Title and Description Lengths: site script.
   Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips). License: Apache 2.0. */
(function () {
  'use strict';

  /* ==================================================================
     MEASURED DATA: update this object after a new live test.
     Every chart, caption and AI card verdict on the page reads from it.
     ================================================================== */
  // Source of truth: research/live-tests/2026-11-google-serp-aio-ai-mode.md
  // (raw rows in src/live-test/data/2026-11-26-google-serp-ai-cards.json, recomputed by src/live-test/analyze.py)
  var MEASURED = {
    date: '26 Nov 2026',
    setup: 'desktop Chrome on Windows, 1536 px viewport, US results in English',
    search: { queries: 16, pageLoads: 16, organicTitles: 116, snippets: 116, aiOverviewCards: 160 },
    aiMode: { queries: 3, cards: 30 },
    // AI source cards, in characters: p90 = 90% of fitting titles were this long or shorter,
    // fit = largest title seen that fit, clip = first (shortest) title seen that clipped (null = none seen)
    aiCards: [
      { surface: 'AI Overview', type: 'Web page, square thumbnail', box: '237-250 px', n: 84, p90: 65, fit: 75, clip: 68, note: '90% of fitting titles were 65 chars or less' },
      { surface: 'AI Overview', type: 'Video, wide thumbnail', box: '194-208 px', n: 53, p90: 52, fit: 57, clip: 52, note: '90% of fitting titles were 52 chars or less' },
      { surface: 'AI Overview', type: 'No thumbnail', box: '307-326 px', n: 9, p90: 72, fit: 82, clip: null, note: 'no clipping seen' },
      { surface: 'AI Mode', type: 'Web page, square thumbnail', box: '250 px', n: 14, p90: null, fit: 68, clip: 77, note: '' },
      { surface: 'AI Mode', type: 'Video, wide thumbnail', box: '194-197 px', n: 7, p90: null, fit: 57, clip: 64, note: '' },
      { surface: 'AI Mode', type: 'No thumbnail', box: '326 px', n: 6, p90: null, fit: 72, clip: null, note: 'no clipping seen' }
    ],
    // Organic titles, characters as displayed (cut titles include " ...")
    organicTitles: [
      { group: 'Shown in full', n: 104, min: 9, max: 63, kind: 'full', arial20Max: 554 },
      { group: 'Cut by Google', n: 12, min: 45, max: 62, kind: 'cut', arial20Max: 540 }
    ],
    // Organic snippets, characters including any date and separator
    snippets: [
      { group: 'Undated, shown in full', n: 33, min: 41, max: 163, avg: 134, kind: 'full' },
      { group: 'Undated, cut by Google', n: 41, min: 143, max: 199, avg: 161, kind: 'cut' },
      { group: 'Dated, shown in full', n: 13, min: 127, max: 158, avg: 147, kind: 'full' },
      { group: 'Dated, cut by Google', n: 29, min: 152, max: 165, avg: 159, kind: 'cut' }
    ],
    // Same page: characters in the organic title against the AI Overview card title
    brandOnCard: [
      { site: 'Charles Schwab', organic: 50, card: 67, note: 'card keeps "- Charles Schwab"' },
      { site: 'Chase', organic: 36, card: 44, note: '' },
      { site: 'Yoast', organic: 37, card: 45, note: '' },
      { site: 'FIU', organic: 35, card: 59, note: '' }
    ],
    // Summary ranges used by the surface chart: [safe, largest seen]
    surfaces: {
      serpTitle: [55, 63],
      aioWeb: [65, 75],
      aioVideo: [52, 57],
      aioNone: [72, 82],
      aiModeWeb: [68, 68],
      aiModeVideo: [57, 57],
      snippetUndated: [155, 163],
      snippetDatedDescription: [143, 144],
      aiCardSnippet: [80, 95],
      aiCardSnippetMedian: 84
    },
    // Meta lab: AI card widths and verdict thresholds in characters
    cardWidthsPx: { web: 250, video: 197, none: 326 },
    cardVerdict: { web: { fits: 65, mayClip: 75 }, video: { fits: 52, mayClip: 57 }, none: { fits: 82, mayClip: 82 } },
    serpTitleCutArial20Px: 554,
    serpTitleCutWithDotsPx: 540,
    serpSnippetBudgetChars: 160,
    dateLabel: 'Nov 26, 2026',
    // Mobile round, 27 Nov 2026, phone emulation at 375 px (src/live-test/analyze_mobile.py)
    mobile: {
      date: '27 Nov 2026',
      titleBoxPx: 343, titleFullUpTo: 68, titleShortestNotFull: 61, titlesUpTo60: 90,
      snippetFullUpTo: 163, snippetCutRange: [143, 166], snippetDatedCutRange: [140, 167],
      cardThumbBoxPx: 172, cardThumbFit: 43, cardThumbClip: 44, cardThumbSnippetMedian: 56,
      cardNoThumbBoxPx: 260, cardNoThumbFit: 60, cardNoThumbClip: 67, cardNoThumbSnippetMedian: 90
    }
  };

  /* ==================================================================
     SOP rules and Arial widths: same as skill/.../scripts/meta_check.py
     ================================================================== */
  var SOP_VERSION = '1.0.0';
  var RULES = {
    title_aim: [50, 55], title_aim_video: [48, 52], title_max: 60, title_min: 30, title_zone1: 48,
    title_px_safe: 560, title_px_max: 600,
    desc_aim: [145, 155], desc_max: 160, desc_aim_dated: [130, 145], desc_max_dated: 145, desc_min: 70,
    desc_zone1: 115, desc_ai_core: 80, keyword_first_words: 5
  };
  var ASCII = ('278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 ' +
    '556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 ' +
    '1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 ' +
    '667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 ' +
    '333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 ' +
    '556 556 333 500 278 556 500 722 500 500 500 334 260 334 584').split(' ');
  var WIDTHS = {};
  ASCII.forEach(function (w, i) { WIDTHS[32 + i] = Number(w); });
  [[0x00A0, 278], [0x2013, 556], [0x2014, 1000], [0x2026, 1000], [0x2018, 222], [0x2019, 222], [0x201C, 333], [0x201D, 333],
    [0x2022, 350], [0x00B7, 333], [0x00A9, 737], [0x00AE, 737], [0x2122, 1000], [0x00D7, 584], [0x20AC, 556], [0x00A3, 556],
    [0x2713, 830], [0x2714, 830]].forEach(function (p) { WIDTHS[p[0]] = p[1]; });
  var STOPWORDS = {};
  'a an and are as at be by for from how in into is it of on or the to what when why with your you'.split(' ').forEach(function (w) { STOPWORDS[w] = 1; });
  var EM = String.fromCodePoint(0x2014);
  var EN = String.fromCodePoint(0x2013);

  function isEmoji(cp) { return cp >= 0x1F000 || (cp >= 0x2600 && cp <= 0x27BF) || (cp >= 0x2B00 && cp <= 0x2BFF); }
  function isWide(cp) {
    return (cp >= 0x1100 && cp <= 0x115F) || (cp >= 0x2E80 && cp <= 0x303E) || (cp >= 0x3041 && cp <= 0x33FF) ||
      (cp >= 0x3400 && cp <= 0x4DBF) || (cp >= 0x4E00 && cp <= 0x9FFF) || (cp >= 0xA000 && cp <= 0xA4CF) ||
      (cp >= 0xAC00 && cp <= 0xD7A3) || (cp >= 0xF900 && cp <= 0xFAFF) || (cp >= 0xFE30 && cp <= 0xFE4F) ||
      (cp >= 0xFF00 && cp <= 0xFF60) || (cp >= 0xFFE0 && cp <= 0xFFE6) || (cp >= 0x20000 && cp <= 0x3FFFD);
  }
  var MARK_RE = /\p{M}/u;
  function charWidth(ch) {
    var cp = ch.codePointAt(0);
    if (WIDTHS[cp] !== undefined) return WIDTHS[cp];
    if (MARK_RE.test(ch) || cp === 0xFE0F || cp === 0x200D) return 0;
    var base = ch.normalize('NFD').charAt(0);
    if (base !== ch && WIDTHS[base.codePointAt(0)] !== undefined) return WIDTHS[base.codePointAt(0)];
    if (isEmoji(cp)) return 1172;
    if (isWide(cp)) return 1000;
    return 556;
  }
  function chars(s) { return Array.from(s || ''); }
  function len(s) { return chars(s).length; }
  function px(text, size) {
    var sum = 0;
    chars(text).forEach(function (c) { sum += charWidth(c); });
    return Math.round(sum * size / 100) / 10;
  }
  function zone(text, n) {
    var a = chars(text);
    if (a.length <= n) return text;
    var cut = a.slice(0, n).join('');
    var sp = cut.lastIndexOf(' ');
    return sp > n * 0.6 ? cut.slice(0, sp) : cut;
  }
  function words(text) {
    return (text.toLowerCase().match(/[a-z0-9]+/g) || []).filter(function (w) { return !STOPWORDS[w]; });
  }
  function escRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function countPhrase(text, phrase) {
    if (!phrase) return 0;
    var re = new RegExp('(?<![a-z0-9])' + escRe(phrase.toLowerCase()) + '(?![a-z0-9])', 'g');
    return (text.toLowerCase().match(re) || []).length;
  }
  function fmt(n) { return (Math.round(n * 10) / 10).toFixed(1); }

  function checkTitle(title, keyword, h1, video) {
    var issues = [];
    function add(level, code, msg) { issues.push({ level: level, code: code, message: msg }); }
    var t = (title || '').trim();
    var n = len(t);
    var width = px(t, 20);
    var aim = video ? RULES.title_aim_video : RULES.title_aim;
    var lo = aim[0], hi = aim[1];
    if (!t) { add('FAIL', 'T_MISSING', 'Title is missing.'); return { chars: 0, px: 0, zone1: '', issues: issues }; }
    if (n > RULES.title_max) add('FAIL', 'T_TOO_LONG', n + ' chars. Keep it at or under ' + RULES.title_max + '.');
    else if (n > hi) add('WARN', 'T_ABOVE_AIM', n + ' chars. Aim for ' + lo + '-' + hi + (video ? ' (video page)' : '') + '.');
    else if (n < RULES.title_min) add('FAIL', 'T_TOO_SHORT', n + ' chars. Very short titles get rewritten; use at least ' + RULES.title_min + '.');
    else if (n < lo) add('INFO', 'T_BELOW_AIM', n + ' chars. Room for a concrete outcome, number or year (aim ' + lo + '-' + hi + ').');
    if (width > RULES.title_px_max) add('FAIL', 'T_PX_OVER', fmt(width) + ' px in Arial 20 px. Google will likely cut it (budget about ' + RULES.title_px_max + ' px).');
    else if (width > RULES.title_px_safe) add('WARN', 'T_PX_TIGHT', fmt(width) + ' px in Arial 20 px. Close to the cut point; prefer under ' + RULES.title_px_safe + ' px.');
    if (t.indexOf('[') > -1 || t.indexOf(']') > -1) add('FAIL', 'T_BRACKETS', 'Square brackets raise the rewrite rate. Use parentheses if you need a modifier.');
    var pipes = t.split('|').length - 1;
    if (pipes > 1) add('FAIL', 'T_STACKED_PIPES', 'More than one pipe. Use one hyphen or colon inside the title; a pipe only before an end brand.');
    else if (pipes === 1 && len(t.split('|').pop().trim()) > 25) add('WARN', 'T_PIPE_INSIDE', 'Pipe used inside the title. Use a hyphen or colon; keep the pipe for an end brand only.');
    if (chars(t).some(function (c) { return isEmoji(c.codePointAt(0)); })) add('FAIL', 'T_EMOJI', 'Emoji, check mark or decorative symbol found. Remove it.');
    if (t.indexOf(EM) > -1 || t.indexOf(EN) > -1) add('WARN', 'T_LONG_DASH', 'Use a plain hyphen or a colon as the separator.');
    var sepRe = new RegExp(' [-|:] | [' + EN + EM + '] |: ', 'g');
    var seps = (t.match(sepRe) || []).length;
    if (seps > 2) add('WARN', 'T_MANY_SEPARATORS', seps + ' separators. One hyphen or colon (plus an optional end brand) reads cleaner.');
    var letters = chars(t).filter(function (c) { return /\p{L}/u.test(c); });
    var upper = letters.filter(function (c) { return c === c.toUpperCase() && c !== c.toLowerCase(); }).length;
    if (letters.length >= 10 && upper / letters.length > 0.7) add('FAIL', 'T_ALL_CAPS', 'Mostly capital letters. Use sentence case or Title Case.');
    if (/\.$/.test(t) && !/\.\.\.$/.test(t)) add('FAIL', 'T_TRAILING_PERIOD', 'Remove the full stop at the end.');
    if (keyword) {
      var k = countPhrase(t, keyword);
      if (k === 0) add('WARN', 'T_KEYWORD_MISSING', "Primary keyword '" + keyword + "' not found as an exact phrase.");
      else {
        var pos = t.toLowerCase().indexOf(keyword.toLowerCase());
        var before = t.slice(0, pos).split(/\s+/).filter(Boolean).length;
        if (before >= RULES.keyword_first_words) add('WARN', 'T_KEYWORD_LATE', 'Keyword starts after word ' + before + '. Put it in the first 3-5 words.');
        if (pos + keyword.length > RULES.title_zone1) add('FAIL', 'T_KEYWORD_OUTSIDE_ZONE1', 'Keyword ends after char 48, outside Zone 1.');
        if (k > 1) add('WARN', 'T_KEYWORD_REPEAT', 'Keyword used ' + k + ' times. Use it once.');
      }
    }
    if (h1) {
      var tw = {}, hw = {}, hn = 0, both = 0;
      words(t).forEach(function (w) { tw[w] = 1; });
      words(h1).forEach(function (w) { if (!hw[w]) { hw[w] = 1; hn++; if (tw[w]) both++; } });
      if (hn) {
        var overlap = both / hn;
        if (overlap < 0.5) add('WARN', 'T_H1_MISMATCH', 'Only ' + Math.round(overlap * 100) + '% of H1 words appear in the title. Align the topic and main words.');
      }
    }
    return { chars: n, px: width, zone1: zone(t, RULES.title_zone1), issues: issues };
  }

  function checkDescription(desc, keyword, dated) {
    var issues = [];
    function add(level, code, msg) { issues.push({ level: level, code: code, message: msg }); }
    var d = (desc || '').trim();
    var n = len(d);
    var aim = dated ? RULES.desc_aim_dated : RULES.desc_aim;
    var lo = aim[0], hi = aim[1];
    var mx = dated ? RULES.desc_max_dated : RULES.desc_max;
    if (!d) { add('FAIL', 'D_MISSING', 'Meta description is missing. Google will pick page text, and Bing may treat the page as weaker.'); return { chars: 0, px: 0, zone1: '', aiCore: '', issues: issues }; }
    if (n > mx) add('FAIL', 'D_TOO_LONG', n + ' chars. Keep it at or under ' + mx + (dated ? ' for a page that shows a date' : '') + '.');
    else if (n > hi) add('WARN', 'D_ABOVE_AIM', n + ' chars. Aim for ' + lo + '-' + hi + '.');
    else if (n < RULES.desc_min) add('FAIL', 'D_TOO_SHORT', n + ' chars. Use at least ' + RULES.desc_min + '.');
    else if (n < lo) add('INFO', 'D_BELOW_AIM', n + ' chars. Room for a related keyword or a next step (aim ' + lo + '-' + hi + ').');
    if (d.indexOf('"') > -1) add('WARN', 'D_DOUBLE_QUOTES', 'Raw double quotes can break the HTML attribute. Use single quotes or &quot;.');
    if (chars(d).some(function (c) { return isEmoji(c.codePointAt(0)); })) add('WARN', 'D_EMOJI', 'Emoji or decorative symbol found. Google may drop it and it looks spammy.');
    if (keyword) {
      var k = countPhrase(d, keyword);
      if (k === 0) add('WARN', 'D_KEYWORD_MISSING', "Keyword '" + keyword + "' not found. Use it once in natural words in the first 115 chars.");
      else {
        if (d.toLowerCase().indexOf(keyword.toLowerCase()) + keyword.length > RULES.desc_zone1) add('WARN', 'D_KEYWORD_LATE', 'Keyword appears after char 115 (outside Zone 1).');
        if (k > 2) add('FAIL', 'D_KEYWORD_STUFFING', 'Keyword used ' + k + ' times. Once is enough, twice at most.');
      }
    }
    if (!/\d/.test(chars(d).slice(0, RULES.desc_zone1).join(''))) add('INFO', 'D_NO_PROOF', 'No number in the first 115 chars. A number, sample size or time frame makes a good proof point.');
    return { chars: n, px: px(d, 14), zone1: zone(d, RULES.desc_zone1), aiCore: zone(d, RULES.desc_ai_core), issues: issues };
  }

  function statusOf(issues) {
    var lv = issues.map(function (i) { return i.level; });
    return lv.indexOf('FAIL') > -1 ? 'FAIL' : lv.indexOf('WARN') > -1 ? 'WARN' : 'PASS';
  }

  /* ================================================================== helpers */
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function store(key, val) { try { if (val === undefined) return localStorage.getItem(key); localStorage.setItem(key, val); } catch (e) { return null; } return null; }
  function chip(level) { return '<span class="status status-' + level.toLowerCase() + '">' + level + '</span>'; }
  function shortText(text, limit) {
    if (len(text) <= limit) return text;
    var cut = chars(text).slice(0, limit).join('');
    var end = cut.lastIndexOf('. ');
    if (end >= limit * 0.55) return cut.slice(0, end + 1);
    return cut.indexOf(' ') > -1 ? cut.slice(0, cut.lastIndexOf(' ')).replace(/[,;:]+$/, '') : cut;
  }

  /* ================================================================== theme */
  function effectiveTheme() {
    var t = document.documentElement.getAttribute('data-theme');
    if (t) return t;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  function syncThemeButton() {
    var b = $('theme-btn');
    if (!b) return;
    var next = effectiveTheme() === 'dark' ? 'light' : 'dark';
    b.textContent = next === 'dark' ? 'Dark' : 'Light';
    b.setAttribute('aria-label', 'Switch to ' + next + ' theme');
  }
  (function initTheme() {
    var saved = store('mtd-theme');
    if (saved === 'dark' || saved === 'light') document.documentElement.setAttribute('data-theme', saved);
    syncThemeButton();
    var b = $('theme-btn');
    if (b) b.addEventListener('click', function () {
      var next = effectiveTheme() === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      store('mtd-theme', next);
      syncThemeButton();
    });
    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      if (mq.addEventListener) mq.addEventListener('change', syncThemeButton);
    }
  })();

  /* ================================================================== tooltip */
  var tip = $('tip');
  function showTip(el, x, y) {
    if (!tip) return;
    tip.textContent = el.getAttribute('data-tip');
    tip.hidden = false;
    var r = tip.getBoundingClientRect();
    var left = Math.min(window.innerWidth - r.width - 12, Math.max(12, x + 14));
    var top = y - r.height - 12;
    if (top < 60) top = y + 18;
    tip.style.left = left + 'px';
    tip.style.top = top + 'px';
  }
  function hideTip() { if (tip) tip.hidden = true; }
  document.addEventListener('pointermove', function (e) {
    if (document.body.classList.contains('ruler-drag')) { hideTip(); return; }
    var el = e.target.closest && e.target.closest('[data-tip]');
    if (el) showTip(el, e.clientX, e.clientY); else hideTip();
  });
  document.addEventListener('focusin', function (e) {
    var el = e.target.closest && e.target.closest('[data-tip]');
    if (el) { var r = el.getBoundingClientRect(); showTip(el, r.left + r.width / 2, r.top); }
  });
  document.addEventListener('focusout', hideTip);
  window.addEventListener('scroll', hideTip, { passive: true });

  /* ================================================================== copy */
  function copyText(text, statusEl, selectEl) {
    function fallback() {
      if (selectEl) {
        var range = document.createRange();
        range.selectNodeContents(selectEl);
        var sel = window.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
      }
      if (statusEl) statusEl.textContent = 'Copy is blocked here. The text is selected; press Ctrl+C or Cmd+C.';
    }
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { if (statusEl) statusEl.textContent = 'Copied.'; }, fallback);
      } else fallback();
    } catch (e) { fallback(); }
  }

  /* ================================================================== chart renderer */
  function pct(v, max) { return Math.max(0, Math.min(100, v / max * 100)); }
  function axisHtml(max, step, unit, onTop) {
    var s = '';
    for (var v = 0; v <= max + 0.0001; v += step) {
      var cls = v === 0 ? ' class="first"' : (v + step > max + 0.0001 ? ' class="last"' : '');
      s += '<span' + cls + ' style="left:' + pct(v, max) + '%">' + (Math.round(v * 100) / 100) + '</span>';
    }
    return '<div class="caxis' + (onTop ? ' caxis-top' : '') + '"><div class="caxis-unit">' + esc(unit) + '</div><div class="caxis-scale">' + s + '</div></div>';
  }
  function gridHtml(max, step) {
    var s = '';
    for (var v = step; v < max; v += step) s += '<span class="cgrid" style="left:' + pct(v, max) + '%"></span>';
    return s;
  }
  /* rows: [{label, group, bars:[{from,to,cls,tip}], marks:[{at,tip}], value}] */
  function renderChart(el, rows, o) {
    if (!el) return;
    var html = '';
    if (o.ruler) html += '<div class="cruler-space" aria-hidden="true"></div>';
    if (o.topAxis) html += axisHtml(o.max, o.step, o.unit || '', true);
    var lastGroup = null;
    rows.forEach(function (r) {
      if (r.group && r.group !== lastGroup) { html += '<div class="cgroup">' + esc(r.group) + '</div>'; lastGroup = r.group; }
      var track = gridHtml(o.max, o.step);
      if (o.band) track += '<span class="cband" style="left:' + pct(o.band[0], o.max) + '%;width:' + (pct(o.band[1], o.max) - pct(o.band[0], o.max)) + '%"></span>';
      if (o.line !== undefined) track += '<span class="cline" style="left:' + pct(o.line, o.max) + '%"></span>';
      if (r.ref !== undefined) track += '<span class="cref" style="left:' + pct(r.ref, o.max) + '%"></span>';
      var end = 0;
      (r.bars || []).forEach(function (b) {
        var from = b.from || 0;
        end = Math.max(end, b.to);
        track += '<span class="cbar ' + (b.cls || '') + (from > 0 ? ' range' : '') + '" tabindex="0" data-tip="' + esc(b.tip) + '" style="left:' + pct(from, o.max) + '%;width:' + Math.max(0.6, pct(b.to, o.max) - pct(from, o.max)) + '%"></span>';
      });
      (r.marks || []).forEach(function (m) {
        end = Math.max(end, m.at);
        track += '<span class="cmark" tabindex="0" data-tip="' + esc(m.tip) + '" style="left:' + pct(m.at, o.max) + '%"></span>';
      });
      var val = r.value ? '<span class="crow-val">' + esc(r.value) + '</span>' : '';
      html += '<div class="crow"><div class="crow-label">' + r.label + val + '</div><div class="ctrack">' + track + '</div></div>';
    });
    html += axisHtml(o.max, o.step, o.unit || '');
    if (o.ruler) {
      html += '<div class="cruler-wrap"><div class="cruler-col">' +
        '<div class="cghost" hidden><span class="cghost-pill"></span></div>' +
        '<div class="cruler"><span class="cruler-pill" role="slider" tabindex="0" aria-label="Character ruler: drag, or use the arrow keys" aria-valuemin="0" aria-valuemax="' + o.max + '"></span></div>' +
        '</div></div>';
    }
    el.innerHTML = html;
    el.classList.toggle('has-ruler', !!o.ruler);
  }
  function renderTable(el, head, rows) {
    if (!el) return;
    el.innerHTML = '<table><thead><tr>' + head.map(function (h) { return '<th scope="col">' + esc(h) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      rows.map(function (r) { return '<tr>' + r.map(function (c) { return '<td>' + c + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>';
  }
  function evChip(level) { return '<span class="ev" data-level="' + level.toLowerCase() + '">' + level + '</span>'; }

  /* ================================================================== surface chart */
  var S = MEASURED.surfaces;
  var M = MEASURED.mobile;
  var SURFACES = {
    title: {
      max: 120, step: 20, band: [50, 55], line: 60,
      rows: [
        ['Google desktop SERP title', S.serpTitle, 'Measured', 'Titles up to ' + S.serpTitle[1] + ' chars showed in full, and every title shown in full measured ' + MEASURED.serpTitleCutArial20Px + ' px or less in Arial 20 px; longer titles were cut by Google.'],
        ['AI Overview card, web page', S.aioWeb, 'Measured', '90% of fitting titles were ' + S.aioWeb[0] + ' chars or less; first clip at ' + MEASURED.aiCards[0].clip + ', largest fit ' + S.aioWeb[1] + '.'],
        ['AI Overview card, video', S.aioVideo, 'Measured', 'Clipping starts at ' + MEASURED.aiCards[1].clip + ' chars; largest fit ' + S.aioVideo[1] + '.'],
        ['AI Overview card, no thumbnail', S.aioNone, 'Measured', '90% of fitting titles were ' + S.aioNone[0] + ' chars or less; up to ' + S.aioNone[1] + ' fit, no clipping seen.'],
        ['AI Mode card, web page', S.aiModeWeb, 'Measured', 'Fit up to ' + MEASURED.aiCards[3].fit + ', first clip at ' + MEASURED.aiCards[3].clip + '.'],
        ['AI Mode card, video', S.aiModeVideo, 'Measured', 'Fit up to ' + MEASURED.aiCards[4].fit + ', first clip at ' + MEASURED.aiCards[4].clip + '.'],
        ['Google on a phone, title (375 px)', [60, M.titleFullUpTo], 'Measured', 'All ' + M.titlesUpTo60 + ' titles of 60 chars or less showed in full, over up to 2 lines; up to ' + M.titleFullUpTo + ' fit; the shortest title not shown in full had ' + M.titleShortestNotFull + '. Phone emulation, ' + M.date + '.'],
        ['AI Overview card on a phone, with thumbnail', [M.cardThumbFit, M.cardThumbFit], 'Measured', M.cardThumbBoxPx + ' px title box, Google Sans 16 px, 2 lines: up to ' + M.cardThumbFit + ' fit, clipping from ' + M.cardThumbClip + '. Phone emulation, ' + M.date + '.'],
        ['AI Overview card on a phone, no thumbnail', [M.cardNoThumbFit, M.cardNoThumbFit], 'Measured', M.cardNoThumbBoxPx + ' px title box: up to ' + M.cardNoThumbFit + ' fit, first clip at ' + M.cardNoThumbClip + '. Phone emulation, ' + M.date + '.'],
        ['Screaming Frog title flag', [60, 60], 'Tool', 'Flags titles over 60 chars or 561 px.'],
        ['Moz guidance', [60, 60], 'Tool', 'Under 60 chars displays correctly about 90% of the time.'],
        ['X twitter:title maximum', [70, 70], 'Official', 'X Cards docs (archived): up to 70 chars.'],
        ['X in the browser, visible', [47, 47], 'Community', 'About 47 chars seen in 2023.'],
        ['WhatsApp, 2 lines', [65, 81], 'Community', 'About 65-81 chars seen.'],
        ['LinkedIn compact cards', [70, 119], 'Community', 'About 70-119 chars visible.']
      ]
    },
    desc: {
      max: 210, step: 30, band: [145, 155], line: 160,
      rows: [
        ['Google desktop, no date', S.snippetUndated, 'Measured', 'Full up to ' + S.snippetUndated[1] + ' chars; cut ones averaged ' + MEASURED.snippets[1].avg + '.'],
        ['Google desktop, no date (Portent)', [156, 165], 'Study', 'Peak at 156, drop after 165.'],
        ['Google desktop, date shown: description part', S.snippetDatedDescription, 'Measured', 'About ' + S.snippetDatedDescription[0] + '-' + S.snippetDatedDescription[1] + ' chars left after the 14-15 char date.'],
        ['Google desktop, date shown (Portent)', [138, 148], 'Study', 'Portent recommends 138-148 with a date.'],
        ['Google on a phone, no date (375 px)', [M.snippetCutRange[0], M.snippetFullUpTo], 'Measured', 'Full up to ' + M.snippetFullUpTo + ' chars; cut 3-line snippets kept ' + M.snippetCutRange[0] + '-' + M.snippetCutRange[1] + '. Phone emulation, ' + M.date + '.'],
        ['Google on a phone, date shown (375 px)', [M.snippetDatedCutRange[0], 158], 'Measured', 'Including the 13-15 char date: full up to 158; cut ones kept ' + M.snippetDatedCutRange[0] + '-' + M.snippetDatedCutRange[1] + '. Phone emulation, ' + M.date + '.'],
        ['Google mobile, no date (Portent)', [118, 121], 'Study', 'Peak at 118, drop after 121. Did not hold in the 27 Nov 2026 mobile round (cut snippets kept ' + M.snippetCutRange[0] + '-' + M.snippetCutRange[1] + ').'],
        ['Google mobile, date shown (Portent)', [105, 105], 'Study', 'Mostly cut after about 105.'],
        ['Google mobile (SEO tools)', [105, 120], 'Tool', 'About 105-120 chars.'],
        ['AI card snippet on a phone, with thumbnail', [M.cardThumbSnippetMedian, 65], 'Measured', 'Median ' + M.cardThumbSnippetMedian + ' visible chars in ' + M.cardThumbBoxPx + ' px cards (43-65). Phone emulation, ' + M.date + '.'],
        ['AI card snippet', S.aiCardSnippet, 'Measured', 'About the first ' + S.aiCardSnippet[0] + ' chars show (12 px, 2 lines); median ' + S.aiCardSnippetMedian + ' in web page cards, range 68-' + S.aiCardSnippet[1] + '.'],
        ['Screaming Frog description flag', [155, 155], 'Tool', 'Flags over 155 chars or 985 px.'],
        ['X twitter:description maximum', [200, 200], 'Official', 'X Cards docs (archived): up to 200 chars.'],
        ['X in the browser, visible', [85, 85], 'Community', 'About 85 chars seen in 2023.'],
        ['WhatsApp', [80, 80], 'Community', 'About 80 chars.']
      ]
    }
  };
  function drawSurface(kind) {
    var cfg = SURFACES[kind];
    var rows = cfg.rows.map(function (r) {
      var lo = r[1][0], hi = r[1][1];
      var bars = [{ to: lo, cls: '', tip: r[0] + ': safe ' + lo + ' chars. ' + r[3] }];
      if (hi > lo) bars.push({ from: lo, to: hi, cls: 'soft', tip: r[0] + ': up to ' + hi + ' chars. ' + r[3] });
      return { label: esc(r[0]) + evChip(r[2]), bars: bars, value: lo === hi ? String(lo) : lo + '-' + hi };
    });
    renderChart($('chart-surface'), rows, { max: cfg.max, step: cfg.step, band: cfg.band, line: cfg.line, unit: 'chars', topAxis: true, ruler: true });
    renderTable($('table-surface'), ['Surface', 'Safe', 'Up to', 'Evidence', 'Note'], cfg.rows.map(function (r) {
      return [esc(r[0]), '<span class="num">' + r[1][0] + '</span>', '<span class="num">' + r[1][1] + '</span>', evChip(r[2]), esc(r[3])];
    }));
    surfaceKind = kind;
    setRuler(RULER[kind]);
  }

  /* Character ruler: drag it (or click a row) to test a length against every surface.
     fits = within the safe range; at risk = past the safe range but within the largest
     value seen or documented; over = past that, so expect a cut or a tool flag. */
  var RULER = { title: 55, desc: 155 };
  var surfaceKind = 'title';
  var dragging = false;
  var chartS = $('chart-surface');
  function rulerCol() { return chartS ? chartS.querySelector('.cruler-col') : null; }
  function colRect() { var c = rulerCol(); return c ? c.getBoundingClientRect() : null; }
  function valueAt(clientX) {
    var r = colRect();
    if (!r || !r.width) return null;
    var max = SURFACES[surfaceKind].max;
    return Math.max(0, Math.min(max, Math.round((clientX - r.left) / r.width * max)));
  }
  function inTrackArea(clientX) { var r = colRect(); return !!r && clientX >= r.left - 4 && clientX <= r.right + 4; }
  function placePill(pill, p) {
    pill.style.transform = p < 8 ? 'translateX(-4px)' : (p > 92 ? 'translateX(calc(-100% + 4px))' : 'translateX(-50%)');
  }
  function rowState(n, lo, hi) { return n <= lo ? 'fits' : (n <= hi ? 'at risk' : 'over'); }
  function setRuler(n) {
    if (!chartS || n === null || n === undefined) return;
    var cfg = SURFACES[surfaceKind];
    RULER[surfaceKind] = n;
    var line = chartS.querySelector('.cruler'), pill = chartS.querySelector('.cruler-pill');
    if (!line || !pill) return;
    var p = pct(n, cfg.max);
    line.style.left = p + '%';
    pill.textContent = n + ' chars';
    placePill(pill, p);
    pill.setAttribute('aria-valuenow', String(n));
    pill.setAttribute('aria-valuetext', n + ' characters');
    var groups = { fits: [], 'at risk': [], over: [] };
    var vals = chartS.querySelectorAll('.crow-val');
    cfg.rows.forEach(function (r, i) {
      var st = rowState(n, r[1][0], r[1][1]);
      groups[st].push(r[0]);
      var v = vals[i];
      if (!v) return;
      var chipEl = v.querySelector('.rstat');
      if (!chipEl) { chipEl = document.createElement('span'); v.appendChild(chipEl); }
      chipEl.className = 'rstat rstat-' + st.replace(' ', '-');
      chipEl.textContent = st;
    });
    var out = $('ruler-surface');
    if (out) {
      var what = surfaceKind === 'title' ? 'title' : 'description';
      out.innerHTML = '<strong>A ' + n + '-character ' + what + ':</strong> fits ' + groups.fits.length + ' of ' + cfg.rows.length + ' rows' +
        (groups['at risk'].length ? '. At risk on ' + esc(groups['at risk'].join('; ')) : '') +
        (groups.over.length ? '. Over on ' + esc(groups.over.join('; ')) : '') + '.';
    }
  }
  function hideGhost() { var g = chartS && chartS.querySelector('.cghost'); if (g) g.hidden = true; }
  function endDrag() { dragging = false; document.body.classList.remove('ruler-drag'); }
  if (chartS) {
    chartS.addEventListener('pointermove', function (e) {
      if (dragging) { setRuler(valueAt(e.clientX)); hideGhost(); return; }
      var g = chartS.querySelector('.cghost');
      if (!g) return;
      if (e.pointerType !== 'mouse' || !inTrackArea(e.clientX) || e.target.closest('.cruler-pill')) { g.hidden = true; return; }
      var v = valueAt(e.clientX), r = colRect(), max = SURFACES[surfaceKind].max;
      // hide the hover guide when it would sit on top of the ruler
      if (v === null || Math.abs(v - RULER[surfaceKind]) / max * r.width < 64) { g.hidden = true; return; }
      var p = pct(v, max);
      g.hidden = false;
      g.style.left = p + '%';
      var gp = g.querySelector('.cghost-pill');
      gp.textContent = v + ' chars';
      placePill(gp, p);
    });
    chartS.addEventListener('pointerleave', function () { if (!dragging) hideGhost(); });
    chartS.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      var onPill = !!e.target.closest('.cruler-pill');
      // On touch screens only the ruler itself drags, so the page still scrolls
      if (!onPill && (e.pointerType !== 'mouse' || !inTrackArea(e.clientX))) return;
      dragging = true;
      document.body.classList.add('ruler-drag');
      try { chartS.setPointerCapture(e.pointerId); } catch (err) { /* older browsers */ }
      if (!onPill) setRuler(valueAt(e.clientX));
      e.preventDefault();
    });
    chartS.addEventListener('pointerup', endDrag);
    chartS.addEventListener('pointercancel', endDrag);
    chartS.addEventListener('click', function (e) {
      // a tap on a row moves the ruler there
      if (e.target.closest('.cruler-pill') || !inTrackArea(e.clientX)) return;
      setRuler(valueAt(e.clientX));
    });
    chartS.addEventListener('keydown', function (e) {
      if (!e.target.classList || !e.target.classList.contains('cruler-pill')) return;
      var max = SURFACES[surfaceKind].max, n = RULER[surfaceKind];
      var step = e.shiftKey ? 5 : 1;
      var map = { ArrowRight: n + step, ArrowUp: n + step, ArrowLeft: n - step, ArrowDown: n - step, PageUp: n + 10, PageDown: n - 10, Home: 0, End: max };
      if (!(e.key in map)) return;
      e.preventDefault();
      setRuler(Math.max(0, Math.min(max, map[e.key])));
    });
  }
  document.querySelectorAll('[data-surface]').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('[data-surface]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      drawSurface(b.getAttribute('data-surface'));
    });
  });
  drawSurface('title');

  /* ================================================================== glyph chart */
  var CHECK = String.fromCodePoint(0x2713);
  var EMOJI_CHECK = String.fromCodePoint(0x2705);
  var GLYPHS = [
    { g: 'i l', name: 'i, l', w: 4.44 },
    { g: '|', name: 'pipe', w: 5.20 },
    { g: '. t', name: 'space, full stop, t', w: 5.56 },
    { g: '-', name: 'hyphen', w: 6.66 },
    { g: 's', name: 's', w: 10.00 },
    { g: 'a e o', name: 'a, e, o', w: 11.12 },
    { g: 'A', name: 'A', w: 13.34 },
    { g: 'w', name: 'w', w: 14.44 },
    { g: 'G', name: 'G', w: 15.56 },
    { g: CHECK, name: 'check mark (U+2713)', w: 16.60, sym: true },
    { g: 'm M', name: 'm, M', w: 16.66 },
    { g: 'W', name: 'W', w: 18.88 },
    { g: EM, name: 'em dash (U+2014)', w: 20.00 },
    { g: EMOJI_CHECK, name: 'emoji check mark (U+2705)', w: 23.44, sym: true }
  ];
  function drawGlyph(base) {
    var ref = base === 'narrow' ? 4.44 : 10.5;
    var refName = base === 'narrow' ? '"i"' : 'an average letter';
    var rows = GLYPHS.map(function (x) {
      var mult = (x.w / ref).toFixed(1);
      return {
        label: '<span class="glyph" aria-hidden="true">' + esc(x.g) + '</span>' + esc(x.name),
        bars: [{ to: x.w, cls: x.sym ? 's2' : '', tip: x.name + ': ' + x.w.toFixed(2) + ' px, ' + mult + ' times ' + refName }],
        ref: ref,
        value: x.w.toFixed(2) + ' px, ' + mult + 'x'
      };
    });
    renderChart($('chart-glyph'), rows, { max: 30, step: 5, unit: 'px' });
    renderTable($('table-glyph'), ['Character', 'Width at Arial 20 px', 'Times "i" (4.44 px)', 'Times an average letter (10.5 px)'], GLYPHS.map(function (x) {
      return [esc(x.name), '<span class="num">' + x.w.toFixed(2) + '</span>', '<span class="num">' + (x.w / 4.44).toFixed(1) + '</span>', '<span class="num">' + (x.w / 10.5).toFixed(1) + '</span>'];
    }));
  }
  document.querySelectorAll('[data-glyph-base]').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('[data-glyph-base]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      drawGlyph(b.getAttribute('data-glyph-base'));
    });
  });
  drawGlyph('avg');

  /* ================================================================== rewrite chart */
  var REWRITE = [
    { src: 'Zyppy, early 2022 data', label: 'Titles over 70 characters', v: 99.9, metric: 'rewritten' },
    { src: 'Zyppy, early 2022 data', label: '1-5 characters', v: 96.6, metric: 'rewritten' },
    { src: 'Zyppy, early 2022 data', label: 'Square brackets', v: 77.6, metric: 'rewritten' },
    { src: 'Zyppy, early 2022 data', label: 'Titles over 60 characters', v: 76, metric: 'rewritten (more than 76%)', more: true },
    { src: 'Zyppy, early 2022 data', label: 'Parentheses', v: 61.9, metric: 'rewritten' },
    { src: 'Zyppy, early 2022 data', label: 'All titles', v: 61.6, metric: 'rewritten' },
    { src: 'Zyppy, early 2022 data', label: '20 characters or fewer', v: 50, metric: 'rewritten (more than half)', more: true },
    { src: 'Zyppy, early 2022 data', label: 'Pipes as separators', v: 41.0, metric: 'removed or replaced' },
    { src: 'Zyppy, early 2022 data', label: 'Titles of 51-60 characters', v: 42, from: 39, metric: 'rewritten (lowest band, 39-42%)' },
    { src: 'Zyppy, early 2022 data', label: 'Square brackets, removed entirely', v: 32.9, metric: 'removed' },
    { src: 'Zyppy, early 2022 data', label: 'Number in title but not in H1', v: 25.8, metric: 'number lost' },
    { src: 'Zyppy, early 2022 data', label: 'Dashes as separators', v: 19.7, metric: 'removed' },
    { src: 'Zyppy, early 2022 data', label: 'Parentheses, removed entirely', v: 19.7, metric: 'removed' },
    { src: 'Zyppy, early 2022 data', label: 'Number in both title and H1', v: 2.3, metric: 'number removed' },
    { src: 'John McAlpin, Q1 2025', label: 'All titles', v: 76.04, metric: 'changed', s2: true }
  ];
  renderChart($('chart-rewrite'), REWRITE.map(function (r) {
    var val = (r.from !== undefined ? r.from + '-' : '') + r.v + '%' + (r.more ? '+' : '');
    return {
      group: r.src,
      label: esc(r.label) + ' <span class="muted">(' + esc(r.metric.replace(/ \(.*\)$/, '')) + ')</span>',
      bars: r.from !== undefined
        ? [{ to: r.from, cls: r.s2 ? 's2' : '', tip: r.label + ': ' + r.metric + '. ' + r.src + '.' },
           { from: r.from, to: r.v, cls: 'soft', tip: r.label + ': ' + r.metric + '. ' + r.src + '.' }]
        : [{ to: r.v, cls: r.s2 ? 's2' : '', tip: r.label + ': ' + val + ' ' + r.metric + '. ' + r.src + '.' }],
      value: val
    };
  }), { max: 115, step: 20, unit: '%' });
  // keep the axis to 100 by trimming labels past 100
  (function () {
    var sc = document.querySelector('#chart-rewrite .caxis-scale');
    if (sc) sc.querySelectorAll('span').forEach(function (s) { if (Number(s.textContent) > 100) s.remove(); });
  })();
  renderTable($('table-rewrite'), ['Study', 'Factor', 'Metric', 'Value'], REWRITE.map(function (r) {
    return [esc(r.src), esc(r.label), esc(r.metric), '<span class="num">' + (r.from !== undefined ? r.from + '-' : '') + r.v + '%' + (r.more ? ' (more than)' : '') + '</span>'];
  }));

  /* ================================================================== measured charts */
  (function measured() {
    var meta = $('measured-meta');
    if (meta) meta.textContent = 'Measured ' + MEASURED.date + ', ' + MEASURED.setup + '. Search: ' + MEASURED.search.queries + ' queries (' + MEASURED.search.pageLoads +
      ' pages), ' + MEASURED.search.organicTitles + ' organic titles, ' + MEASURED.search.snippets + ' snippets, ' + MEASURED.search.aiOverviewCards +
      ' AI Overview cards. AI Mode: ' + MEASURED.aiMode.queries + ' queries, ' + MEASURED.aiMode.cards + ' cards. The numbers below come from one data object in the page script, so a new test updates every chart at once.';
    renderChart($('chart-cards'), MEASURED.aiCards.map(function (c) {
      var marks = c.clip ? [{ at: c.clip, tip: c.surface + ', ' + c.type + ': first title that clipped had ' + c.clip + ' chars.' }] : [];
      var name = c.surface + ', ' + c.type;
      var bars = c.p90
        ? [{ to: c.p90, tip: name + ': 90% of fitting titles were ' + c.p90 + ' chars or less (n ' + c.n + ').' },
           { from: c.p90, to: c.fit, cls: 'soft', tip: name + ': largest title that fit had ' + c.fit + ' chars.' }]
        : [{ to: c.fit, tip: name + ': largest title that fit had ' + c.fit + ' chars (n ' + c.n + ').' }];
      return {
        group: c.surface,
        label: esc(c.type) + ' <span class="muted">(' + esc(c.box) + ', n ' + c.n + ')</span>',
        bars: bars,
        marks: marks,
        value: (c.p90 ? '90% at ' + c.p90 + ', ' : '') + 'fit ' + c.fit + (c.clip ? ', clip ' + c.clip : ', no clip seen')
      };
    }), { max: 100, step: 10, unit: 'chars' });
    renderTable($('table-cards'), ['Surface', 'Card type', 'Title box', 'Cards', '90% of fits at or under', 'Largest fit', 'First clip', 'Note'], MEASURED.aiCards.map(function (c) {
      return [esc(c.surface), esc(c.type), esc(c.box), '<span class="num">' + c.n + '</span>', '<span class="num">' + (c.p90 || '') + '</span>', '<span class="num">' + c.fit + '</span>',
        '<span class="num">' + (c.clip || 'none seen') + '</span>', esc(c.note)];
    }));
    var cap = $('cap-cards');
    if (cap) cap.textContent = 'n: ' + MEASURED.search.aiOverviewCards + ' AI Overview cards from ' + MEASURED.search.pageLoads + ' pages and ' + MEASURED.aiMode.cards +
      ' AI Mode cards from ' + MEASURED.aiMode.queries + ' queries, ' + MEASURED.date + '. Title font Google Sans 14 px, weight 500, 2-line clamp. Short titles whose box shrinks to the text are left out.';

    renderChart($('chart-titles'), MEASURED.organicTitles.map(function (r) {
      return { label: esc(r.group) + ' <span class="muted">(n ' + r.n + ')</span>', bars: [{ from: r.min, to: r.max, cls: r.kind === 'cut' ? 's2' : '', tip: r.group + ': ' + r.min + '-' + r.max + ' chars, n ' + r.n + ', up to ' + r.arial20Max + ' px in Arial 20 px.' }], value: r.min + '-' + r.max + ' chars, max ' + r.arial20Max + ' px Arial 20' };
    }), { max: 80, step: 10, line: 60, unit: 'chars' });
    renderTable($('table-titles'), ['Group', 'n', 'Shortest', 'Longest', 'Widest in Arial 20 px'], MEASURED.organicTitles.map(function (r) {
      return [esc(r.group), '<span class="num">' + r.n + '</span>', '<span class="num">' + r.min + '</span>', '<span class="num">' + r.max + '</span>', '<span class="num">' + r.arial20Max + ' px</span>'];
    }));

    renderChart($('chart-brand'), MEASURED.brandOnCard.map(function (r) {
      return {
        label: esc(r.site),
        bars: [{ to: r.organic, tip: r.site + ': organic title showed ' + r.organic + ' chars.' },
               { from: r.organic, to: r.card, cls: 's2', tip: r.site + ': the AI Overview card showed ' + r.card + ' chars' + (r.note ? '; ' + r.note : '') + '.' }],
        value: 'organic ' + r.organic + ', AI card ' + r.card
      };
    }), { max: 80, step: 10, line: 60, unit: 'chars' });
    renderTable($('table-brand'), ['Site', 'Organic title (chars)', 'AI Overview card title (chars)', 'Difference'], MEASURED.brandOnCard.map(function (r) {
      return [esc(r.site), '<span class="num">' + r.organic + '</span>', '<span class="num">' + r.card + '</span>', '<span class="num">+' + (r.card - r.organic) + '</span>'];
    }));
    var capB = $('cap-brand');
    if (capB) capB.textContent = 'Same page, same day (' + MEASURED.date + '). Google shows the site name above organic results, so it trims the end brand there; the AI card keeps it.';
    var capT = $('cap-titles');
    if (capT) capT.textContent = 'n: ' + MEASURED.search.organicTitles + ' organic titles, ' + MEASURED.date + ', ' + MEASURED.setup + '.';

    renderChart($('chart-snippets'), MEASURED.snippets.map(function (r) {
      var marks = r.avg ? [{ at: r.avg, tip: r.group + ': average about ' + r.avg + ' chars.' }] : [];
      return { label: esc(r.group) + ' <span class="muted">(n ' + r.n + ')</span>', bars: [{ from: r.min, to: r.max, cls: r.kind === 'cut' ? 's2' : '', tip: r.group + ': ' + r.min + '-' + r.max + ' chars, n ' + r.n + '.' }], marks: marks, value: r.min + '-' + r.max + (r.avg ? ', avg ' + r.avg : '') };
    }), { max: 240, step: 30, band: [145, 155], line: 160, unit: 'chars' });
    renderTable($('table-snippets'), ['Group', 'n', 'Shortest', 'Longest', 'Average'], MEASURED.snippets.map(function (r) {
      return [esc(r.group), '<span class="num">' + r.n + '</span>', '<span class="num">' + r.min + '</span>', '<span class="num">' + r.max + '</span>', '<span class="num">' + (r.avg || '') + '</span>'];
    }));
    var capS = $('cap-snippets');
    if (capS) capS.textContent = 'n: ' + MEASURED.search.snippets + ' organic snippets, ' + MEASURED.date + '. Roboto 14 px, two lines of 652 px; every cut was made by Google with "...", none by CSS.';
  })();

  /* ================================================================== references filter */
  (function refs() {
    var root = $('refs');
    if (!root) return;
    var rows = Array.prototype.slice.call(root.querySelectorAll('tbody tr'));
    var search = $('ref-search');
    var count = $('refs-count');
    function active(attr) {
      return Array.prototype.slice.call(root.querySelectorAll('[' + attr + '][aria-pressed="true"]')).map(function (b) { return b.getAttribute(attr); });
    }
    function apply() {
      var g = active('data-filter-group'), s = active('data-filter-status');
      var q = (search && search.value || '').trim().toLowerCase();
      var shown = 0;
      rows.forEach(function (r) {
        var ok = (!g.length || g.indexOf(r.getAttribute('data-group')) > -1) &&
          (!s.length || s.indexOf(r.getAttribute('data-status')) > -1) &&
          (!q || r.textContent.toLowerCase().indexOf(q) > -1);
        r.hidden = !ok;
        if (ok) shown++;
      });
      if (count) count.textContent = shown === rows.length ? 'Showing all ' + rows.length + ' references' : 'Showing ' + shown + ' of ' + rows.length + ' references';
    }
    root.querySelectorAll('.chip-btn').forEach(function (b) {
      b.addEventListener('click', function () { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); apply(); });
    });
    if (search) search.addEventListener('input', apply);
  })();

  /* ================================================================== checklist */
  (function gate() {
    var root = $('gate');
    if (!root) return;
    var boxes = Array.prototype.slice.call(root.querySelectorAll('input[type="checkbox"]'));
    var key = 'mtd-gate-v1';
    var saved = {};
    try { saved = JSON.parse(store(key) || '{}') || {}; } catch (e) { saved = {}; }
    function update() {
      var done = boxes.filter(function (b) { return b.checked; }).length;
      var p = $('gate-progress');
      if (p) p.textContent = done + ' of ' + boxes.length + ' checks done' + (done === boxes.length ? '. Ready to publish.' : '');
      var state = {};
      boxes.forEach(function (b) { state[b.getAttribute('data-gate')] = b.checked; });
      store(key, JSON.stringify(state));
    }
    boxes.forEach(function (b) {
      if (saved[b.getAttribute('data-gate')]) b.checked = true;
      b.addEventListener('change', update);
    });
    var reset = $('gate-reset');
    if (reset) reset.addEventListener('click', function () { boxes.forEach(function (b) { b.checked = false; }); update(); });
    update();
  })();

  /* ================================================================== copy citation */
  (function cite() {
    var b = $('cite-copy');
    if (b) b.addEventListener('click', function () { copyText($('cite-text').textContent, $('cite-status'), $('cite-text')); });
  })();

  /* ================================================================== Contents menu in the top bar */
  (function tocPop() {
    var pop = $('toc-pop');
    if (!pop) return;
    pop.addEventListener('click', function (e) { if (e.target.closest('a')) pop.open = false; });
    document.addEventListener('click', function (e) { if (pop.open && !pop.contains(e.target)) pop.open = false; });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && pop.open) { pop.open = false; pop.querySelector('summary').focus(); }
    });
  })();

  /* ================================================================== TOC highlight */
  (function toc() {
    if (!('IntersectionObserver' in window)) return;
    var links = Array.prototype.slice.call(document.querySelectorAll('.toc a[href^="#"]'));
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var targets = Object.keys(map).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var current = null;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          if (current) current.classList.remove('is-active');
          current = map[e.target.id];
          if (current) current.classList.add('is-active');
        }
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    targets.forEach(function (t) { io.observe(t); });
  })();

  /* ================================================================== meta lab */
  var PRESETS = {
    good: {
      title: 'Meta Title Length: Pixel Limits for SERP and AI Cards',
      brand: '',
      desc: 'Meta title length that survives Google: keep titles under 60 chars, since AI video cards clip near 52. See measured pixel limits and a 10-point checklist.',
      kw: 'meta title length',
      h1: 'Meta Title Length and Pixel Limits',
      dated: false, video: false
    },
    weak: {
      title: '[UPDATED] The Ultimate Guide | Meta Titles | SEO | 2027.',
      brand: '',
      desc: 'Meta title length tips!!! The best meta title length guide with meta title length examples, meta title length rules and more.',
      kw: 'meta title length',
      h1: 'Meta Title Length and Pixel Limits',
      dated: false, video: false
    }
  };
  var F = {
    title: $('lab-title'), brand: $('lab-brand'), desc: $('lab-desc'), kw: $('lab-kw'), h1: $('lab-h1'), dated: $('lab-dated'), video: $('lab-video')
  };
  function loadPreset(p) {
    F.title.value = p.title; F.brand.value = p.brand; F.desc.value = p.desc; F.kw.value = p.kw; F.h1.value = p.h1;
    F.dated.checked = p.dated; F.video.checked = p.video;
    renderLab();
  }
  function meter(el, o) {
    var fill = Math.min(o.value, o.max);
    var html = '<div class="meter-head"><span class="meter-name">' + esc(o.name) + '</span><span class="meter-val">' + esc(o.valueText) + '</span></div>';
    html += '<div class="meter-track" role="img" aria-label="' + esc(o.name + ': ' + o.valueText + '. ' + o.legend) + '">';
    if (o.band) html += '<span class="meter-band" style="left:' + pct(o.band[0], o.max) + '%;width:' + (pct(o.band[1], o.max) - pct(o.band[0], o.max)) + '%"></span>';
    html += '<span class="meter-fill ' + (o.cls || '') + '" style="width:' + pct(fill, o.max) + '%"></span>';
    (o.marks || []).forEach(function (m) { html += '<span class="meter-mark' + (m.soft ? ' soft' : '') + '" style="left:' + pct(m.at, o.max) + '%"></span>'; });
    html += '</div><div class="meter-scale">';
    var ms = o.marks || [];
    ms.forEach(function (m, i) {
      var p = pct(m.at, o.max);
      var cls = '';
      if (ms[i + 1] && pct(ms[i + 1].at, o.max) - p < 8) cls = ' class="right"';
      if (ms[i - 1] && p - pct(ms[i - 1].at, o.max) < 8) cls = ' class="left"';
      html += '<span' + cls + ' style="left:' + p + '%">' + esc(String(m.at)) + '</span>';
    });
    html += '</div><p class="note">' + esc(o.legend) + '</p>';
    el.innerHTML = html;
  }
  function clsFor(issues, codes) {
    var lv = issues.filter(function (i) { return codes.indexOf(i.code) > -1; }).map(function (i) { return i.level; });
    return lv.indexOf('FAIL') > -1 ? 'is-fail' : lv.indexOf('WARN') > -1 ? 'is-warn' : '';
  }
  function zoneHtml(text, cuts) {
    // cuts: [{n, cls}] ascending; text after the last cut is Zone 2
    var a = chars(text);
    var out = '', pos = 0;
    cuts.forEach(function (c) {
      var z = chars(zone(text, c.n)).length;
      if (z > pos) { out += '<mark class="' + c.cls + '">' + esc(a.slice(pos, z).join('')) + '</mark>'; pos = z; }
    });
    if (pos < a.length) out += '<span class="z-2">' + esc(a.slice(pos).join('')) + '</span>';
    return out || '<span class="muted">(empty)</span>';
  }
  function serpTitle(t) {
    if (px(t, 20) <= MEASURED.serpTitleCutArial20Px) return { text: t, cut: false };
    var w = t.split(' '), out = '';
    for (var i = 0; i < w.length; i++) {
      var next = out ? out + ' ' + w[i] : w[i];
      if (px(next + ' ...', 20) > MEASURED.serpTitleCutWithDotsPx) break;
      out = next;
    }
    return { text: (out || chars(t).slice(0, 40).join('')) + ' ...', cut: true };
  }
  function serpSnippet(d, dated) {
    var prefix = dated ? MEASURED.dateLabel + ' ' + EM + ' ' : '';
    var budget = MEASURED.serpSnippetBudgetChars - len(prefix);
    if (len(d) <= budget) return { prefix: prefix, text: d, cut: false };
    var w = d.split(' '), out = '';
    for (var i = 0; i < w.length; i++) {
      var next = out ? out + ' ' + w[i] : w[i];
      if (len(next) + 4 > budget) break;
      out = next;
    }
    return { prefix: prefix, text: out + ' ...', cut: true };
  }
  function cardVerdict(kind, n) {
    var v = MEASURED.cardVerdict[kind];
    if (n <= v.fits) return '<span class="status status-pass">FITS</span> ' + n + ' chars; titles this long fit in the Nov 2026 test.';
    if (n <= v.mayClip) return '<span class="status status-warn">MAY CLIP</span> ' + n + ' chars; titles this long sometimes clipped, depending on letter widths.';
    return '<span class="status status-fail">LIKELY CLIPPED</span> ' + n + ' chars; longer than any title that fit this card type.';
  }

  function renderLab() {
    if (!F.title) return;
    var base = F.title.value.trim();
    var brand = F.brand.value.trim();
    var full = brand ? base + ' | ' + brand : base;
    var desc = F.desc.value.trim();
    var kw = F.kw.value.trim();
    var h1 = F.h1.value.trim();
    var dated = F.dated.checked, video = F.video.checked;
    var t = checkTitle(full, kw, h1, video);
    var d = checkDescription(desc, kw, dated);
    var all = t.issues.concat(d.issues);
    var st = statusOf(all);
    var aimT = video ? RULES.title_aim_video : RULES.title_aim;
    var aimD = dated ? RULES.desc_aim_dated : RULES.desc_aim;
    var maxD = dated ? RULES.desc_max_dated : RULES.desc_max;

    $('lab-verdict').innerHTML = chip(st) + '<span>' + (st === 'PASS' ? 'This pair passes every SOP check.' : st === 'WARN' ? 'Close. Fix the warnings below if they apply to this page.' : 'Fix the failures below before you publish.') + '</span>';

    meter($('m-title-chars'), {
      name: 'Title length' + (brand ? ' (with brand)' : ''), value: t.chars, max: 80, valueText: t.chars + ' chars', band: aimT,
      cls: clsFor(t.issues, ['T_TOO_LONG', 'T_ABOVE_AIM', 'T_TOO_SHORT']),
      marks: [{ at: RULES.title_min, soft: true }, { at: RULES.title_zone1, soft: true }, { at: RULES.title_max }],
      legend: 'Shaded: aim ' + aimT[0] + '-' + aimT[1] + '. Marks: ' + RULES.title_min + ' minimum, ' + RULES.title_zone1 + ' end of Zone 1, ' + RULES.title_max + ' limit.'
    });
    meter($('m-title-px'), {
      name: 'Title width, Arial 20 px', value: t.px, max: 700, valueText: fmt(t.px) + ' px',
      cls: clsFor(t.issues, ['T_PX_OVER', 'T_PX_TIGHT']),
      marks: [{ at: RULES.title_px_safe, soft: true }, { at: RULES.title_px_max }],
      legend: 'Marks: ' + RULES.title_px_safe + ' px safe, ' + RULES.title_px_max + ' px budget. Measured in Arial because that is where Google\'s cuts line up, even though it now displays Google Sans.'
    });
    meter($('m-desc-chars'), {
      name: 'Description length', value: d.chars, max: 200, valueText: d.chars + ' chars', band: aimD,
      cls: clsFor(d.issues, ['D_TOO_LONG', 'D_ABOVE_AIM', 'D_TOO_SHORT']),
      marks: [{ at: RULES.desc_min, soft: true }, { at: RULES.desc_zone1, soft: true }, { at: maxD }],
      legend: 'Shaded: aim ' + aimD[0] + '-' + aimD[1] + (dated ? ' (date shown)' : '') + '. Marks: ' + RULES.desc_min + ' minimum, ' + RULES.desc_zone1 + ' end of Zone 1, ' + maxD + ' limit. AI cards show about the first ' + RULES.desc_ai_core + '.'
    });
    meter($('m-desc-px'), {
      name: 'Description width, Arial 14 px', value: d.px, max: 1200, valueText: fmt(d.px) + ' px',
      marks: [{ at: 920, soft: true }, { at: 985, soft: true }],
      legend: 'For reference only: 920 px is the old figure, 985 px is Screaming Frog\'s flag. Google cut snippets measured 834-1,200 px, so use characters.'
    });

    $('z-title').innerHTML = zoneHtml(full, [{ n: RULES.title_zone1, cls: 'z-1' }]);
    $('z-desc').innerHTML = zoneHtml(desc, [{ n: RULES.desc_ai_core, cls: 'z-core' }, { n: RULES.desc_zone1, cls: 'z-1' }]);

    var list = all.length ? '<p class="issues-title">Checks (same codes as meta_check.py)</p><ul>' + all.map(function (i) {
      return '<li class="issue">' + chip(i.level) + '<span><code>' + esc(i.code) + '</code> ' + esc(i.message) + '</span></li>';
    }).join('') + '</ul>' : '<p class="issues-none">No issues. This title and description pass every check in the SOP.</p>';
    $('lab-issues').innerHTML = list;

    // SERP preview
    var site = brand || 'Example';
    var st1 = serpTitle(full);
    var sn = serpSnippet(desc, dated);
    $('pv-serp').innerHTML = '<div class="serp-site"><span class="serp-fav" aria-hidden="true">' + esc(site.charAt(0).toUpperCase()) + '</span><span><span class="serp-sitename">' + esc(site) +
      '</span><br><span class="serp-url">https://example.com/your-page</span></span></div><p class="serp-title">' + esc(st1.text) + '</p><p class="serp-snippet">' +
      (sn.prefix ? '<span class="serp-date">' + esc(sn.prefix) + '</span>' : '') + esc(sn.text) + '</p>';
    $('pv-serp-note').textContent = (st1.cut ? 'Title cut: it is over ' + MEASURED.serpTitleCutArial20Px + ' px in Arial 20 px, so Google would likely shorten it at a word and add " ...". ' : 'Title shown in full. ') +
      (sn.cut ? 'Description cut near ' + MEASURED.serpSnippetBudgetChars + ' chars' + (dated ? ' including the date' : '') + '. ' : 'Description shown in full. ') +
      'Google may still rewrite either one.';

    // Phone preview: 375 px layout measured in the mobile round
    var ph = $('pv-phone');
    if (ph) {
      ph.innerHTML = '<div class="phone-screen"><div class="phone-result"><div class="serp-site"><span class="serp-fav" aria-hidden="true">' + esc(site.charAt(0).toUpperCase()) +
        '</span><span><span class="serp-sitename">' + esc(site) + '</span><br><span class="serp-url">https://example.com/your-page</span></span></div>' +
        '<p class="phone-title">' + esc(full || ' ') + '</p><p class="phone-snippet">' + (sn.prefix ? '<span class="serp-date">' + esc(sn.prefix) + '</span>' : '') + esc(sn.text || ' ') + '</p></div>' +
        '<p class="phone-label">AI Overview source card on a phone (' + M.cardThumbBoxPx + ' px title box)</p>' +
        '<div class="ai-card"><div class="ai-card-text" style="width:' + M.cardThumbBoxPx + 'px"><p class="ai-src">' + esc(site) + '</p><p class="ai-title">' + esc(full || ' ') +
        '</p><p class="ai-snip">' + esc(desc || ' ') + '</p></div><div class="ai-thumb sq" aria-hidden="true">img</div></div></div>';
      var pt = ph.querySelector('.phone-title'), ps = ph.querySelector('.phone-snippet');
      var tLines = Math.min(2, Math.max(1, Math.round(pt.clientHeight / 28)));
      var tClip = pt.scrollHeight > pt.clientHeight + 1, sClip = ps.scrollHeight > ps.clientHeight + 1;
      var n = t.chars;
      var cardPart = n <= M.cardThumbFit
        ? '<span class="status status-pass">FITS</span> the phone AI card with a thumbnail (' + n + ' chars; up to ' + M.cardThumbFit + ' fit).'
        : '<span class="status status-warn">CUT</span> on the phone AI card with a thumbnail: about the first ' + M.cardThumbFit + ' chars show, "' + esc(chars(full).slice(0, M.cardThumbFit).join('')) + '". Fine if that part carries the keyword and promise.';
      $('pv-phone-note').innerHTML = (tClip ? 'Title: longer than 2 lines at 375 px, so a phone would cut it. ' : 'Title: shows in full on ' + tLines + (tLines === 1 ? ' line' : ' lines') + '. ') +
        (sClip || sn.cut ? 'Description: cut near the end of line 3. ' : 'Description: shows in full. ') + cardPart +
        ' In the mobile round every title of 60 chars or less showed in full, and a cut on a phone is OK when Zone 1 carries the message. Google Sans Flex is not installed on most computers, so the clip point here can differ slightly.';
    }

    // AI cards
    var kinds = [
      { k: 'web', name: 'Web page card', thumb: 'sq' },
      { k: 'video', name: 'Video card', thumb: 'wide' },
      { k: 'none', name: 'Card with no thumbnail', thumb: '' }
    ];
    $('pv-ai').innerHTML = kinds.map(function (c) {
      var w = MEASURED.cardWidthsPx[c.k];
      return '<div class="ai-wrap"><div class="ai-card" style="width:' + (w + (c.thumb === 'wide' ? 146 : c.thumb === 'sq' ? 112 : 30)) + 'px;max-width:none"><div class="ai-card-text" style="width:' + w + 'px">' +
        '<p class="ai-src">' + esc(site) + '</p><p class="ai-title">' + esc(full || ' ') + '</p><p class="ai-snip">' + esc(desc || ' ') + '</p></div>' +
        (c.thumb ? '<div class="ai-thumb ' + c.thumb + '" aria-hidden="true">' + (c.thumb === 'wide' ? 'video' : 'img') + '</div>' : '') +
        '</div><p class="ai-meta"><b>' + c.name + '</b> (' + w + ' px title box) ' + cardVerdict(c.k, t.chars) + '</p></div>';
    }).join('');

    // Social previews
    var ogTitle = base || full;
    var ogDesc = shortText(desc, 110);
    var dom = 'example.com';
    $('pv-social').innerHTML =
      '<div class="soc"><div class="soc-img" aria-hidden="true">1200 x 630</div><div class="soc-body"><span class="soc-name">LinkedIn style</span><span class="soc-title">' + esc(ogTitle) + '</span><span class="soc-domain">' + dom + '</span></div></div>' +
      '<div class="soc"><div class="soc-img" aria-hidden="true">1200 x 630</div><div class="soc-body"><span class="soc-name">Facebook style</span><span class="soc-domain">' + dom.toUpperCase() + '</span><span class="soc-title">' + esc(ogTitle) + '</span><span class="soc-desc">' + esc(ogDesc) + '</span></div></div>' +
      '<div class="soc"><div class="soc-img" aria-hidden="true">1200 x 630<span class="soc-overlay"><span>' + esc(ogTitle) + '</span></span></div><div class="soc-body"><span class="soc-name">X style</span><span class="soc-domain">From ' + dom + '</span></div></div>' +
      '<div class="soc"><div class="soc-wa"><div class="soc-img" aria-hidden="true">img</div><div class="soc-body" style="padding:0"><span class="soc-name">WhatsApp style</span><span class="soc-title">' + esc(ogTitle) + '</span><span class="soc-desc two">' + esc(ogDesc) + '</span><span class="soc-domain">' + dom + '</span></div></div></div>';

    // Head tags
    var tags = [
      '<title>' + esc(full) + '</title>',
      '<meta name="description" content="' + esc(desc) + '">',
      '<link rel="canonical" href="https://example.com/your-page">',
      '<meta property="og:type" content="article">',
      '<meta property="og:title" content="' + esc(ogTitle) + '">',
      '<meta property="og:description" content="' + esc(ogDesc) + '">',
      '<meta property="og:url" content="https://example.com/your-page">',
      '<meta property="og:site_name" content="' + esc(brand || 'Example') + '">',
      '<meta property="og:image" content="https://example.com/og-image.png">',
      '<meta property="og:image:width" content="1200">',
      '<meta property="og:image:height" content="630">',
      '<meta property="og:image:alt" content="Describe the image here">',
      '<meta name="twitter:card" content="summary_large_image">'
    ].join('\n');
    $('lab-tags').textContent = tags;
    var cs = $('lab-copy-status');
    if (cs) cs.textContent = '';
  }

  if (F.title) {
    ['title', 'brand', 'desc', 'kw', 'h1'].forEach(function (k) { F[k].addEventListener('input', renderLab); });
    ['dated', 'video'].forEach(function (k) { F[k].addEventListener('change', renderLab); });
    $('lab-good').addEventListener('click', function () { loadPreset(PRESETS.good); });
    $('lab-weak').addEventListener('click', function () { loadPreset(PRESETS.weak); });
    $('lab-copy').addEventListener('click', function () { copyText($('lab-tags').textContent, $('lab-copy-status'), $('lab-tags')); });
    $('lab-form').addEventListener('submit', function (e) { e.preventDefault(); });
    loadPreset(PRESETS.good);
  }

  // expose the checker for console use and tests
  window.metaCheck = { checkTitle: checkTitle, checkDescription: checkDescription, px: px, MEASURED: MEASURED, SOP_VERSION: SOP_VERSION };
})();
