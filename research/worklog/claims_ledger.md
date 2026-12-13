# Claims ledger

**Updated:** 2026-12-13. The ledger is the authority on the status of each result. If prose elsewhere ([../erdos_straus.md](../erdos_straus.md), [status.md](status.md), the README) seems to say more, the ledger wins, and the prose is a bug to fix.

## Vocabulary

Each result has one value on each of four separate axes. Do not merge them: a result can be reviewed and still not be original, or original and still unreviewed.

**Priority** (who had it first):

| Term | Meaning |
| --- | --- |
| **Known** | Published or posted by others before this work; we did not prove it ourselves, or proved it only for our own use. |
| **Rediscovered** | Obtained here independently, then found in earlier work. The credit belongs to the earlier work. |
| **Apparently original** | No earlier source found after the documented search below. This is not proof of novelty: a search can support a novelty claim, never settle it. |
| **Undetermined** | Not specifically searched for, or too elementary for a search to be meaningful. |

**Proof** (is there an argument):

| Term | Meaning |
| --- | --- |
| **Proved here** | A complete proof is written in [../erdos_straus.md](../erdos_straus.md). |
| **Conditional** | Proved here, assuming an external result whose applicability has been checked against its statement. |
| **Provisional** | Some required verification of the proof or its dependencies is still outstanding. |

**Review** (has someone else checked the proof):

| Term | Meaning |
| --- | --- |
| **Reviewed** | The proof was checked line by line by a separate reviewer, recorded in [../review/](../review/). |
| **Unreviewed** | Not yet checked by anyone but its author. |

**Computed** (finite evidence): the range over which the statement was checked by program, and by which programs. This is evidence, never proof; see "What the computations do and do not show" in [../erdos_straus.md](../erdos_straus.md).

**Domain.** Unless a row says otherwise, every result is about **residual primes**. These are primes $p\equiv1\pmod{24}$ such that every prime factor of $(p+3)/4$ is $\equiv1\pmod3$. A statement read outside that domain can be false: for example, $3\mid(p+11)/4$ fails for $p=29$.

**Literature search.** The search behind "Apparently original" is recorded in [../extra_info/literature_connections.md](../extra_info/literature_connections.md) (priority check) and [../extra_info/forum_review.md](../extra_info/forum_review.md) (§4), with dates. **Both files are in `research/extra_info/`, which `.gitignore` excludes, so they are not in the repository.** Anyone reading only the repository cannot audit the search. Track those two files if this ledger is to be shared.

## The ledger

$m_s=4s+3$; "ours" = [../erdos/](../erdos/) scripts; "referee" = [../review/](../review/) programs (independent code; what is and is not shared is described in [../erdos_straus.md](../erdos_straus.md)).

