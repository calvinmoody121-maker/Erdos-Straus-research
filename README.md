# Research notes on open problems

This repository holds working notes, exact computations, and reproducible scripts for open problems in mathematics. Every note separates proved statements from finite computations and from leads that still need checking.

## Current focus: the Erdős–Straus conjecture

The conjecture states that for every integer $n>2$ there are distinct positive integers $x<y<z$ with

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

It is open. It is enough to prove it for prime $n$, and it has been verified computationally for all $n\le10^{18}$.

What [research/erdos_straus.md](research/erdos_straus.md) contains. The status of every result is in the [claims ledger](research/worklog/claims_ledger.md), which keeps priority, proof, review and computation as separate columns. If this summary and the ledger disagree, the ledger is right.

- **Reduction (classical ingredients).** An explicit construction with $x=(p+3)/4$ and a classical identity reduce the conjecture to *residual* primes (our term). These are primes $p\equiv1\pmod{24}$ such that every prime factor of $(p+3)/4$ is $\equiv1\pmod3$; equivalently, the primes $4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$. For a residual prime we try $x=(p+3)/4+s$, a *shift* $s$. **All results below are about residual primes only.**
- **Known tools, some rediscovered here.** Bradford's criterion for a fixed shift is known. The Jacobi and subgroup obstructions and the exact condition for shift 1 are also known (Dahan 2026; Jiang 2026 v1, withdrawn). We derived these three independently, later.
- **Residual primes as a quadratic form.** A residual prime $p>3$ is equivalent to a primitive Eisenstein norm $p=4(U^2+UV+V^2)-3$, $\gcd(U,V)=1$. This elementary equivalence is now independently reviewed; its finite check through $10^7$ is supplementary.
- **Shift 3 (Theorem 2).** For residual $p$, shift 3 works if and only if $(p+15)/4$ has a prime factor $q$ with $(q/15)=-1$. Reviewed. Not found in our literature search.
- **Shift 2 (Theorem 3).** For residual $p$, $x=(p+11)/4$ is divisible by $3$. Shift 2 fails if and only if every prime factor of $x$ is a square mod $11$, or $x$ has one explicit exceptional shape $3uw$. Reviewed. The exact condition was not found in our literature search.
- **Safe-prime shifts (Theorem 5).** If $m=4s+3=2r+1$ with $r$ prime, shift $s$ works once $x$ has a nonresidue factor mod $m$ and at least $r$ prime factors $\not\equiv\pm1\pmod m$. Reviewed. Counterexamples at $m=31$ show the safe-prime hypothesis is needed.
- **Subgroup-sensitive shift criterion.** A Kneser condition on the factorization progressions in the Jacobi kernel gives a sufficient success test for any shift with $m=4s+3<p$; it recovers Theorem 5 and exposes the order-5 subgroup obstruction in the $m=31$ examples. The proof was independently reviewed and is explicitly sufficient, not a failure classification. Dahan 2026b, Theorem 2.10, has a related Kneser quotient criterion; whether it contains this fixed-shift form is undetermined.
- **How fast failures thin out (Theorems 4 and 6).** Let $N_S(X)$ count the residual primes $p\le X$ at which every shift in a set $S$ fails.
  - Theorem 4 (reviewed): $N_{\{1\}}(X)=O(X/(\log X)^2)$ and $N_{\{1,3\}}(X)=O(X/(\log X)^{5/2})$, with effective constants.
  - Theorem 6 (reviewed): $N_S(X)=O_S(X/(\log X)^{3/2+|S|/2})$ for every finite set of *tame* shifts ($s=3$, or $4s+3$ a safe prime). Each such shift adds $\tfrac12$ to the exponent. Exponents fitted to data below $10^8$ agree to within about $0.3$.
