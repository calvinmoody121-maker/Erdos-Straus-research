# 3D visualization of the Erdős–Straus work

`index.html` is a single page with two linked 3D views of [../erdos_straus.md](../erdos_straus.md) and a third tab of plain charts.

1. **Proof map.** There are 53 statements, each a 3D node. They are layered from the full conjecture at the top, through reductions, shift theorems, exact quotient tests, pair and triple obstruction theory, and down to density results and computations. A new open node records the prime-weighted triple-support correlation needed to improve the pair exponent beyond $5/2$; the current sieve supplies only the baseline. The multi-shift path is explicitly shown as reviewed pair constraints → reviewed exact $E_{\{1,5,7\}}$ quotient test → computed pair-to-triple profiles → finite-cover search. A separate reviewed node records the local family removed by shift 7. The bottom rows hold the sharpness question, as two chains that end in open questions:
   - Theorem 4 → Theorem 6 (the $5/2$ bound) → the prime-weighted sum $C(T)$ → the singular-series model (heuristic) → Conjecture B (heuristic) → the open lower bound for $N_{\{1,5\}}$;
   - Lemma 2 → character rank (computed) → the exponent $3/2+|S|/2$ → a positive singular series, with Theorem 7 → Conjecture B → the open question of an unbounded minimal shift (no finite cover).

   The equivalence "pair sharpness ⇔ FHL$_\Lambda$", Hughes 2026 and the conditional $R(X)$ asymptotic sit beside them. Purple "predicts" arrows are heuristic; they are not proofs. Status is shown by colour, shape, and text label. Node labels start hidden to reduce overlap; use Show labels when needed.

   | Status | Shape |
   | --- | --- |
   | Known (published) | blue sphere |
   | Known – also re-derived here | blue sphere with a green "proved here" belt |
   | Proved here – reviewed | cube |
   | Proved here – unreviewed | octahedron |
   | Conditional (on a cited result) | capsule |
   | Heuristic (predicted, not proved) | purple icosahedron |
   | Computed (finite) | drum |
   | Open | ring |
   | Unverified claim | pyramid |

   The status colours pass the dataviz palette validator for colour-blind separation. Grey for unverified claims is neutral on purpose. Arrows mean "A reduces to / implies / uses / checks / is consistent with B", and each type has its own dash pattern. Clicking a node opens its exact statement, status, credit, sources, connections, a concise proof sketch, and a link to the relevant notes. The exact triple criterion is reviewed as a direct conjunction of fixed-shift results; it is not a compact family classification. Profile counts remain computed only. Conditional nodes identify their assumed source and its review status; computations are not presented as proofs.
2. **Residual primes.** There is one dot per residual prime below 10^7 (35 750 points). The x axis is log10 p and the y axis is the minimal shift s. The z axis has one lane per pair (p mod 5, p mod 7), grouped into Mordell's six classes and the three groups that Theorems 1 and 2 cover. Colour also shows s. The records 73, 1129, 1201, 21169, 118801 and 8803369 are ringed and labelled. Hovering over a dot shows p, s, x = (p+3)/4 + s and a full representation 4/p = 1/x + 1/y + 1/z. The browser recomputes that representation from Lemma 1, using the same search order as `shift_solution`, and checks it exactly with BigInt. Clicking a dot pins its details. These include the factorizations of (p+7)/4, (p+11)/4 and (p+15)/4, and what Theorems 1, 3 and 2 say for each. There are filters for every theorem. For example, "p ≡ 7 or 10 mod 11" shows Theorem 3's congruence clause, and "shifts 1, 2 and 3 all fail" shows Theorems 1–3 together.

3. **Charts.** These are six plain SVG charts of saved outputs. They need no WebGL and no chart library, and are drawn by `charts.js` from `charts_data.js`:
   - residual-prime counts against the model;
   - the minimal shift below $10^8$ (log scale);
   - minimal shift by (p mod 5, p mod 7), showing only the 18 classes that occur;
   - joint failures scaled by the Theorem 6 bound;
   - observed ÷ predicted for the singular-series model;
   - which shift to add to {1, 5}, model against data.

   Each chart is tagged COMPUTED (finite counts) or HEURISTIC (the model), and has hover and keyboard readouts and a table view. The side panel summarises what each chart shows. It says that none of them proves any set infinite.

The views are linked. A proof-map node such as Theorem 1 or the Corollary has a button that opens view 2 with the matching filter applied. A selected prime in view 2 links back to the theorem that explains it. Deep links also work: `index.html#scatter=s4plus`, `index.html#node=s2` or `index.html#charts`.