| Result | Statement (short) | Priority | Proof | Review | Computed | Depends on |
| --- | --- | --- | --- | --- | --- | --- |
| Construction | $p\equiv1\ (4)$, $q\mid p(p+3)/4$, $q\equiv2\ (3)$ ⇒ explicit $x=(p+3)/4$ solution | Undetermined (likely classical; the excluded set is Dahan 2026a Cor 4.12) | Proved here | Reviewed (audit 2026-12-12) | — | — |
| Reduction | conjecture ⇐ all residual primes | Rediscovered (the $c=3$ blind set of Dahan 2026a) | Proved here | Reviewed (2026-12-12) | — | Construction, classical identity, Mordell |
| Lemma 0 | $\gcd(px,m)=1$ when $m<p$ | Undetermined (elementary) | Proved here | Reviewed | — | — |
| Lemma 1 | fixed-shift criterion: $t\mid x^2$, $t\equiv-x$ or $-\tfrac14\pmod m$ | **Known** (Bradford 2024; Dahan 2026a Thm 2.6) | Proved here | Reviewed | ours vs full divisor search, $p<10^5$ | Lemma 0 |
| Lemma 2 | success ⇒ $x$ has a prime $q$ with $(q/m)=-1$ | **Rediscovered** (Dahan 2026a Thms 4.7–4.8; Jiang 2026 v1, withdrawn; Yamamoto 1965, Type II half) | Proved here | Reviewed | asserted at every shift tried, $p<10^8$ | Lemma 1 |
| Lemma 3 | subgroup obstruction; equals Lemma 2 for prime-power $m$ | **Rediscovered** (Dahan 2026a Prop 4.9; Dahan 2026b Thm 2.9(a); Jiang v1 Prop 7.3) | Proved here | Reviewed | failure types, shifts 1–12, $p<3\cdot10^6$ (ours and referee) | Lemma 1 |
| Type II reformulation | $t\mid x^2$, $t\equiv-x$ ⇔ coprime $u,w\mid x$, $m\mid u+w$ | **Known** (Elsholtz–Tao §2) | Proved here | Reviewed | referee, all $(p,s)$, $p<3\cdot10^6$, $s\le12$ | — |
| Theorem 1 | shift 1 works ⇔ $(p+7)/4$ has a prime $\equiv3,5,6\ (7)$ | **Rediscovered** (Dahan 2026b Thm 2.9(b),(c), all $p\equiv1\ (24)$) | Proved here | Reviewed | ours $<10^8$; referee $<5\cdot10^8$ | Lemmas 1, 2 |
| Theorem 2 | shift 3 works ⇔ $(p+15)/4$ has a prime $q$ with $(q/15)=-1$ | **Apparently original** | Proved here | Reviewed (one step expanded) | ours $<10^8$; referee $<5\cdot10^8$ | Lemmas 0, 1, 2 |
| Corollary 1 | outside Mordell's six classes, some shift $\le3$ works | Rediscovered in part (mod-7 half: Dahan 2026b Thm 2.9(c)) | Proved here | Reviewed | ours and referee $<10^8$ | Theorems 1, 2 |
| Theorem 3 | $3\mid x=(p+11)/4$; shift 2 fails ⇔ (a) all prime factors of $x$ are squares mod 11, or (b) $x=3uw$ (explicit) | **Apparently original** (Dahan 2026b Thm 9.9 has sufficient conditions only) | Proved here | Reviewed | ours $<10^8$ (+ divisor search $<10^6$); referee $<10^8$ (divisor search), $<10^4$ (loop over $y$) | Lemmas 0, 1, 2; Cauchy–Davenport |
| Corollary 2 | min shift $>3$ ⇒ Mordell class and $p\equiv1,2,3,4,5,6,9\ (11)$ | **Rediscovered** (Ionascu–Wilson 2011 Thm 2.1) | Proved here | Reviewed (proof fixed) | referee: all 11250 primes $<10^8$ with min shift $>3$ | Corollary 1, Theorem 3 |
| Theorem 4.1 | $R(X)\le CX/(\log X)^{3/2}$ | **Rediscovered** (Dahan 2026a Prop 4.14) | Proved here | Reviewed | ratio 0.237→0.229, $10^5$–$10^8$ | upper-bound sieve |
| Theorem 4.2 | $N_{\{1\}}(X)\le CX/(\log X)^{2}$ | Apparently original (but a direct application of a standard sieve) | Proved here | Reviewed (hypotheses written out after review) | ratio 0.174–0.189 | Theorem 1, sieve |
| Theorem 4.3 | $N_{\{1,3\}}(X)\le CX/(\log X)^{5/2}$ | Apparently original (same caveat) | Proved here | Reviewed | ratio 0.405–0.430 | Theorems 1, 2, sieve |
| Theorem 5 | safe prime $m$, nonresidue factor, $\Omega_m(x)\ge(m-1)/2$ ⇒ success | **Apparently original** | Proved here | Reviewed | ours $<3\cdot10^7$, referee $<10^8$; **hypothesis met only for $m=7,11,23$** | Lemma 1; Cauchy–Davenport |
| Theorem 5, sharpness | fails for non-safe $m=31$: $p=11730913$, $22740961$ | Apparently original | (explicit examples) | Reviewed (referee recomputed) | 11 such failures $<10^8$ (referee) | — |
| Kneser shift criterion | subgroup inequalities for the Jacobi-kernel product set imply shift success for any $m=4s+3<p$ | **Undetermined** (related Kneser quotient criterion for intersected blind sets in Dahan 2026b, Thm 2.10; exact relation unestablished) | Proved here | Reviewed ([review_kneser_shift.md](../review/review_kneser_shift.md)) | independent implementation: $p<10^6$, $s\le20$; 85,765 nonresidue-factor cases, 13,581 test passes, 3,296 safe-prime-threshold cases | Lemma 1; Kneser's addition theorem |
| Theorem 6(a) | $L_S(X)\ll_SX/(\log X)^{3/2+\lvert S\rvert/2}$, any finite $S$ | **Rediscovered in substance** (Dahan 2026a Thm 4.3, the same mechanism without the residual condition) | Proved here | **Unreviewed** | $L_S$ counts, 10 sets, $<10^8$ | Lemma 2, sieve |
| Theorem 6(b) | $N_S(X)\ll_SX/(\log X)^{3/2+\lvert S\rvert/2}$ for tame $S$ | **Apparently original** | Proved here | **Unreviewed** | fitted exponents within ±0.3, 10 sets, $<10^8$ | Theorems 2, 5; sieve |
| Residual ⇔ form | residual ⇔ $p=4(U^2+UV+V^2)-3$, $\gcd(U,V)=1$ | Undetermined (elementary; probably implicit in Dahan's use of FHRSS) | Proved here | **Unreviewed** | ours $<10^7$ (35750 = 35750) | theory of $x^2+xy+y^2$ |
| Corollary 3 | $R(X)\asymp X/(\log X)^{3/2}$; $N_{\{1\}}/R=O((\log X)^{-1/2})$; $N_{\{1,3\}}/R=O((\log X)^{-1})$ | Undetermined | **Conditional** on FHRSS 2025 Prop. 3.8 (preprint; parameter and local conditions checked) and **Provisional** (its proof not independently audited) | **Unreviewed** | consistent with the shift-1 failure share falling from 21.6% to 18.7% | Theorems 4.1–4.3, Residual ⇔ form, FHRSS Prop. 3.8 |
| Conjecture A | $N_S(X)\asymp_SX/(\log X)^{3/2+\lvert S\rvert/2}$ | — | Heuristic | — | consistent with the table, $<10^8$ | — |
| Records | min shift 1, 2, 5, 7, 14, 26 at 73, …, 8803369 | **Known** (OEIS A400619, Witteveen) | — | — | two independent searches $<10^8$ | — |
| Unbounded min shift | — | — | Heuristic (would follow from Conjecture A) | — | records grow slowly | — |

## Changes to this ledger

- 2026-12-13: created. It replaces the single "status" column in [status.md](status.md), which mixed priority with review.