- **First reviewed pair structure.** If a residual prime fails shifts 1 and 5, every prime factor of $x_1=(p+7)/4$ is a square modulo 7, and shift 5 either has all factors square modulo 23 or has a nonresidue factor with $\Omega_{23}(x_5)\le10$. The reviewed proposition gives necessary structure, not incompatibility. The exceptional branch survives at $10^8$.
- **Exact triple quotient criterion.** For shifts $\{1,5,7\}$, failure is exactly the shift-1 residue condition together with target avoidance by the ratio sets modulo 23 and 31. This direct conjunction is independently reviewed; it is an exact test, not a compressed arithmetic classification or a finite cover.
- **Infinite factorization-level traps.** Infinitely many prime moduli support the subgroup trap, by a reviewed Chebotarev/Dirichlet argument. The result does not produce infinitely many residual-prime examples.
- **Corollary 3 (provisional).** Fuchs, Hsu, Rickards, Schindler and Stange's 2025 preprint, Proposition 3.8, yields the needed lower bound for residual primes after checking its parameters and local condition. Its proof has not been independently audited, and the corollary is unreviewed.
- **Computations.**
  - Every theorem is checked against direct computation for all 289372 residual primes below $10^8$. Theorems 1–2 were also checked by an independent program to $5\cdot10^8$.
  - Pair classifier: $E_{\{1,5\}}$ has 2,353 survivors below $10^7$ and 16,558 below $10^8$; the nonresidue/exponent branch has 97 and 622 respectively.
  - Triple classifier: $E_{\{1,5,7\}}$ has 807 survivors below $10^7$ and 5,483 below $10^8$. These profiles are computation only.
  - These checks are evidence against mistakes, not proofs.
  - [research/data/MANIFEST.json](research/data/MANIFEST.json) records hashes, commands and environments.
  - The minimal-shift records ($p=118801$ needs $s=14$, $p=8803369$ needs $s=26$) reproduce OEIS [A400619](https://oeis.org/A400619).

None of this proves the conjecture.

## Layout

| Path | Contents |
| --- | --- |
| [research/erdos_straus.md](research/erdos_straus.md) | Erdős–Straus: statement, construction, reduction, lemmas, theorems, searches, prior work, and next questions. |
| [research/erdos/erdos_shift_search.py](research/erdos/erdos_shift_search.py) | Shifted-denominator search over all divisors of $D^2$, for $p<100000$. |
| [research/erdos/erdos_shift_criterion.py](research/erdos/erdos_shift_criterion.py) | Independent search using the divisor criterion; reaches $10^8$ in about a minute. |
| [research/erdos/erdos_shift_theorems_check.py](research/erdos/erdos_shift_theorems_check.py) | Checks Theorems 1 and 2 and the Mordell corollary against direct computation. |
| [research/data/](research/data/) | Saved search output. |
| [research/data/erdos_pair_failures_1e8.json](research/data/erdos_pair_failures_1e8.json) | Counts for all 45 pairs among shifts 1–10, for residual primes below $10^8$. |
| [research/data/erdos_triple_failures_123_1e8.json](research/data/erdos_triple_failures_123_1e8.json) | Counts for singles, pairs, and the triple $\{1,2,3\}$ below $10^8$. |
| [research/worklog/status.md](research/worklog/status.md) | What is done (by others and by us) and what is open. |
| [research/worklog/worklog.md](research/worklog/worklog.md) | Working rules and a numbered log of every step. |
| [research/extra_info/forum_review.md](research/extra_info/forum_review.md) | The erdosproblems.com page and forum thread for #242, compared with our notes. |
| [research/extra_info/literature_connections.md](research/extra_info/literature_connections.md) | Paper-by-paper map, priority check, and the claimed proofs. |
| [research/extra_info/researchers.md](research/extra_info/researchers.md) | Researchers working on this and nearby problems, by institution. |
| [research/review/](research/review/) | Independent reviews, with their own verification code. |
| [research/review/check_kneser_shift.py](research/review/check_kneser_shift.py) | Independent standard-library check of the Kneser shift criterion through $p<10^6$, $s\le20$. |
| [research/review/review_kneser_shift.md](research/review/review_kneser_shift.md) | Referee report on the Kneser criterion, the safe-prime corollary, and the $m=31$ examples. |
| [research/review/classify_pair_obstructions_15.py](research/review/classify_pair_obstructions_15.py) | Exact pair profile classifier; saved outputs extend to $10^8$. |
| [research/review/classify_triple_obstructions_157.py](research/review/classify_triple_obstructions_157.py) | Applies the exact shift-7 quotient test to the saved pair survivors. |
| [research/review/data/pair_obstructions_15_1e8.json](research/review/data/pair_obstructions_15_1e8.json) | Full pair survivor factorizations, characters, quotient sets, target cosets, orders, and combined congruence residues below $10^8$. |
| [research/review/data/triple_obstructions_157_1e8.json](research/review/data/triple_obstructions_157_1e8.json) | Pair-to-triple profile transitions and exact shift-7 quotient data below $10^8$. |
| [research/review/review_triple_157.md](research/review/review_triple_157.md) | Independent review of the exact $E_{\{1,5,7\}}$ quotient criterion and its scope. |
| [research/visualization/index.html](research/visualization/index.html) | 3D proof map, 3D plot of residual primes, and charts of the saved computations (open in a browser). |
| [research/visualization/make_charts_data.py](research/visualization/make_charts_data.py) | Writes `charts_data.js` for the Charts tab from saved outputs only; `charts.js` draws the charts. |
| [research/visualization/check_links.py](research/visualization/check_links.py) | Checks that every link in the proof map points to an existing file and heading; `--online` also requests the external URLs. Run it after editing the page. |
| [research/erdos/erdos_shift2_check.py](research/erdos/erdos_shift2_check.py) | Checks Theorem 3 (shift 2), with a brute-force cross-check. |
| [research/erdos/erdos_safe_prime_check.py](research/erdos/erdos_safe_prime_check.py) | Checks Theorem 5 (safe-prime shifts). |
| [research/erdos/erdos_density_counts.py](research/erdos/erdos_density_counts.py) | Density counts for Theorem 4 and the failure types of shifts 1–12. |
| [research/erdos/erdos_joint_failures.py](research/erdos/erdos_joint_failures.py) | Joint failure counts $N_S(X)$ for Theorem 6 and Conjecture A. |
| [research/erdos/erdos_singular_series.py](research/erdos/erdos_singular_series.py) | Singular-series model for simultaneous failures (**heuristic**). It gives the constants $C_S$, compares predictions with counts below $10^8$ for 14 sets (10 of them an out-of-sample test), and runs the residue-class test. |
| [research/erdos/erdos_shift_character_law.py](research/erdos/erdos_shift_character_law.py) | Shared Jacobi characters, $\mathbb F_2$-ranks, the local-zero search, and the model-against-data ranking of the next shift after $\{1,5\}$, for shifts $t\le50$. |
| [research/review/review_sharpness_literature.md](research/review/review_sharpness_literature.md) | Literature review for the sharpness question: Hughes's obstruction, the FHRSS and Iwaniec 1972 audits, and a table of multi-shift results. |
| [research/review/review_theorem6.md](research/review/review_theorem6.md) | Referee report on Theorem 6, with an independent program that reproduces the counts. |
| [research/review/review_sharpness_singular_series.md](research/review/review_sharpness_singular_series.md) | Referee report on "Is the 5/2 exponent sharp?": Lemma 4, Theorem 7, the singular series, the FHL$_\Lambda$ equivalence and the data commentary. Its program, [check_sharpness_singular_series_independent.py](research/review/check_sharpness_singular_series_independent.py), imports nothing from the repository and reruns in about 37 s to $10^8$. |
| [research/review/review_openai_math_collection.md](research/review/review_openai_math_collection.md) | Literature check of the [openai/math](https://github.com/openai/math) manuscript collection: nothing on Erdős–Straus, four adjacent families, and the four manuscripts that Hughes's preprint cites. |
| [research/review/review_hughes_lean_theorem7.md](research/review/review_hughes_lean_theorem7.md) | Hughes's Lean statement of his Theorem 7, compared clause by clause with the printed one: they match, our $R(X)$ use is an instance, and three of the five literature hypotheses were checked against their sources. Nothing was built or run. |
| [research/erdos/make_manifest.py](research/erdos/make_manifest.py) | Writes the provenance manifest `research/data/MANIFEST.json`. |
| [research/worklog/claims_ledger.md](research/worklog/claims_ledger.md) | Status of every claim: priority, proof, review, computation. |
| [research/erdos/erdos_residual_form_check.py](research/erdos/erdos_residual_form_check.py) | Checks that residual primes are the primes $4(U^2+UV+V^2)-3$. |
| [research/extra_info/candidates.md](research/extra_info/candidates.md) | Shortlist of conjectures considered, with status and sources. |
| [research/exact_small/](research/exact_small/) | Paused work on a min–max sign quadratic form ([MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones)): exact values for $n\le7$ and a coding-theory reformulation. |
| `research/extra_info/` | Forum review, literature map and priority check, researcher survey, candidate list, social-media leads. **Ignored by Git**, so these files are local only. |

## Interactive visualizations

Open [research/visualization/index.html](research/visualization/index.html) in a modern browser. It works directly from `file://`, without a local server and without an internet connection. three.js and KaTeX are vendored in [research/visualization/vendor/](research/visualization/vendor/), so keep that folder next to `index.html`. The two 3D tabs need WebGL; the Charts tab does not. The layout adapts to narrow screens, with the visualization above its details panel on mobile.

- **Proof map:** rotate by dragging, zoom with the scroll wheel, and pan with right-drag. Click a node to highlight its direct connections and open its statement, status, sources, proof sketch (when a proof is recorded), and a link to the relevant section of [research/erdos_straus.md](research/erdos_straus.md). Use **Show labels** when you need node labels in the 3D view; the labels are hidden initially to keep the graph legible. The side-panel search filters statements by name and status.
- **Residual-prime plot:** select the second tab, hover over a point for its prime, minimal shift, and a checked representation, or click it to pin the details. Use the filter selector to isolate congruence classes, shifts, theorem conditions, or record primes. A theorem node in the proof map can open this plot with its corresponding filter.
- **Charts:** the third tab, also reachable as `index.html#charts`, has six plain charts:
  - residual-prime counts against the model;
  - minimal shifts;
  - minimal shift by residue class;
  - joint failures scaled by the Theorem 6 bound;
  - observed ÷ predicted for the singular-series model;
  - the next-shift ranking after {1, 5}.

  Each chart is tagged COMPUTED or HEURISTIC. Hover or focus a mark for its values, and open its table for the numbers.
- **Navigation:** **Reset view** restores the camera. The collapsible legends explain status shapes and colours, arrow types, shift colours, and plot groups. Proof-section links open the Markdown notes; when viewing locally, use the repository/editor to read those notes if your browser does not render Markdown.

The map distinguishes published, re-derived, proved, computed, conditional, heuristic, and open claims. A proof sketch and a link identify where a result is established in the notes; they do not upgrade a conditional or unreviewed result, and the visualization does not claim to prove the still-open Erdős–Straus conjecture.

## Reproducing the computations

The scripts need Python 3.10 or later. The Erdős–Straus scripts also need [SymPy](https://www.sympy.org/). The singular-series scripts and the independent review scripts in `research/review/` need [NumPy](https://numpy.org/); the singular-series script also uses mpmath, which SymPy installs. Both are pinned in [requirements.txt](requirements.txt):

```sh
pip install -r requirements.txt
python3 research/erdos/erdos_shift_search.py                 # Erdős–Straus shift search, p < 100000
python3 research/erdos/erdos_shift_criterion.py --limit 100000000 --smax 60  # criterion search to 10^8
python3 research/erdos/erdos_shift_theorems_check.py --limit 100000000       # check Theorems 1 and 2 to 10^8
python3 research/erdos/erdos_shift2_check.py --limit 100000000 --brute 1000000  # Theorem 3
python3 research/erdos/erdos_safe_prime_check.py --limit 30000000 --smax 30      # Theorem 5
python3 research/erdos/erdos_density_counts.py --limit 100000000                 # Theorem 4 table
python3 research/erdos/erdos_joint_failures.py --limit 100000000            # Theorem 6 table
python3 research/erdos/erdos_joint_failures.py --limit 100000000 --shifts 1,2,3,4,5,6,7,8,9,10 --max-set-size 2  # all singles and 45 pairs
python3 research/erdos/erdos_joint_failures.py --limit 100000000 --shifts 1,2,3 --max-set-size 3  # singles, pairs, and the triple {1,2,3}
python3 research/erdos/erdos_singular_series.py --limit 100000000 --euler-cutoff 10000000   # singular-series model vs counts (heuristic)
python3 research/erdos/erdos_shift_character_law.py --limit 100000000 --pair-data research/review/data/pair_obstructions_15_1e8.json  # character law, t <= 50
python3 research/review/check_kneser_shift.py --limit 1000000 --smax 20      # independent Kneser criterion check
python3 research/erdos/make_manifest.py                                      # provenance manifest
python3 research/erdos/erdos_residual_form_check.py --limit 10000000             # quadratic-form description
python3 research/exact_small/exact_small_orders.py     # min–max values F(2), ..., F(7)
python3 research/exact_small/check_cut_code_radius.py  # independent check via covering radii
```

## Claim discipline

- A finite computation never proves a statement about all integers. Label it as computation.
- Treat social-media threads and unreviewed repositories as leads, not authorities.
- Cite primary sources for status claims, with the date they were checked.
- A failed construction is not a counterexample.
