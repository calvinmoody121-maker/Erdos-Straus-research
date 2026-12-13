# Status: what is done, what is not

**Updated:** 2026-12-13. The step-by-step record is in [worklog.md](worklog.md). The proofs are in [erdos_straus.md](../erdos_straus.md). The sources behind each credit line are in [forum_review.md](../extra_info/forum_review.md) and [literature_connections.md](../extra_info/literature_connections.md).

## The overarching problem

**Erdős–Straus conjecture (Erdős Problem #242).** For every integer $n>2$ there are positive integers $x<y<z$ with

$$\frac4n=\frac1x+\frac1y+\frac1z.$$

**The conjecture is open.** Nobody has an accepted proof, and it is verified only up to $10^{18}$.

It suffices to prove it for primes $n=p$:

- Primes $p\equiv3\pmod4$ are settled by a classical identity.
- Most primes $p\equiv1\pmod4$ are settled by an explicit construction with $x=(p+3)/4$.
- What remains are the **residual primes**: $p\equiv1\pmod{24}$ with every prime factor of $(p+3)/4$ congruent to $1\bmod3$. Equivalently, the primes $4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$.

For a residual prime we try $x=(p+3)/4+s$, the **shift** $s$. A proof that some shift always works would prove the conjecture. The results below say exactly when each of the shifts $1,2,3$ works, when the safe-prime shifts work, and how fast the set of residual primes defeating a given set of shifts shrinks.

**Domain.** Every result below is about residual primes only, unless it says otherwise. Read outside that domain, a statement can be false. For example, "$(p+11)/4$ is divisible by $3$" fails for $p=29$, which is not residual.

**How to read the status.** [claims_ledger.md](claims_ledger.md) is the authority. It gives each result four *separate* statuses: priority (Known / Rediscovered / Apparently original / Undetermined), proof (Proved here / Conditional / Provisional), review (Reviewed / Unreviewed), and computation range. A result can be reviewed without being original, or apparently original without being reviewed. The tables here summarize the ledger and must agree with it.

## A. What others have done (from the website, forum and literature)

| Item | Who and where | Status |
| --- | --- | --- |
| Problem statement; prime reduction | Erdős Problem #242 (Bloom) | Known |
| $p\equiv3\pmod4$ identity | classical | Known |
| Mordell's six classes mod 840 | Mordell 1969 | Known |
| No polynomial identity covers a class of squares | Schinzel 2000 | Known |
| Two-divisor criterion; Type I/II; counting solutions | Elsholtz–Tao 2013 | Known |
| Criterion for a fixed first denominator (our Lemma 1) | Bradford 2024; Dahan 2026a, Thm 2.6 | Known |
| Jacobi obstruction per shift (our Lemma 2) | Dahan 2026a, Thms 4.7–4.8; Jiang 2026 v1 (withdrawn); Yamamoto 1965 (Type II half) | Known |
| Subgroup obstruction (our Lemma 3) | Dahan 2026a, Prop 4.9; Jiang v1, Prop 7.3 | Known |
| Exact condition for shift 1 (our Theorem 1) | Dahan 2026b, Thm 2.9(b),(c) | Known |
| Residual primes $\ll X/(\log X)^{3/2}$ (our Theorem 4.1) | Dahan 2026a, Prop 4.14 | Known |
| Residues mod 11 left after shifts $\le3$ (our Corollary 2) | Ionascu–Wilson 2011, Thm 2.1 | Known |
| Lower bound for primes of the form $Bf(x,y)+A$ | Fuchs–Hsu–Rickards–Schindler–Stange 2025 | Known (preprint) |
| Verification to $10^{17}$, then $10^{18}$ | Salez 2014; arXiv:2509.00128 | Computed (the latter not peer reviewed) |
| Minimal-shift records (A400619/A400620) | Witteveen, OEIS 2026 | Computed; we reproduce them |
| Exceptional set: Vaughan bound, explicit forms, exponents $3/4$ and $5/7$ | Vaughan 1970; Pomerance–Weingartner 2025; Trybushnyi 2026; Dahan 2026b | Known (the 2026 papers are preprints) |
| Claimed full proofs | Bradford 2026 (covering step asserted, not proved); Dyachenko 2025 (conditional by its own text) | **Unverified** |

**What the forum thread for #242 contains** (18 comments; details in [forum_review.md](../extra_info/forum_review.md)):

- Claimed proofs were dismissed or doubted.
- A Lean repository was judged "not actually a proof" and is now gone.
- One AI-assisted partial claim has had no response.
- Pointers changed the page's references.
- There is no mathematical discussion of fixed shifts.
- The site stopped showing statuses on 6 Oct 2026 and froze comments. Contributions now go through expositions and Lean formalisations.

## B. What we have done

Notation: $R(X)$ counts residual primes $p\le X$, and $N_S(X)$ counts those for which every shift in the set $S$ fails. All implied constants are effective; those of Theorem 6 depend on $S$.

| # | Statement | Priority | Proof · review | Computation |
| --- | --- | --- | --- | --- |
| 1 | Construction with $x=(p+3)/4$; reduction to residual primes | Undetermined / Rediscovered | Proved · Reviewed | — |
| 2 | Lemma 2: Jacobi obstruction | Rediscovered (Dahan) | Proved · Reviewed | asserted at every shift tried, $p<10^8$ |
| 3 | Lemma 3: subgroup obstruction | Rediscovered (Dahan) | Proved · Reviewed | $p<3\cdot10^6$, shifts 1–12 |
| 4 | Theorem 1: shift 1 works $\iff(p+7)/4$ has a prime factor $\equiv3,5,6\pmod7$ | Rediscovered (Dahan, 5 weeks earlier) | Proved · Reviewed | $p<10^8$ (ours), $p<5\cdot10^8$ (referee) |
| 5 | **Theorem 2**: shift 3 works $\iff(p+15)/4$ has a prime factor $q$ with $(q/15)=-1$ | **Apparently original** | Proved · Reviewed | same |
| 6 | Corollary 1: outside Mordell's six classes, some shift $\le3$ works | Rediscovered in part | Proved · Reviewed | $p<10^8$ |
| 7 | **Theorem 3** (residual $p$): $3\mid(p+11)/4$, and shift 2 fails $\iff$ (a) or the explicit exceptional shape (b) | **Apparently original** (Dahan has only sufficient conditions) | Proved · Reviewed | $p<10^8$, two independent programs |
| 8 | Corollary 2: min shift $>3$ ⇒ $p\equiv1,2,3,4,5,6,9\pmod{11}$ | Rediscovered (Ionascu–Wilson) | Proved · Reviewed | $p<10^8$ |
| 9 | **Theorem 5**: safe prime $m=2r+1$, a nonresidue factor, and $\Omega_m(x)\ge r$ ⇒ success | **Apparently original** | Proved · Reviewed | hypothesis met only for $m=7,11,23$; $p<10^8$ |
| 10 | Theorem 4.1: $R(X)=O(X/(\log X)^{3/2})$ | Rediscovered (Dahan) | Proved · Reviewed | ratio 0.237→0.229 |
| 11 | **Theorem 4.2–4.3**: $N_{\{1\}}(X)=O(X/(\log X)^2)$, $N_{\{1,3\}}(X)=O(X/(\log X)^{5/2})$ | **Apparently original** (a direct application of a standard sieve) | Proved · Reviewed | ratios stable, $10^5$–$10^8$ |
| 12 | **Theorem 6(b)**: $N_S(X)=O_S(X/(\log X)^{3/2+\lvert S\rvert/2})$ for every finite set $S$ of tame shifts (e.g. $N_{\{1,2,3\}}=O(X/(\log X)^3)$) | **Apparently original**; part (a) Rediscovered in substance (Dahan Thm 4.3) | Proved · **Reviewed** ([review_theorem6.md](../review/review_theorem6.md); part (a) restricted to shifts $s\ge1$, expository fixes applied) | referee reproduced all 84 counts; fitted exponents within ±0.3, 10 sets, $p<10^8$ (not evidence of sharpness) |
| 13 | Residual $\iff p=4(U^2+UV+V^2)-3$, $\gcd(U,V)=1$ for prime $p>3$ | Undetermined | Proved · **Reviewed** ([review_residual_form.md](../review/review_residual_form.md)) | $p<10^7$; computation supplementary |
| 14 | Corollary 3: $R(X)\asymp X/(\log X)^{3/2}$; $N_{\{1\}}/R=O((\log X)^{-1/2})$ and $N_{\{1,3\}}/R=O((\log X)^{-1})$ | Undetermined | **Conditional** on unrefereed FHRSS 2025 Prop. 3.8 | **Reviewed application and deduction**; external analytic proof not independently reconstructed | consistent (21.6% → 18.7%) |
| 15 | Conjecture A: $N_S(X)\asymp_SX/(\log X)^{3/2+\lvert S\rvert/2}$ | — | Heuristic | consistent with the data, $p<10^8$ |
| 16 | Records 73, 1129, 1201, 21169, 118801, 8803369 (min shifts 1, 2, 5, 7, 14, 26) | Known (OEIS) | — | two independent searches |
| 17 | **Subgroup-sensitive Kneser criterion**: subgroup inequalities for the Jacobi-kernel factorization set ⇒ shift success for any $m=4s+3<p$ | Dahan 2026b Thm 2.10(c) gives the exact ratio-set criterion on its prime-shift domain; (K) implies success but the converse fails at $(409,59)$. Priority of (K) remains undetermined. | Proved · Reviewed; comparison independently reviewed | independent checker: $p<10^6$, $s\le20$ |
| 18 | **Exact quotient obstruction (QK)**: actual ratio-set stabilizer quotient characterizes failure and forces a Kneser deficit for any $m=4s+3<p$ | Exact ratio criterion known (Bradford 2024; Dahan 2026a); general-modulus quotient formulation and two-prime corollary have no priority claim | Proved · **Reviewed** | $p<10^6$, $s\le20$: 4,540 residual primes; 49,048 failures |
| 19 | **Infinite 2-generated obstruction moduli**: infinitely many prime $m\equiv7\pmod{24}$ support factorization-level traps | Chebotarev/Dirichlet application; does not produce residual-prime examples | Proved · **Reviewed** for the factorization-level statement | no genuine-prime infinitude |
| 20 | **Pair obstruction for $E_{\{1,5\}}$**: shift 1 forces $\mathcal Q_1=K_7$; shift 5 failure forces the safe-prime alternative | Direct corollary of reviewed single-shift results; no novelty claim | Proved · **Reviewed** ([review_pair_obstructions_15.md](../review/review_pair_obstructions_15.md)) | $p<10^6$: 350 survivors; $p<10^7$: 2,353; $p<10^8$: 16,558 |
| 21 | **Exact $E_{\{1,5,7\}}$ quotient criterion**: shift 1's QR condition and target avoidance for $\mathcal Q_{23}(x_5)$ and $\mathcal Q_{31}(x_7)$ | Direct conjunction of reviewed criteria; no novelty claim | Proved · **Reviewed** ([review_triple_157.md](../review/review_triple_157.md)); exact test, not compressed families | Pair-to-triple classification through $10^8$ |
| 22 | **Shift-7 local-family elimination**: $p\equiv1\pmod{16}$ and $p\bmod31\in-\langle2\rangle$ imply shift 7 succeeds | Direct consequence of QK; no novelty claim | Proved · **Reviewed** ([review_shift7_local_family.md](../review/review_shift7_local_family.md)) | 1,413 pair survivors below $10^8$ satisfy the condition |
| 23 | **$E_{\{1,5,7\}}$ profiles**: exact quotient transitions from pair failures to triple failures | Computation only | Computed only | 2,353 to 807 below $10^7$; 16,558 to 5,483 below $10^8$ |
| 24 | **Prime-weighted reduction (PW)**: a $C(T)\ll T/(\log T)^{3/2+\delta}$ estimate yields a pair exponent $5/2+\eta$ for $0<\eta<\min(\delta,9/22)$ | Undetermined | Proved here (conditional implication) · **Reviewed** ([review_prime_weighted_reduction.md](../review/review_prime_weighted_reduction.md)) | No new computation required |
| 25 | **Prime-weighted triple-support correlation** $C(T)$: strict improvement beyond the baseline $T/(\log T)^{3/2}$ | Undetermined | **Open**; local sieve gives only baseline | No scan rerun |
| 26 | **Theorem 7**: no congruence obstruction to simultaneous Jacobi failure, for any finite set of shifts (with Lemma 4, reciprocity bookkeeping) | Undetermined (shift-by-shift form of the Yamamoto/Schinzel square-class obstruction) | Proved · **Reviewed** ([review_sharpness_singular_series.md](../review/review_sharpness_singular_series.md)) | 2324 sets, 6801 branch choices: no Jacobi-branch zero |
| 27 | **Singular series** $\mathfrak S^\psi_S$: convergent, positive on the Jacobi branch, local dimension $\tfrac32+\tfrac{\lvert S\rvert}2$ whatever the character rank | Undetermined | Proved · **Reviewed** (same report) | $\mathfrak S_{1,5}=5.96413$ (three independent codes) |
| 28 | **Conjecture B** (refines A): $N_S(X)\sim C_SX/(\log X)^{3/2+\lvert S\rvert/2}$, $C_S=\sum_\psi C^\psi_S>0$; $C_{1,5}=0.17412$ | — | **Heuristic** (constants derived before comparison) | obs./SD2 $1.00$–$1.09$ at $10^8$ for 14 sets, including the 10 Theorem 6 sets as an out-of-sample test; predicted correlation $1.785$ against observed $1.781$ for $\{1,3\}$ |
| 29 | Pair sharpness ⇔ Hypothesis FHL$_\Lambda$ (three-shift prime-weighted Frobenian correlation; Hughes Remark 43 obstruction) | Undetermined | **Conditional**; the equivalence itself is proved and **Reviewed** (same report) | — |
| 30 | $R(X)\sim c_RX/(\log X)^{3/2}$, $c_R\approx0.20749$ | via Hughes 2026 Thm 7 (unrefereed). His method follows Lü–Wang–Wu and an openai/math manuscript; he reproves the steps and assumes neither ([review_openai_math_collection.md](../review/review_openai_math_collection.md)). His Lean statement of Thm 7 matches the printed one ([review_hughes_lean_theorem7.md](../review/review_hughes_lean_theorem7.md)) | **Conditional** | obs./SD2 $0.98$–$1.00$ |
| 31 | Any lower bound $N_{\{1,5\}}(X)\gg X/(\log X)^A$ | — | **Open** (no result in a bounded literature search) | — |

**Results not found in our literature search** (the search is documented in the ledger; not finding a source does not prove novelty):

- Theorem 2 (shift 3): reviewed.
- Theorem 3 (shift 2), in its exact form: reviewed.
- Theorem 5 (safe-prime shifts): reviewed.
- Theorem 4.2–4.3: reviewed. These are a routine use of a standard sieve.
- Theorem 6(b) (several tame shifts at once): **reviewed**; the exponent remains an upper bound, not a sharp asymptotic.
- Theorem 7 (no congruence obstruction for any finite shift set) and the singular-series statements: proved and **reviewed** ([review_sharpness_singular_series.md](../review/review_sharpness_singular_series.md)), after four fixes. Conjecture B and the constants $C_S$ are heuristic. Under them, no finite shift set covers every residual prime, and Theorem 7 already rules out every covering argument built from congruences alone.
- Corollary 3: **conditional on FHRSS Proposition 3.8**; application and deduction reviewed, external analytic proof not independently reconstructed.
- The subgroup-sensitive Kneser criterion and its Dahan comparison are independently reviewed; **priority remains undetermined**. The exact quotient obstruction and two-prime corollary are reviewed, with no novelty claim.

The expanded finite scan of all 45 pairs among shifts 1–10 gives pairwise joint-failure ratios between 0.893 and 1.781 at $X=10^8$; the ratio for shifts $\{1,2,3\}$ is 2.244. These are computations, not evidence for asymptotic independence or a proof of the sieve exponent.

None of these proves the conjecture. Together they say that each tame shift added to the list shrinks the set of residual primes defeating all of them by a factor of about $(\log X)^{1/2}$. They do not say that the set ever becomes empty.

**What the computations add.** Every theorem above matches direct computation over its tested range. This guards against algebra and coding mistakes, but it is not part of any proof: no theorem here reduces to a finite check. See "What the computations do and do not show" in [erdos_straus.md](../erdos_straus.md).

## C. Not done (open), in priority order

| # | Item | What is missing | Difficulty |
| --- | --- | --- | --- |
| 1 | Prime-weighted pair correlation | Prove a strict saving for $C(T)$ beyond $T/(\log T)^{3/2}$, or obtain another reviewed correlation estimate that improves Theorem 6 for $E_{\{1,5\}}$ | very hard |
| 2 | Strengthen the $E_{\{1,5\}}$ structure | classify or count the shift-5 nonresidue branch $\Omega_{23}(x_5)\le10$ under the shift-1 factor restriction; data through $10^8$ shows $\Omega=3,4$, not a proved sharpening | hard |
| 3 | Structural classification of $E_{\{1,5,7\}}$ | compress the exact quotient test into arithmetic families and explain the 5,483 finite survivors | hard |
| 4 | General pair-obstruction theorem | use $x_b-x_a=b-a$ and simultaneous quotient traps to derive structural compatibility conditions | hard |
| 5 | Theorem 6 for every shift | apply or strengthen the subgroup-sensitive Kneser criterion to bound failures for non-tame shifts such as 4, 7, 10 | moderate |
| 6 | FHRSS source proof | independently reconstruct Proposition 3.8's half-dimensional sieve proof; Corollary 3's application and conditional deduction are already reviewed | hard |
| 7 | Singular series $C_S$ | computed (heuristic) for 14 sets; it predicts the measured correlations, e.g. $\{1,3\}$: $1.785$ against $1.781$. Remaining: an independent review of the derivation, the upward drift of obs./SD2, and $\{1,2,3,5\}$, $\{1,5,7\}$, whose correlation ratios are still rising towards the model | moderate |
| 8 | Lower bound in Conjecture A | a lower-bound sieve for primes with several half-dimensional conditions; would prove the minimal shift unbounded | hard |
| 9 | Lean formalisation | the chain definitions → divisibility lemmas → Lemma 1 → Lemma 2 → Theorems 2 and 3 | moderate; tooling |
| 10 | **The conjecture itself** | a shift that provably always works, or another route | open since 1948 |

## D. Where to look

- Proofs and statements: [erdos_straus.md](../erdos_straus.md)
- Status of every claim: [claims_ledger.md](claims_ledger.md)
- Kneser criterion proof review: [review_kneser_shift.md](../review/review_kneser_shift.md)
- Log of every step: [worklog.md](worklog.md)
- Provenance of every computation: [MANIFEST.json](../data/MANIFEST.json)
- The website and forum: [forum_review.md](../extra_info/forum_review.md)
- Papers, priority check, and the claimed proofs: [literature_connections.md](../extra_info/literature_connections.md)
- Researchers by institution: [researchers.md](../extra_info/researchers.md)
- Independent reviews: [review/](../review/)
- 3D picture and charts: [visualization/index.html](../visualization/index.html) (the Charts tab is `index.html#charts`)