## Opening it

Open `index.html` directly in a browser (from `file://`; no server needed). three.js 0.170.0 (with OrbitControls and CSS2DRenderer) and KaTeX 0.16.11 are vendored in `vendor/` (rebuild steps and licenses in `vendor/README.md`), so the page works offline; the 3D tabs need WebGL, and the Charts tab does not. Keep `vendor/` next to `index.html`. The data comes from `data.js` and `charts_data.js`, loaded by plain `<script src>` tags, which also work from `file://`. Links to `erdos_straus.md` use GitHub-style heading anchors. Opened locally, the browser shows the raw Markdown.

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

The Charts tab reads only saved outputs. To rebuild its data after any of them changes:

```sh
.venv/bin/python research/visualization/make_charts_data.py   # writes research/visualization/charts_data.js
```

It reads `research/data/erdos_singular_series_1e8.json`, `erdos_joint_failures_1e8.json`, `erdos_shift_criterion_1e8.json`, `erdos_shift_character_law_1e8.json` and `data.js`. It records the first 12 hex digits of each file's SHA-256 in `charts_data.js`, and the side panel lists them.

The page reads p mod 5 and p mod 7 off p itself. The script computes the theorem conditions by factoring and asserts that they agree with the direct criterion: Theorem 1 holds if and only if s = 1, Theorem 2 holds if and only if shift 3 succeeds, Theorem 3's (a) or (b) holds if and only if shift 2 fails, and every prime outside Mordell's classes has s ≤ 3. Any mismatch aborts the run. Record primes also get explicit (x, y, z), checked with exact fractions. A larger `--limit` works, but view 2 gets slower above about 10^5 points.

## Checks run

- `node --check` passes on the extracted module script and the fallback script.
- A Node script loaded `data.js` and ran the page's in-browser Lemma 1 code on all 35 750 primes. Every minimal shift, every Mordell flag and every shift-3 flag matched the Python data. The (x, y, z) values for all six records matched `shift_solution`.
- On the data below 10^7, every prime with p ≡ 7 or 10 mod 11 has s ≤ 2 (8 041 primes). Every prime with s > 3 has p mod 11 in {1, 2, 3, 4, 5, 6, 9}. The Theorem 3 flag is always the complement of the shift-2 flag.
- In headless Chrome, both views rendered with no console errors. Hovering, clicking record labels, the filters, deep links and the cross-view buttons all worked.
- After the multi-shift update, Chromium rendered the page at 1440×900 and 390×844. Both sizes showed the canvas and reviewed triple node with no JavaScript/console errors or horizontal overflow; the mobile details panel follows the canvas and the map/scatter tabs still work.
- After the Charts tab and the sharpness nodes were added (2026-12-13), the checks below were run in headless Chrome with the network blocked.
  - `node --check` passes on both inline scripts and on `charts.js`.
  - A static check finds 53 nodes and 115 edges, no edge to a missing node or type, and a proof sketch for every proved node.
  - Every tab and the deep links `#charts`, `#node=sspos` and `#node=hughes` load with no console errors or exceptions.
  - At 1440 px and at 400 px (emulated through DevTools) the charts have no horizontal overflow. Label collisions found by eye were fixed.
  - Use DevTools emulation for phone widths: `--window-size` below Chrome's minimum window width gives a clipped screenshot that is not the page's layout.
- Link check (2026-12-13). Run `python3 research/visualization/check_links.py` after any edit to the page; add `--online` to request the external URLs too. It exits with status 1 on a missing file or anchor. The first run found these faults, now fixed:
  - ten links to files that do not exist at the path given: seven scripts missing the `erdos/` folder, two reports missing the `review/` folder, and `literature_connections.md`, which is in `research/extra_info/`;
  - five section anchors that named bold paragraph titles. GitHub gives anchors only to headings, so these now name the enclosing heading;
  - three of this project's own sources shown as plain text, not links. They now link to `erdos_straus.md`. Mordell's 1969 book stays plain text: it has no URL to link to.
- After the fixes, headless Chrome opened every node panel and found 222 links, none broken. All 16 external URLs return HTTP 200, and each page's title matches its label.
- Links into `research/extra_info/` are labelled "local only": that folder is git-ignored, so they work only on a machine that has it.
- Opened from disk, a Markdown link shows the raw file from the top. A section anchor scrolls to its heading only where the file is rendered, as on GitHub.
