/* Charts tab of index.html: plain SVG, no libraries, works from file:// and offline.
   Data: window.CHARTS_DATA, written by make_charts_data.py from saved outputs only.
   Status: counts are COMPUTED (finite ranges); predictions come from the HEURISTIC
   singular-series model. No chart proves anything beyond its range, and none implies
   that any set of residual primes is infinite.
   Exposes window.ESCharts = { render(root), panelHtml() }. */
(function () {
  'use strict';
  const NS = 'http://www.w3.org/2000/svg';
  const C = { surface: '#ffffff', text: '#191919', text2: '#5c5c5c', grid: '#e8e8e6', axis: '#bdbdb9' };
  // Categorical slots in fixed order; validated with the dataviz validate_palette.js (light mode): all checks
  // pass; contrast vs the surface is below 3:1 for slots 2-5, so every chart has direct labels or a table view.
  const PAL = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17'];
  // Minimal shift is ordinal: the same sequential blue ramp as the residual-prime plot (index.html SHIFT_BINS).
  const SHIFT = [
    { key: '1', label: 's = 1', color: '#84b9f3' }, { key: '2', label: 's = 2', color: '#519ced' },
    { key: '3', label: 's = 3', color: '#257de0' }, { key: '4-7', label: 's = 4–7', color: '#1b64be' },
    { key: '8+', label: 's ≥ 8', color: '#0f4a96' }];
  const TAG = { computed: ['COMPUTED', '#b8338a'], heuristic: ['HEURISTIC', '#7b4fc9'] };
  const SUP = { '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
  const pow10 = (k) => '10' + String(k).split('').map((c) => SUP[c]).join('');
  const fmtInt = (n) => Math.round(n).toLocaleString('en-US');
  const fmtX = (x) => {
    const k = Math.floor(Math.log10(x) + 1e-9), lead = x / 10 ** k;
    return Math.abs(lead - 1) < 1e-9 ? pow10(k) : lead.toFixed(0) + '·' + pow10(k);
  };
  const fmtCompact = (v) => v >= 1e6 ? (v / 1e6) + 'M' : v >= 1e3 ? (v / 1e3) + 'K' : String(v);
  const pct = (v, d = 1) => (100 * v).toFixed(d) + '%';
  const setName = (n) => (n === '{}' ? 'S = ∅ (residual primes)' : 'S = ' + n);

  function el(tag, attrs, parent, text) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function h(tag, cls, parent, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }

  /* ------------------------------------------------------------------ tooltip */
  let tip = null;
  function showTip(title, rows, x, y) {
    if (!tip) { tip = h('div', 'ch-tip', document.body); tip.setAttribute('role', 'status'); }
    tip.textContent = '';
    if (title) h('div', 'ch-tip-title', tip, title);
    for (const r of rows) {
      const row = h('div', 'ch-tip-row', tip);
      if (r.color) { const k = h('span', 'ch-key ch-key-' + (r.kind || 'line'), row); k.style.background = r.color; }
      h('b', null, row, r.value);                      // values lead, labels follow
      if (r.name) h('span', 'ch-tip-name', row, r.name);
    }
    tip.style.display = 'block';
    const w = tip.offsetWidth, hh = tip.offsetHeight;
    let left = x + 14, top = y + 14;
    if (left + w > window.innerWidth - 8) left = x - w - 14;
    if (top + hh > window.innerHeight - 8) top = y - hh - 14;
    tip.style.left = Math.max(8, left) + 'px';
    tip.style.top = Math.max(8, top) + 'px';
  }
  function hideTip() { if (tip) tip.style.display = 'none'; }
  function bindTip(target, mark, title, rows) {
    const on = (x, y) => { if (mark) mark.classList.add('ch-hl'); showTip(title, rows, x, y); };
    const off = () => { if (mark) mark.classList.remove('ch-hl'); hideTip(); };
    target.addEventListener('pointermove', (e) => on(e.clientX, e.clientY));
    target.addEventListener('pointerleave', off);
    target.addEventListener('focus', () => { const r = target.getBoundingClientRect(); on(r.left + r.width / 2, r.top + 8); });
    target.addEventListener('blur', off);
  }

  /* ------------------------------------------------------------------ scales, axes, card */
  function scale(type, d0, d1, r0, r1) {
    if (type === 'log') {
      const a = Math.log10(d0), b = Math.log10(d1);
      return (v) => r0 + (Math.log10(v) - a) / (b - a) * (r1 - r0);
    }
    return (v) => r0 + (v - d0) / (d1 - d0) * (r1 - r0);
  }
  function niceTicks(lo, hi, n) {
    const span = hi - lo, mag = 10 ** Math.floor(Math.log10(span / n));
    const step = [1, 2, 2.5, 5, 10].map((k) => k * mag).find((s) => span / s <= n) || 10 * mag;
    const out = [];
    for (let v = Math.ceil(lo / step - 1e-9) * step; v <= hi + 1e-9; v += step) out.push(+v.toFixed(10));
    return out;
  }
  function niceDomain(vals, n, pad = 0.06) {
    let lo = Math.min(...vals), hi = Math.max(...vals);
    const p = (hi - lo) * pad || Math.abs(hi) * 0.05 || 1;
    lo -= p; hi += p;
    const t = niceTicks(lo, hi, n), step = t.length > 1 ? t[1] - t[0] : p;
    lo = Math.min(lo, t[0]); hi = Math.max(hi, t[t.length - 1]);
    lo = Math.floor(lo / step + 1e-9) * step; hi = Math.ceil(hi / step - 1e-9) * step;
    return { domain: [lo, hi], ticks: niceTicks(lo, hi, n) };
  }
  function decimalsFor(ticks) {
    const step = ticks.length > 1 ? Math.abs(ticks[1] - ticks[0]) : 1;
    return Math.max(0, Math.min(4, -Math.floor(Math.log10(step) + 1e-9)));
  }

  function card(root, o) {
    const c = h('section', 'ch-card', root);
    h('h3', 'ch-title', c, o.title);
    const sub = h('p', 'ch-sub', c);
    for (const t of o.tags) { const s = h('span', 'ch-tag', sub, TAG[t][0]); s.style.background = TAG[t][1]; }
    sub.appendChild(document.createTextNode(o.subtitle));
    return c;
  }
  function legend(c, items) {
    const lg = h('div', 'ch-legend', c);
    for (const it of items) {
      const r = h('span', 'ch-leg', lg);
      const k = h('span', 'ch-key ch-key-' + (it.kind || 'line') + (it.dashed ? ' ch-key-dashed' : ''), r);
      if (!it.dashed) k.style.background = it.color;
      r.appendChild(document.createTextNode(it.name));
    }
  }
  function table(c, head, rows, caption) {
    const d = h('details', 'ch-table', c);
    h('summary', null, d, 'Table');
    const tb = h('table', 'small', d);
    if (caption) h('caption', null, tb, caption);
    const tr = h('tr', null, h('thead', null, tb));
    for (const x of head) h('th', null, tr, x);
    const body = h('tbody', null, tb);
    for (const r of rows) { const row = h('tr', null, body); for (const x of r) h('td', null, row, x); }
  }
  function source(c, txt) { h('p', 'ch-src', c, txt); }

  function frame(c, o) {
    const W = o.width, H = o.height, m = o.m;
    const svg = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': o.aria, class: 'ch-svg' }, c);
    const X = scale(o.x.type, o.x.domain[0], o.x.domain[1], m.l, W - m.r);
    const Y = scale(o.y.type, o.y.domain[0], o.y.domain[1], H - m.b, m.t);
    const g = el('g', { 'aria-hidden': 'true' }, svg);
    for (const v of o.y.ticks) {
      const y = Y(v);
      el('line', { x1: m.l, x2: W - m.r, y1: y, y2: y, stroke: C.grid, 'stroke-width': 1 }, g);
      el('text', { x: m.l - 6, y: y + 3.5, 'text-anchor': 'end', class: 'ch-tick' }, g, o.y.fmt(v));
    }
    for (const v of o.x.ticks || []) {
      const x = X(v);
      el('line', { x1: x, x2: x, y1: H - m.b, y2: H - m.b + 4, stroke: C.axis }, g);
      el('text', { x, y: H - m.b + 16, 'text-anchor': 'middle', class: 'ch-tick' }, g, o.x.fmt(v));
    }
    el('line', { x1: m.l, x2: W - m.r, y1: H - m.b, y2: H - m.b, stroke: C.axis, 'stroke-width': 1 }, g);
    if (o.x.title) el('text', { x: (m.l + W - m.r) / 2, y: H - 4, 'text-anchor': 'middle', class: 'ch-axtitle' }, g, o.x.title);
    if (o.y.title) el('text', { x: m.l - 6, y: m.t - 12, 'text-anchor': 'start', class: 'ch-axtitle' }, g, o.y.title);
    return { svg, X, Y, W, H, m };
  }

  /* ------------------------------------------------------------------ line chart with crosshair */
  function lineChart(c, o) {
    const f = frame(c, o), { svg, X, Y, W, H, m } = f;
    for (const r of o.refs || []) {           // reference lines: under the data lines, full width, name + number
      const y = Y(r.y);
      el('line', { x1: m.l, x2: W - m.r, y1: y, y2: y, stroke: C.text2, 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }, svg);
      el('text', { x: r.left ? m.l + 6 : W - m.r, y: y + (r.below ? 13 : -5), 'text-anchor': r.left ? 'start' : 'end', class: 'ch-reflabel' }, svg, r.label);
    }
    for (const s of o.series) {
      const pts = s.pts.map(([x, y]) => [X(x), Y(y)]);
      el('path', { d: 'M' + pts.map((p) => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L'), fill: 'none', stroke: s.color,
        'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
      if (s.markers) for (const p of pts) el('circle', { cx: p[0], cy: p[1], r: 4, fill: s.color, stroke: C.surface, 'stroke-width': 2 }, svg);
      if (o.endLabels) {
        const [x, y] = s.pts[s.pts.length - 1];
        el('circle', { cx: X(x), cy: Y(y), r: 4, fill: s.color, stroke: C.surface, 'stroke-width': 2 }, svg);
        el('text', { x: X(x) + 9, y: Y(y) + 4, class: 'ch-endlabel' }, svg, s.endLabel || s.name);
      }
    }
    const xs = [...new Set(o.series.flatMap((s) => s.pts.map((p) => p[0])))].sort((a, b) => a - b);
    const cross = el('line', { y1: m.t, y2: H - m.b, stroke: C.text2, 'stroke-width': 1, visibility: 'hidden' }, svg);
    const fv = o.y.fmtTip || o.y.fmt;
    const readout = (xv) => o.series.map((s) => {
      const p = s.pts.find((q) => q[0] === xv);
      return p ? { value: fv(p[1]), name: s.name, color: s.color, kind: 'line' } : null;
    }).filter(Boolean).concat((o.refs || []).map((r) => ({ value: fv(r.y), name: r.label, color: C.text2, kind: 'line' })));
    const title = o.x.tipTitle || ((v) => 'X = ' + fmtX(v));
    const show = (xv, cx, cy) => {
      cross.setAttribute('x1', X(xv)); cross.setAttribute('x2', X(xv)); cross.setAttribute('visibility', 'visible');
      showTip(title(xv), readout(xv), cx, cy);
    };
    const hide = () => { cross.setAttribute('visibility', 'hidden'); hideTip(); };
    const hit = el('rect', { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, fill: 'transparent' }, svg);
    hit.addEventListener('pointermove', (e) => {
      const r = svg.getBoundingClientRect(), px = (e.clientX - r.left) * (W / r.width);
      const xv = xs.reduce((b, v) => (Math.abs(X(v) - px) < Math.abs(X(b) - px) ? v : b), xs[0]);
      show(xv, e.clientX, e.clientY);
    });
    hit.addEventListener('pointerleave', hide);
    for (const xv of xs) {                     // keyboard: one focus stop per X position
      const k = el('rect', { x: X(xv) - 6, y: m.t, width: 12, height: H - m.t - m.b, fill: 'transparent', tabindex: 0,
        class: 'ch-focus', 'aria-label': title(xv) + ': ' + readout(xv).map((r) => r.name + ' ' + r.value).join('; ') }, svg);
      k.addEventListener('focus', () => { const r = k.getBoundingClientRect(); show(xv, r.right, r.top + 24); });
      k.addEventListener('blur', hide);
    }
    return f;
  }

  /* ------------------------------------------------------------------ the six charts */
  function chartResidual(root, D, width) {
    const R = D.residual, norm = (r, v) => v * Math.log(r.X) ** R.alpha / r.X;
    const c = card(root, {
      title: 'Residual primes: count against the singular-series model',
      tags: ['computed', 'heuristic'],
      subtitle: ' R(X), the number of residual primes up to X, divided by X/(log X)^(3/2). The model constants were computed before the comparison; nothing is fitted. The dashed line is the limit the model predicts (conditional on Hughes 2026, Theorem 7).',
    });
    const series = [
      { name: 'observed R(X)', color: PAL[0], markers: true, pts: R.rows.map((r) => [r.X, norm(r, r.observed)]) },
      { name: 'model, two-term Selberg–Delange', color: PAL[1], pts: R.rows.map((r) => [r.X, norm(r, r.sd2)]) },
      { name: 'model, first order', color: PAL[2], pts: R.rows.map((r) => [r.X, norm(r, r.first)]) },
    ];
    legend(c, series.map((s) => ({ name: s.name, color: s.color, kind: 'line' })));  // the dashed line is labelled in place
    const nd = niceDomain(series.flatMap((s) => s.pts.map((p) => p[1])).concat([R.C]), 5);
    const dec = decimalsFor(nd.ticks);
    lineChart(c, {
      width, height: 250, m: { l: 52, r: 16, t: 26, b: 34 }, aria: 'Line chart of R(X) normalized by X/(log X)^(3/2), observed and modelled, for X from 10^5 to 10^8.',
      x: { type: 'log', domain: [R.rows[0].X, R.rows[R.rows.length - 1].X], ticks: [1e5, 1e6, 1e7, 1e8], fmt: fmtX, title: 'X (log scale)' },
      y: { type: 'lin', domain: nd.domain, ticks: nd.ticks, fmt: (v) => v.toFixed(dec), fmtTip: (v) => v.toFixed(4), title: 'R(X) · (log X)^(3/2) / X' },
      series, refs: [{ y: R.C, label: 'model limit ' + R.C.toFixed(4), below: true }],
    });
    table(c, ['X', 'R(X)', 'first order', 'two-term SD', 'pure asymptotic', 'R ÷ two-term'],
      R.rows.map((r) => [fmtX(r.X), fmtInt(r.observed), fmtInt(r.first), fmtInt(r.sd2), fmtInt(r.pure), (r.observed / r.sd2).toFixed(3)]));
    source(c, 'Source: research/data/erdos_singular_series_1e8.json (erdos_singular_series.py).');
  }

  function chartMinShift(root, D, width) {
    const M = D.min_shift;
    const cats = Object.keys(M.counts).map(Number).sort((a, b) => a - b).map((s) => ({ s, value: M.counts[s] }));
    const c = card(root, {
      title: 'Minimal working shift of each residual prime below 10⁸',
      tags: ['computed'],
      subtitle: ` Number of residual primes p < 10⁸ (${fmtInt(M.total)} in all) whose smallest working shift is s. Log scale. Shifts 16–25 never occur as minima; the one prime needing s = 26 is p = 8,803,369.`,
    });
    const W = width, H = 250, m = { l: 52, r: 12, t: 26, b: 34 };
    const yt = [1, 10, 100, 1e3, 1e4, 1e5, 1e6];
    // A jump in s (no minima for s = 16..25) gets its own gap on the axis, marked with an ellipsis.
    const brk = cats.findIndex((cat, i) => i > 0 && cat.s - cats[i - 1].s > 1), gapW = brk > 0 ? 0.9 : 0;
    const posOf = (i) => i + 0.5 + (brk > 0 && i >= brk ? gapW : 0);
    const f = frame(c, {
      width: W, height: H, m, aria: 'Column chart, log scale, of residual primes below 10^8 by minimal shift.',
      x: { type: 'lin', domain: [0, cats.length + gapW], ticks: [], fmt: String, title: 'minimal shift s' },
      y: { type: 'log', domain: [0.5, 1e6], ticks: yt, fmt: fmtCompact, title: 'residual primes (log scale)' },
    });
    const { svg, X, Y } = f, slot = X(1) - X(0), bw = Math.min(24, slot * 0.72), y0 = H - m.b;
    cats.forEach((cat, i) => {
      const cx = X(posOf(i)), y1 = Y(cat.value), r = Math.min(4, (y0 - y1) / 2, bw / 2), x0 = cx - bw / 2, x1 = cx + bw / 2;
      const mark = el('path', { d: `M${x0},${y0}V${y1 + r}Q${x0},${y1} ${x0 + r},${y1}H${x1 - r}Q${x1},${y1} ${x1},${y1 + r}V${y0}Z`,
        fill: PAL[0], class: 'ch-mark' }, svg);
      el('text', { x: cx, y: y0 + 16, 'text-anchor': 'middle', class: 'ch-tick' }, svg, String(cat.s));
      // Value labels on the first and last columns only; anchored to the column edge so they clear the y-axis ticks.
      if (i === 0) el('text', { x: x0, y: y1 - 6, 'text-anchor': 'start', class: 'ch-val' }, svg, fmtInt(cat.value));
      if (i === cats.length - 1) el('text', { x: x1, y: y1 - 6, 'text-anchor': 'end', class: 'ch-val' }, svg, fmtInt(cat.value));
      const hit = el('rect', { x: cx - slot / 2, y: m.t, width: slot, height: H - m.t - m.b, fill: 'transparent', tabindex: 0,
        'aria-label': `minimal shift ${cat.s}: ${fmtInt(cat.value)} primes` }, svg);
      bindTip(hit, mark, 'minimal shift s = ' + cat.s, [{ value: fmtInt(cat.value), name: 'residual primes' },
        { value: pct(cat.value / M.total, cat.value / M.total < 0.001 ? 4 : 2), name: 'of all residual primes below 10⁸' }]);
    });
    if (brk > 0) el('text', { x: X(brk + gapW / 2), y: y0 + 16, 'text-anchor': 'middle', class: 'ch-tick' }, svg, '…');
    table(c, ['s', 'residual primes', 'share'], cats.map((cat) => [String(cat.s), fmtInt(cat.value), pct(cat.value / M.total, 4)]));
    source(c, 'Source: research/data/erdos_shift_criterion_1e8.json (erdos_shift_criterion.py).');
  }

  function chartByResidue(root, D, width) {
    const B = D.by_residue;
    const laneTotal = (l) => SHIFT.reduce((a, s) => a + l.bins[s.key], 0);
    // p = 2 (mod 5) never occurs: then 5 divides (p+3)/4 and 5 = 2 (mod 3). Those six lanes are empty, so drop them.
    const lanes = B.lanes.filter((l) => laneTotal(l) > 0);
    const GROUP = { A: "Mordell's classes", C: 'non-residue mod 5', B: 'non-residue mod 7', D: 'non-residue mod 5 and mod 7' };
    const SHORT = { A: "Mordell's classes", C: 'NR mod 5', B: 'NR mod 7', D: 'NR mod 5, 7' };
    const c = card(root, {
      title: 'Minimal shift by (p mod 5, p mod 7), residual primes below 10⁷',
      tags: ['computed'],
      subtitle: ` Share of each minimal shift in each class (${fmtInt(B.total)} primes; NR = quadratic non-residue). No residual prime is ≡ 2 (mod 5), since 5 would divide (p+3)/4, so ${lanes.length} of the 24 classes occur. Theorem 1 gives s = 1 when p is a non-residue mod 7. A residual non-residue mod 5 is ≡ 3 (mod 5), so 5 divides (p+7)/4 and Theorem 1 again gives s = 1. Every shift above 1 is in Mordell's six classes.`,
    });
    legend(c, SHIFT.map((s) => ({ name: s.label, color: s.color, kind: 'rect' })));
    const gap = 0.9, slots = []; let pos = 0, prev = null;
    for (const l of lanes) { if (prev && l.group !== prev) pos += gap; slots.push(pos + 0.5); pos += 1; prev = l.group; }
    // Group captions go on two lines when one line would be wider than its group (narrow screens).
    const nIn = {}; for (const l of lanes) nIn[l.group] = (nIn[l.group] || 0) + 1;
    const slotPx = (width - 52 - 10) / pos;
    const wrap = Object.keys(nIn).some((g) => SHORT[g].length * 6.4 > (nIn[g] + gap) * slotPx);
    const W = width, H = wrap ? 312 : 300, m = { l: 52, r: 10, t: 22, b: wrap ? 78 : 66 };
    const f = frame(c, {
      width: W, height: H, m, aria: `Stacked columns: share of each minimal shift in the ${lanes.length} classes of (p mod 5, p mod 7) that occur, residual primes below 10^7.`,
      x: { type: 'lin', domain: [0, pos], ticks: [], fmt: String },
      y: { type: 'lin', domain: [0, 1], ticks: [0, 0.25, 0.5, 0.75, 1], fmt: (v) => Math.round(100 * v) + '%', title: 'share of the class' },
    });
    const { svg, X, Y } = f, slotW = X(1) - X(0), bw = Math.min(24, slotW * 0.78), y0 = H - m.b;
    lanes.forEach((l, i) => {
      const total = laneTotal(l), cx = X(slots[i]), x0 = cx - bw / 2;
      const segs = SHIFT.map((s) => ({ ...s, n: l.bins[s.key] })).filter((s) => s.n > 0);
      let acc = 0;
      segs.forEach((s, j) => {
        const yb = Y(acc / total), yt = Y((acc + s.n) / total), top = j === segs.length - 1;
        acc += s.n;
        const y1 = top ? yt : yt + 2;           // 2px surface gap between stacked segments
        if (yb - y1 <= 0.5) return;
        const r = top ? Math.min(4, (yb - y1) / 2) : 0;
        const mark = el('path', { d: `M${x0},${yb}V${y1 + r}Q${x0},${y1} ${x0 + r},${y1}H${x0 + bw - r}Q${x0 + bw},${y1} ${x0 + bw},${y1 + r}V${yb}Z`,
          fill: s.color, class: 'ch-mark' }, svg);
        const hit = el('rect', { x: cx - slotW / 2, y: yt, width: slotW, height: Math.max(yb - yt, 3), fill: 'transparent', tabindex: 0,
          'aria-label': `p mod 5 = ${l.m5}, p mod 7 = ${l.m7}, ${s.label}: ${s.n} of ${total}` }, svg);
        bindTip(hit, mark, `(p mod 5, p mod 7) = (${l.m5}, ${l.m7}) · ${GROUP[l.group]}`,
          [{ value: pct(s.n / total), name: s.label, color: s.color, kind: 'rect' }, { value: fmtInt(s.n) + ' of ' + fmtInt(total), name: 'primes in this class' }]);
      });
      el('text', { x: cx, y: y0 + 14, 'text-anchor': 'middle', class: 'ch-tick' }, svg, String(l.m7));
    });
    el('text', { x: m.l - 6, y: y0 + 14, 'text-anchor': 'end', class: 'ch-axtitle' }, svg, 'p mod 7');
    el('text', { x: m.l - 6, y: y0 + 29, 'text-anchor': 'end', class: 'ch-axtitle' }, svg, 'p mod 5');
    for (let i = 0; i < lanes.length;) {               // p mod 5 under each run of lanes with the same group and p mod 5
      let j = i;
      while (j + 1 < lanes.length && lanes[j + 1].group === lanes[i].group && lanes[j + 1].m5 === lanes[i].m5) j++;
      el('text', { x: (X(slots[i]) + X(slots[j])) / 2, y: y0 + 29, 'text-anchor': 'middle', class: 'ch-tick' }, svg, String(lanes[i].m5));
      i = j + 1;
    }
    for (const g of ['A', 'C', 'B', 'D']) {           // group captions
      const idx = lanes.map((l, i) => (l.group === g ? i : -1)).filter((i) => i >= 0);
      if (!idx.length) continue;
      const xa = X(slots[idx[0]]) - bw / 2, xb = X(slots[idx[idx.length - 1]]) + bw / 2;
      el('line', { x1: xa, x2: xb, y1: y0 + 37, y2: y0 + 37, stroke: C.axis }, svg);
      const cx = (xa + xb) / 2, t = el('text', { x: cx, y: y0 + 51, 'text-anchor': 'middle', class: 'ch-ptlabel' }, svg);
      if (!wrap) { t.textContent = SHORT[g]; continue; }
      const words = SHORT[g].split(' ');           // split at the space that best balances the two lines
      let k = 1, bestDiff = Infinity;
      for (let i = 1; i < words.length; i++) {
        const d = Math.abs(words.slice(0, i).join(' ').length - words.slice(i).join(' ').length);
        if (d < bestDiff) { bestDiff = d; k = i; }
      }
      el('tspan', { x: cx, dy: 0 }, t, words.slice(0, k).join(' '));
      if (words.length > 1) el('tspan', { x: cx, dy: 13 }, t, words.slice(k).join(' '));
    }
    table(c, ['class', 'p mod 5', 'p mod 7', 'primes'].concat(SHIFT.map((s) => s.label)),
      lanes.map((l) => [GROUP[l.group], String(l.m5), String(l.m7), fmtInt(laneTotal(l))].concat(SHIFT.map((s) => fmtInt(l.bins[s.key])))));
    source(c, 'Source: research/visualization/data.js (make_data.py, which also asserts Theorems 1–3 on every prime).');
  }

  function chartJoint(root, D, width) {
    const J = D.joint;
    const c = card(root, {
      title: 'Joint failures, scaled by the Theorem 6 bound',
      tags: ['computed'],
      subtitle: ' N_S(X), the residual primes up to X at which every shift in S fails, divided by X/(log X)^α(S), where α(S) = 3/2 + |S|/2. Level lines are consistent with the exponent of Theorem 6; they do not show that it is sharp.',
    });
    const series = J.sets.map((s, i) => ({ name: 'S = ' + s.name + ', exponent ' + s.alpha, endLabel: s.name, color: PAL[i],
      markers: true, pts: s.rows.map((r) => [r.X, r.normalized]) }));
    const nd = niceDomain([0].concat(series.flatMap((s) => s.pts.map((p) => p[1]))), 5, 0.04);
    lineChart(c, {
      width, height: 260, m: { l: 46, r: 112, t: 26, b: 34 }, endLabels: true,
      aria: 'Line chart of N_S(X) divided by X/(log X)^alpha for five shift sets, X from 10^5 to 10^8.',
      x: { type: 'log', domain: [1e5, 1e8], ticks: [1e5, 1e6, 1e7, 1e8], fmt: fmtX, title: 'X (log scale)' },
      y: { type: 'lin', domain: [0, nd.domain[1]], ticks: nd.ticks.filter((t) => t >= 0), fmt: (v) => v.toFixed(1), fmtTip: (v) => v.toFixed(3), title: 'N_S(X) · (log X)^α(S) / X' },
      series,
    });
    table(c, ['S', 'α(S)', 'X', 'N_S(X)', 'L_S(X)', 'scaled'],
      J.sets.flatMap((s) => s.rows.map((r) => [s.name, String(s.alpha), fmtX(r.X), fmtInt(r.N), fmtInt(r.L), r.normalized.toFixed(4)])));
    source(c, 'Source: research/data/erdos_joint_failures_1e8.json (erdos_joint_failures.py).');
  }

  function chartModel(root, D, width) {
    const S = D.model.sets;
    const c = card(root, {
      title: 'Observed ÷ predicted for the singular-series model',
      tags: ['heuristic', 'computed'],
      subtitle: ' Observed count ÷ model prediction (two-term Selberg–Delange) for five shift sets; each count is the all-Jacobi branch. The constants were computed before the comparison; nothing is fitted. Ratios near 1 support the model; they prove nothing.',
    });
    const series = S.map((s, i) => ({ name: setName(s.name), color: PAL[i], markers: true, pts: s.rows.map((r) => [r.X, r.observed / r.sd2]) }));
    legend(c, series.map((s) => ({ name: s.name, color: s.color, kind: 'line' })));  // the dashed line is labelled in place
    const nd = niceDomain(series.flatMap((s) => s.pts.map((p) => p[1])).concat([1]), 5);
    lineChart(c, {
      width, height: 260, m: { l: 46, r: 16, t: 26, b: 34 },
      aria: 'Line chart of observed divided by predicted counts for five shift sets, X from 10^5 to 10^8.',
      x: { type: 'log', domain: [1e5, 1e8], ticks: [1e5, 1e6, 1e7, 1e8], fmt: fmtX, title: 'X (log scale)' },
      y: { type: 'lin', domain: nd.domain, ticks: nd.ticks, fmt: (v) => v.toFixed(decimalsFor(nd.ticks)), fmtTip: (v) => v.toFixed(3), title: 'observed ÷ predicted' },
      series, refs: [{ y: 1, label: 'observed = predicted', left: true }],   // left end: every line is below 1 there
    });
    table(c, ['S', 'singular series', 'C_S', 'X', 'observed', 'predicted', 'ratio'],
      S.flatMap((s) => s.rows.map((r) => [s.name, s.singular_series.toFixed(3), s.C.toFixed(5), fmtX(r.X), fmtInt(r.observed), fmtInt(r.sd2), (r.observed / r.sd2).toFixed(3)])));
    source(c, 'Source: research/data/erdos_singular_series_1e8.json. The ten sets of the Theorem 6 table, an out-of-sample test, are in the notes.');
  }

  function chartRanking(root, D, width) {
    const K = D.ranking, pts = K.points;
    const c = card(root, {
      title: 'Which shift to add to {1, 5}: the model against the data',
      tags: ['heuristic', 'computed'],
      subtitle: ` For each shift t ≤ 50 (t ≠ 1, 5): the model's relative constant ϱ_t (across) against the share of the ${fmtInt(K.survivors)} primes below 10⁸ failing shifts 1 and 5 that also fail shift t (up). Leading-branch failures follow the model line (Spearman ${K.spearman_leading}); all failures do not (${K.spearman_exact}).`,
    });
    const series = [
      { name: 'all failures of shift t (exact)', color: PAL[0], key: 'exact' },
      { name: 'leading-branch failures only', color: PAL[1], key: 'leading' },
    ];
    legend(c, series.map((s) => ({ name: s.name, color: s.color, kind: 'dot' })).concat([{ name: 'model, leading branch: ' + K.model_slope + ' · ϱ_t', dashed: true }]));
    const W = width, H = 290, m = { l: 46, r: 16, t: 26, b: 36 };
    const xmax = Math.ceil(Math.max(...pts.map((p) => p.rho)));
    const f = frame(c, {
      width: W, height: H, m, aria: 'Scatter plot of the model constant rho_t against exact and leading-branch failure rates for shifts up to 50.',
      x: { type: 'lin', domain: [0.8, xmax], ticks: niceTicks(1, xmax, 6), fmt: String, title: 'model constant ϱ_t = C(1,5,t) / C(1,5)' },
      y: { type: 'lin', domain: [0, 1], ticks: [0, 0.25, 0.5, 0.75, 1], fmt: (v) => Math.round(100 * v) + '%', title: 'share of the {1,5} survivors failing t' },
    });
    const { svg, X, Y } = f;
    const xr = Math.min(xmax, 1 / K.model_slope);
    el('line', { x1: X(0.8), y1: Y(0.8 * K.model_slope), x2: X(xr), y2: Y(xr * K.model_slope), stroke: C.text2, 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }, svg);
    for (const s of series) {
      for (const p of pts) {
        const cx = X(p.rho), cy = Y(p[s.key]);
        const mark = el('circle', { cx, cy, r: 4, fill: s.color, stroke: C.surface, 'stroke-width': 2, class: 'ch-mark' }, svg);
        const hit = el('circle', { cx, cy, r: 12, fill: 'transparent', tabindex: 0,
          'aria-label': `shift ${p.t}, m = ${p.m}: ${s.name} ${pct(p[s.key])}, rho ${p.rho}` }, svg);
        bindTip(hit, mark, `shift t = ${p.t} · m = ${p.m}` + (p.branches > 1 ? ` · ${p.branches} leading branches` : ''), [
          { value: pct(p.exact), name: 'fail shift t (all failures)', color: PAL[0], kind: 'dot' },
          { value: pct(p.leading), name: 'fail through a leading branch', color: PAL[1], kind: 'dot' },
          { value: pct(p.rho * K.model_slope), name: 'model, leading branch', color: C.text2, kind: 'line' },
          { value: p.rho.toFixed(3), name: 'ϱ_t' }]);
      }
    }
    // Selective direct labels: the model's best, the data's best, the extreme. Each label takes the first nearby
    // position whose box is clear of every dot and of earlier labels; a far position gets a leader line.
    const dots = pts.flatMap((p) => series.map((s) => [X(p.rho), Y(p[s.key])]));
    const placed = [];
    for (const t of [40, 7, 48]) {
      const p = pts.find((q) => q.t === t);
      if (!p) continue;
      const px = X(p.rho), py = Y(p.exact), txt = `t = ${t} (m = ${p.m})`, w = txt.length * 6.2;
      let best = null;
      for (const r of [1, 2.2, 3.6, 5]) {
        for (const [ux, uy] of [[1, 0], [-1, 0], [0.6, -1], [0.6, 1], [-0.6, -1], [-0.6, 1]]) {
          const dx = ux * 9 * r, dy = uy * 12 * r, end = dx < 0, bx = end ? px + dx - w : px + dx;
          const box = [bx - 2, py + dy - 7, bx + w + 2, py + dy + 8];
          if (box[0] < m.l || box[2] > W - m.r || box[1] < m.t - 6 || box[3] > H - m.b) continue;
          let hits = 0;
          for (const [qx, qy] of dots) if (qx > box[0] - 5 && qx < box[2] + 5 && qy > box[1] - 5 && qy < box[3] + 5) hits++;
          for (const b of placed) if (!(box[2] < b[0] || box[0] > b[2] || box[3] < b[1] || box[1] > b[3])) hits += 100;
          if (!best || hits < best.hits) best = { dx, dy, end, box, hits, far: r > 1 };
          if (hits === 0) break;
        }
        if (best && best.hits === 0) break;
      }
      if (!best) continue;
      placed.push(best.box);
      if (best.far) el('line', { x1: px, y1: py, x2: best.end ? best.box[2] : best.box[0], y2: py + best.dy, stroke: C.text2, 'stroke-width': 1 }, svg);
      el('text', { x: px + best.dx, y: py + best.dy + 4, 'text-anchor': best.end ? 'end' : 'start', class: 'ch-ptlabel' }, svg, txt);
    }
    table(c, ['t', 'm_t', 'ϱ_t', 'all failures', 'leading branch', 'model', 'branches'],
      pts.slice().sort((a, b) => a.rho - b.rho).map((p) => [String(p.t), String(p.m), p.rho.toFixed(3), pct(p.exact), pct(p.leading), pct(p.rho * K.model_slope), String(p.branches)]));
    source(c, 'Source: research/data/erdos_shift_character_law_1e8.json (erdos_shift_character_law.py).');
  }

  /* ------------------------------------------------------------------ public API */
  let built = false;
  function render(root) {
    const D = window.CHARTS_DATA;
    root.textContent = '';
    if (!D) { h('p', 'ch-intro', root, 'charts_data.js did not load; run make_charts_data.py and keep the file next to index.html.'); return; }
    h('p', 'ch-intro', root, 'Six views of the saved computations. Each chart is tagged COMPUTED (finite counts) or HEURISTIC (the singular-series model). Hover or focus a mark for its values; every chart has a table.');
    const grid = h('div', 'ch-grid', root);
    const probe = h('section', 'ch-card', grid);
    const width = Math.max(300, Math.floor(probe.clientWidth - 26));
    grid.removeChild(probe);
    for (const fn of [chartResidual, chartMinShift, chartByResidue, chartJoint, chartModel, chartRanking]) {
      try { fn(grid, D, width); } catch (e) { h('p', 'ch-intro', grid, 'A chart failed to draw: ' + e.message); console.error(e); }
    }
    built = true;
  }
  let timer = null;
  window.addEventListener('resize', () => {
    const root = document.getElementById('charts');
    if (!built || !root || root.style.display === 'none') return;
    clearTimeout(timer); timer = setTimeout(() => render(root), 150);
  });
  function escHtml(s) { return String(s).replace(/[&<>"]/g, (ch) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch])); }
  function panelHtml() {
    const D = window.CHARTS_DATA;
    const src = D ? Object.values(D.sources).map((s) => `<li><code>${escHtml(s.path)}</code> · sha256 ${escHtml(s.sha256_12)}…</li>`).join('') : '';
    return `<h2>Charts</h2>
      <p>Summaries of the saved computations, drawn as plain charts.</p>
      <h3>How to read the tags</h3>
      <ul><li><b>COMPUTED</b>: exact counts over a stated finite range. True in that range only.</li>
      <li><b>HEURISTIC</b>: predictions of the singular-series model. Its constants are derived before any comparison with the data, and nothing is fitted. Agreement below 10⁸ is evidence for the model, not a proof.</li></ul>
      <h3>What the charts show</h3>
      <ul><li><b>Residual primes.</b> The count follows the model to within about 2% from 10⁶ on.</li>
      <li><b>Minimal shift.</b> Shift 1 already works for 81% of residual primes below 10⁸, and large minimal shifts are rare.</li>
      <li><b>By residue class.</b> Theorem 1 at work: outside Mordell's six classes every residual prime has minimal shift 1.</li>
      <li><b>Joint failures.</b> Scaled by the Theorem 6 bound, the counts are roughly level from 10⁶ on. The largest set, with only 1,247 primes at 10⁸, moves by up to 13%. This is consistent with the bound being sharp, and does not prove it.</li>
      <li><b>Observed ÷ predicted.</b> The model is within 9% of the counts for all five sets at 10⁸.</li>
      <li><b>Next shift.</b> The model ranks the leading-branch failures well, but not all failures. Its best shift, t = 40 (m = 163), has the fewest leading-branch failures. Yet 93% of the {1, 5} survivors below 10⁸ fail it in some way, the most of any t ≤ 50. The fewest failures at 10⁸ are at t = 7 (m = 31), the model's second choice.</li></ul>
      <p class="muted">No chart shows that any set of residual primes is infinite, and none proves the conjecture.</p>
      <h3>Data</h3>
      <p class="muted"><code>charts_data.js</code>, written by <code>make_charts_data.py</code> from these saved outputs:</p><ul class="muted" style="overflow-wrap:anywhere">${src}</ul>`;
  }
  // Styles for this tab only, so index.html needs no chart CSS.
  const css = `
  .charts-root { position: absolute; inset: 0; overflow-y: auto; background: #ffffff; padding: 12px 16px 24px; }
  .ch-intro { font-size: 12.5px; color: #5c5c5c; margin: 0 0 10px; max-width: 980px; }
  .ch-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(460px, 1fr)); gap: 16px; }
  @media (max-width: 640px) { .ch-grid { grid-template-columns: minmax(0, 1fr); } }
  .ch-card { border: 1px solid #dcdcda; border-radius: 8px; padding: 10px 12px 8px; background: #ffffff; min-width: 0; }
  .ch-title { font-size: 14.5px; margin: 0 0 3px; }
  .ch-sub { font-size: 12px; color: #5c5c5c; margin: 0 0 6px; }
  .ch-tag { display: inline-block; color: #ffffff; font-size: 10px; font-weight: 700; letter-spacing: .04em; border-radius: 3px; padding: 1px 5px; margin-right: 4px; }
  .ch-legend { display: flex; flex-wrap: wrap; gap: 3px 14px; font-size: 12px; color: #191919; margin: 2px 0 2px; }
  .ch-leg { display: inline-flex; align-items: center; gap: 6px; }
  .ch-key { display: inline-block; flex: none; }
  .ch-key-line { width: 16px; height: 2px; border-radius: 1px; }
  .ch-key-dashed { width: 16px; height: 0; border-top: 1.5px dashed #5c5c5c; background: none; }
  .ch-key-rect { width: 10px; height: 10px; border-radius: 2px; }
  .ch-key-dot { width: 8px; height: 8px; border-radius: 50%; }
  .ch-svg { display: block; width: 100%; height: auto; overflow: visible; }
  .ch-tick { font-size: 10.5px; fill: #5c5c5c; font-variant-numeric: tabular-nums; }
  .ch-axtitle { font-size: 11px; fill: #5c5c5c; }
  .ch-endlabel, .ch-val, .ch-ptlabel { font-size: 11px; fill: #191919; }
  .ch-reflabel { font-size: 10.5px; fill: #5c5c5c; }
  .ch-mark { transition: opacity .08s; }
  .ch-hl { opacity: .72; }
  .ch-focus { pointer-events: none; }
  .ch-svg [tabindex]:focus { outline: none; }
  .ch-svg [tabindex]:focus-visible { outline: 2px solid #1757ac; }
  .ch-table { overflow-x: auto; }
  .ch-table summary { cursor: pointer; font-size: 12px; color: #1757ac; margin-top: 4px; }
  .ch-table table { margin-top: 4px; font-variant-numeric: tabular-nums; }
  .ch-src { font-size: 11px; color: #5c5c5c; margin: 6px 0 0; }
  .ch-tip { position: fixed; z-index: 50; display: none; pointer-events: none; background: #ffffff; border: 1px solid #999999; border-radius: 6px;
    padding: 6px 9px; font-size: 12.5px; box-shadow: 0 2px 8px rgba(0,0,0,.15); max-width: 360px; color: #191919; }
  .ch-tip-title { font-weight: 600; margin-bottom: 3px; }
  .ch-tip-row { display: flex; align-items: center; gap: 6px; }
  .ch-tip-name { color: #5c5c5c; }`;
  const st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);
  window.ESCharts = { render, panelHtml };
})();
