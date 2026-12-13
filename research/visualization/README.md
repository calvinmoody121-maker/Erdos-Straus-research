# 3D visualization of the Erdős–Straus work

`index.html` is a single page with two linked 3D views of [../erdos_straus.md](../erdos_straus.md).

1. **Proof map.** There are 42 statements, each a 3D node. They are layered from the full conjecture at the top, through reductions, shift theorems, exact quotient tests, pair and triple obstruction theory, and down to density results and computations. A new open node records the prime-weighted triple-support correlation needed to improve the pair exponent beyond $5/2$; the current sieve supplies only the baseline. The multi-shift path is explicitly shown as reviewed pair constraints → reviewed exact $E_{\{1,5,7\}}$ quotient test → computed pair-to-triple profiles → finite-cover search. A separate reviewed node records the local family removed by shift 7. Status is shown by colour, shape, and text label. Node labels start hidden to reduce overlap; use Show labels when needed.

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

   The status colours pass the dataviz palette validator for colour-blind separation. Grey for unverified claims is neutral on purpose. Arrows mean "A reduces to / implies / uses / checks / is consistent with B", and each type has its own dash pattern. Clicking a node opens its exact statement, status, credit, sources, connections, a concise proof sketch, and a link to the relevant notes. The exact triple criterion is reviewed as a direct conjunction of fixed-shift results; it is not a compact family classification. Profile counts remain computed only. Conditional nodes identify their assumed source and its review status; computations are not presented as proofs.
2. **Residual primes.** There is one dot per residual prime below 10^7 (35 750 points). The x axis is log10 p and the y axis is the minimal shift s. The z axis has one lane per pair (p mod 5, p mod 7), grouped into Mordell's six classes and the three groups that Theorems 1 and 2 cover. Colour also shows s. The records 73, 1129, 1201, 21169, 118801 and 8803369 are ringed and labelled. Hovering over a dot shows p, s, x = (p+3)/4 + s and a full representation 4/p = 1/x + 1/y + 1/z. The browser recomputes that representation from Lemma 1, using the same search order as `shift_solution`, and checks it exactly with BigInt. Clicking a dot pins its details. These include the factorizations of (p+7)/4, (p+11)/4 and (p+15)/4, and what Theorems 1, 3 and 2 say for each. There are filters for every theorem. For example, "p ≡ 7 or 10 mod 11" shows Theorem 3's congruence clause, and "shifts 1, 2 and 3 all fail" shows Theorems 1–3 together.

The views are linked. A proof-map node such as Theorem 1 or the Corollary has a button that opens view 2 with the matching filter applied. A selected prime in view 2 links back to the theorem that explains it. Deep links also work: `index.html#scatter=s4plus` or `index.html#node=s2`.

## Opening it

Open `index.html` directly in a browser (from `file://`; no server needed). three.js 0.170.0 (with OrbitControls and CSS2DRenderer) and KaTeX 0.16.11 are vendored in `vendor/` (rebuild steps and licenses in `vendor/README.md`), so the page works offline; it needs only WebGL. Keep `vendor/` next to `index.html`. The data comes from `data.js`, loaded by a plain `<script src>`, which also works from `file://`. Links to `erdos_straus.md` use GitHub-style heading anchors. Opened locally, the browser shows the raw Markdown.

## Updating statuses

All proof-map content is in the clearly marked block at the top of the module script in `index.html`: `STATUS`, `NODES` and `EDGES`. For example:

- Current statuses follow independent residual-form, pair, triple, shift-7 local-family, and prime-weighted-reduction reports. The residual-form equivalence, Theorem 6, the pair proposition, the exact triple criterion, and the reduction to the prime-weighted target are reviewed.
- The pair node gives reviewed necessary structure for E{1,5}; the triple node gives a reviewed exact quotient criterion for E{1,5,7}; the local-family node proves shift 7 succeeds on a particular congruence family. None claims pair incompatibility or a finite cover.
- The triple profile and finite-cover nodes are computed-only. The prime-weighted node is OPEN: the local sieve reproduces the $5/2$ baseline, and no extra saving is claimed. The 1e8 transitions are reproducible from the triple classifier and pair-classifier inputs.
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
- After the multi-shift update, Chromium rendered the page at 1440×900 and 390×844. Both sizes showed the canvas and reviewed triple node with no JavaScript/console errors or horizontal overflow; the mobile details panel follows the canvas and the map/scatter tabs still work.
