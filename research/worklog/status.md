# Status: what is done, what is not

**Updated:** 2026-12-13. The step-by-step record is in [worklog.md](worklog.md). The proofs are in [erdos_straus.md](erdos_straus.md). The sources behind each credit line are in [forum_review.md](forum_review.md) and [literature_connections.md](literature_connections.md).

## The overarching problem

**Erdős–Straus conjecture (Erdős Problem #242).** For every integer $n>2$ there are positive integers $x<y<z$ with

$$\frac4n=\frac1x+\frac1y+\frac1z.$$

**The conjecture is open.** Nobody has an accepted proof, and it is verified only up to $10^{18}$.

It suffices to prove it for primes $n=p$:

- Primes $p\equiv3\pmod4$ are settled by a classical identity.
- Most primes $p\equiv1\pmod4$ are settled by an explicit construction with $x=(p+3)/4$.
- What remains are the **residual primes**: $p\equiv1\pmod{24}$ with every prime factor of $(p+3)/4$ congruent to $1\bmod3$. Equivalently, the primes $4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$.

For a residual prime we try $x=(p+3)/4+s$, the **shift** $s$. A proof that some shift always works would prove the conjecture. Our results say exactly when each of the shifts $1,2,3$ works, when the safe-prime shifts work, and how rarely the small shifts all fail.

**Legend**

| Label | Meaning |
| --- | --- |
| **Known** | someone else's published or posted result |
| **Known, re-derived** | we proved it independently, but someone else stated it first |
| **Ours ✔** | proved here and independently reviewed; not found elsewhere |
| **Ours ◻** | proved here, not yet reviewed; not found elsewhere |
| **Modulo a preprint** | proved here, assuming a cited theorem from a preprint that is not yet refereed |
| **Computed** | finite computation only |
| **Open** | not done by anyone, as far as we know |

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

**What the forum thread for #242 contains** (18 comments; details in [forum_review.md](forum_review.md)):

- Claimed proofs were dismissed or doubted.
- A Lean repository was judged "not actually a proof" and is now gone.
- One AI-assisted partial claim has had no response.
- Pointers changed the page's references.
- There is no mathematical discussion of fixed shifts.
- The site stopped showing statuses on 6 Oct 2026 and froze comments. Contributions now go through expositions and Lean formalisations.

## B. What we have done

| # | Statement | Status | Evidence |
| --- | --- | --- | --- |
| 1 | Construction for $p\equiv1\pmod4$ with $x=(p+3)/4$; reduction to residual primes | Ours ✔ (the classical ingredients are known) | audit 2026-12-12 |
| 2 | Lemma 2: Jacobi obstruction | Known, re-derived | audit 2026-12-12; Dahan 2026a |
| 3 | Theorem 1: shift 1 works iff $(p+7)/4$ has a prime factor $\equiv3,5,6\pmod7$ | Known, re-derived (Dahan, 5 weeks earlier) | [review](review/review_theorems_1_2.md); computed to $5\cdot10^8$ by two independent programs |
| 4 | **Theorem 2: shift 3 works iff $(p+15)/4$ has a prime factor $q$ with $(q/15)=-1$** | **Ours ✔** | same review and computation |
| 5 | Corollary: outside Mordell's six classes, some shift $\le3$ works | Ours ✔; the mod-7 half is Dahan's | same |
| 6 | **Theorem 3: exact condition for shift 2**, including the exceptional factorizations (b) | **Ours ✔** (Dahan has only sufficient conditions) | [second review](review/review_theorem3_lemma3_theorem4.md); computed to $10^8$ by two independent programs |
| 7 | Corollary 2: minimal shift $>3$ forces $p\equiv1,2,3,4,5,6,9\pmod{11}$ | Known (Ionascu–Wilson) | computed to $10^8$ |
| 8 | Lemma 3: subgroup obstruction; equal to Lemma 2 for prime-power $m$ | Known, re-derived (reviewed) | failure types of shifts 1–12 computed to $3\cdot10^6$ |
| 9 | **Theorem 5: safe-prime shifts** succeed when $x$ has a nonresidue factor and at least $(m-1)/2$ prime factors $\not\equiv\pm1$ | **Ours ✔** | second review; the computation has content for $m=7,11,23$ (to $10^8$); the $m=31$ counterexamples show the hypothesis is needed |
| 10 | Theorem 4.1: residual primes $\ll X/(\log X)^{3/2}$ | Known (Dahan) | ratio about 0.23, stable |
| 11 | **Theorem 4.2–4.3: shift 1 fails $\ll X/(\log X)^2$; shifts 1 and 3 fail $\ll X/(\log X)^{5/2}$** (among residual primes) | **Ours ✔** (proof completed after review) | second review; ratios stable from $10^5$ to $10^8$ |
| 12 | Residual $\iff p=4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$ | elementary; found by our literature agent | computed to $10^7$ (35750 = 35750) |
| 13 | **Corollary 3: almost all residual primes succeed at shift 1**; the failing share is $O((\log X)^{-1/2})$ | **Modulo a preprint** (FHRSS 2025, Thm 1.1, hypotheses checked against its statement); unreviewed | consistent with the share falling from 21.6% to 18.7% |
| 14 | Records 73, 1129, 1201, 21169, 118801, 8803369 (shifts 1, 2, 5, 7, 14, 26) | Computed; known (OEIS) | two independent searches |

**In short.** What is ours and not found elsewhere:

- Theorem 2 (shift 3), reviewed;
- the exact Theorem 3 (shift 2), reviewed;
- Theorem 5 (safe primes), reviewed;
- Theorem 4.2–4.3, reviewed;
- Corollary 3, proved modulo the FHRSS preprint.

None of these proves the conjecture. They describe a structured part of what is left.

## C. Not done (open)

| Item | What is missing | Difficulty |
| --- | --- | --- |
| Corollary 3 fully checked | read FHRSS §4 (local admissibility) and the proof; wait for refereeing | reading |
| Review of Corollary 3 | an independent check of the deduction and the FHRSS hypotheses | short |
| Shifts 4, 6, 7, 10, … | exact lists of exceptional shapes; Theorem 5 covers the safe-prime shifts asymptotically | case analysis |
| General prime $m$ | a Kneser-type version of Theorem 5 | moderate |
| Shifts 1, 2, 3 failing together | a sieve bound $\ll X/(\log X)^3$, which needs case (b) of Theorem 3 | moderate |
| Bounded minimal shift? | heuristics and records say unbounded; no proof either way | hard |
| Formalisation | Lean proofs of Theorems 2 and 3; the site now asks for Lean | moderate; tooling |
| **The conjecture itself** | a shift that provably always works, or another route | open since 1948 |

## D. Where to look

- Proofs and statements: [erdos_straus.md](erdos_straus.md)
- Log of every step: [worklog.md](worklog.md)
- The website and forum: [forum_review.md](forum_review.md)
- Papers, priority check, and the claimed proofs: [literature_connections.md](literature_connections.md)
- Researchers by institution: [researchers.md](researchers.md)
- Independent reviews: [review/](review/)
- 3D picture: [visualization/index.html](visualization/index.html)
