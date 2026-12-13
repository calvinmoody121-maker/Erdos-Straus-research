# 3D visualization of the Erdős–Straus work

`index.html` is a single page with two linked 3D views of [../erdos_straus.md](../erdos_straus.md).

1. **Proof map.** There are 33 statements, each a 3D node. They are layered from the full conjecture at the top, through the reductions, the shift theorems and lemmas, and the corollaries and computations, down to the density results. Status is shown by colour, by shape and by a text label. Node labels start hidden to reduce overlap; use **Show labels** when needed. The side panel has a statement/status search, and its collapsible legend explains node and arrow encoding.

   | Status | Shape |
   | --- | --- |
   | Known (published) | blue sphere |
   | Known – also re-derived here | blue sphere with a green "proved here" belt |
   | Proved here – reviewed | cube |
   | Proved here – unreviewed | octahedron |
   | Conditional (on a cited result) | capsule |
   | Computed (finite) | drum |
   | Open | ring |
   | Unverified claim | pyramid |

   The status colours pass the dataviz palette validator for colour-blind separation. Grey for unverified claims is neutral on purpose. Arrows mean "A reduces to / implies / uses / checks / is consistent with B", and each type has its own dash pattern. Clicking a node opens its exact statement (rendered with KaTeX), status, credit, sources, connections, a concise proof sketch when an argument is in the notes, and a direct link to the relevant section of `erdos_straus.md`. Conditional results remain marked provisional; computations are not presented as proofs. Statuses and credits follow the "Review status and credit (2026-12-13)" section of `erdos_straus.md` and the credit table in `literature_connections.md`.
2. **Residual primes.** There is one dot per residual prime below 10^7 (35 750 points). The x axis is log10 p and the y axis is the minimal shift s. The z axis has one lane per pair (p mod 5, p mod 7), grouped into Mordell's six classes and the three groups that Theorems 1 and 2 cover. Colour also shows s. The records 73, 1129, 1201, 21169, 118801 and 8803369 are ringed and labelled. Hovering over a dot shows p, s, x = (p+3)/4 + s and a full representation 4/p = 1/x + 1/y + 1/z. The browser recomputes that representation from Lemma 1, using the same search order as `shift_solution`, and checks it exactly with BigInt. Clicking a dot pins its details. These include the factorizations of (p+7)/4, (p+11)/4 and (p+15)/4, and what Theorems 1, 3 and 2 say for each. There are filters for every theorem. For example, "p ≡ 7 or 10 mod 11" shows Theorem 3's congruence clause, and "shifts 1, 2 and 3 all fail" shows Theorems 1–3 together.

The views are linked. A proof-map node such as Theorem 1 or the Corollary has a button that opens view 2 with the matching filter applied. A selected prime in view 2 links back to the theorem that explains it. Deep links also work: `index.html#scatter=s4plus` or `index.html#node=s2`.

## Opening it

Open `index.html` directly in a browser (from `file://`; no server needed). The page loads three.js 0.170 and KaTeX from cdn.jsdelivr.net, so it needs an internet connection and WebGL. The data comes from `data.js`, loaded by a plain `<script src>`, which also works from `file://`. Links to `erdos_straus.md` use GitHub-style heading anchors. Opened locally, the browser shows the raw Markdown.

## Updating statuses

All proof-map content is in the clearly marked block at the top of the module script in `index.html`: `STATUS`, `NODES` and `EDGES`. For example:

- The current statuses reflect both referee reports: `review/review_theorems_1_2.md` and `review/review_theorem3_lemma3_theorem4.md`. Theorems 2–5 and the first corollary are "Proved here – reviewed". Theorem 4's item 1 is credited to Dahan. Lemmas 2–3, Theorem 1 and Corollary 2 are "Known – also re-derived here".
- `resform` (residual primes as a quadratic form) and `thm6` (the joint-shift sieve bound) are "Proved here – unreviewed". Change either to `'reviewed'` only after an independent review.
- `cor3` is "Conditional". Its lower bound uses FHRSS 2025 Proposition 3.8; the parameter and local-condition checks are recorded in `erdos_straus.md`. The proof of that proposition has not been independently audited, and the corollary is unreviewed.
- To add a status, add an entry to `STATUS`, then add its shape to `shapeGeometry()` and `statusIcon()`.

## Regenerating the data

From the repository root:

```sh
.venv/bin/python research/visualization/make_data.py --limit 10000000   # about 5 s, writes research/visualization/data.js
```

`make_data.py` imports `is_residual_prime` and `shift_solution` from `../erdos_shift_criterion.py`. For every residual prime below the limit, it stores p (as gaps / 24), the minimal shift, and flag bits:

- 1: Theorem 1 condition
- 2: Theorem 2 condition
- 4: shift 3 succeeds directly
- 8: Mordell class
- 16: shift 2 succeeds directly
- 32: Theorem 3 failure condition, (a) or (b)

The page reads p mod 5 and p mod 7 off p itself. The script computes the theorem conditions by factoring and asserts that they agree with the direct criterion: Theorem 1 holds if and only if s = 1, Theorem 2 holds if and only if shift 3 succeeds, Theorem 3's (a) or (b) holds if and only if shift 2 fails, and every prime outside Mordell's classes has s ≤ 3. Any mismatch aborts the run. Record primes also get explicit (x, y, z), checked with exact fractions. A larger `--limit` works, but view 2 gets slower above about 10^5 points.

## Checks run

- `node --check` passes on the extracted module script and the fallback script.
- A Node script loaded `data.js` and ran the page's in-browser Lemma 1 code on all 35 750 primes. Every minimal shift, every Mordell flag and every shift-3 flag matched the Python data. The (x, y, z) values for all six records matched `shift_solution`.
- On the data below 10^7, every prime with p ≡ 7 or 10 mod 11 has s ≤ 2 (8 041 primes). Every prime with s > 3 has p mod 11 in {1, 2, 3, 4, 5, 6, 9}. The Theorem 3 flag is always the complement of the shift-2 flag.
- In headless Chrome, both views rendered with no console errors. Hovering, clicking record labels, the filters, deep links and the cross-view buttons all worked.
