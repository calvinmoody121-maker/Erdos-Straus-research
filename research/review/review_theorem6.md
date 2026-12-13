# Referee report: Theorem 6 (joint failures of several shifts)

**Date:** 2026-12-13  
**Object of review:** the current text of [`../erdos_straus.md`](../erdos_straus.md), section "A general law for several shifts". This covers the notation ($N_S$, $L_S$, tame shifts), Theorem 6(a) and (b) and its proof, the "Prior work and review" paragraph, the paragraphs that follow (the "answer", the computation table, the correlation paragraph), and the $32/11$ specialization in "Prime-weighted correlation behind the pair bound". I re-read the section as it stands on this date; another session edited it after the review was first requested.  
**Inputs taken as reviewed:** Lemma 2, Theorem 2 ([review_theorems_1_2.md](review_theorems_1_2.md)), Theorems 3–5 and the sieve of Theorem 4 ([review_theorem3_lemma3_theorem4.md](review_theorem3_lemma3_theorem4.md)).  
**Reviewer's program:** [`check_theorem6_independent.py`](check_theorem6_independent.py). It is standalone, with no imports from the repository and no SymPy. It reads the repository's *data* file `data/erdos_joint_failures_1e8.json` as JSON only, in order to compare counts. Its output is [`data/check_theorem6_independent_1e8.json`](data/check_theorem6_independent_1e8.json).

## Status of the earlier "Reviewed" label

The claims ledger marks Theorem 6(a) and 6(b) **Reviewed** ("independent referee; …"). The note's "Prior work and review" paragraph says that Theorem 6 "was independently reconstructed and checked". **I found no written record of such a review**, either in `research/review/` or in the worklog: Entry 27 records only that Theorem 6 was written. So the label was premature when it was set. This report is the first written review.

My assessment of the mathematics:

- **Part (b)** is correct. The proof needs only expository fixes.
- **Part (a)** is correct for shifts $s\ge1$. **As literally stated it is not.** The note's "shifts" include $s=0$, and for $S=\{0\}$ the statement would assert $R(X)\ll X/(\log X)^2$, which contradicts Corollary 3's lower bound (fix F1).

I support the status **Reviewed** for both parts once fixes F1–F5 below are applied. Until F1 is applied, part (a) should be listed as "Reviewed — statement correction pending ($s\ge1$)".

---

## 1. Definitions

| Item | Check | Result |
|---|---|---|
| $N_S(X)$ | residual $p\le X$ with, for every $s\in S$, $m_s<p$ and shift $s$ fails | well defined; the requirement $m_s<p$ keeps Lemmas 0–1 and Theorems 2, 5 applicable |
| $L_S(X)$ | residual $p\le X$ such that every prime $q\mid(p+m_s)/4$ has $\left(\frac q{m_s}\right)=1$, for all $s\in S$ | well defined |
| "$L_S(X)\le N_S(X)$" | Lemma 2 makes an all-$(+1)$ $x_s$ fail **only when $m_s<p$**, and $N_S$ requires $m_s<p$ while $L_S$ does not | **false in general by finitely many terms.** Example: $S=\{18\}$ ($m=75$), $p=73$, $x=37$, $\left(\frac{37}{75}\right)=+1$. So $L_{\{18\}}(73)=1>N_{\{18\}}(73)=0$ (checked by the program). See fix F2. True for every set in the note's table, since there $m_s\le47<73$ |
| Tame shifts | $s=3$, or $m_s=4s+3$ a safe prime | the list $1,2,3,5,11,14,20,26,41,44$ is correct, and the next is $56$ ($m=227$). $s=0$ is not tame, since $3=2\cdot1+1$ and $1$ is not prime |

## 2. The dichotomy (A)/(B)

Fix a residual prime $p>z>L=4\max m_s$, so that $m_s<p$ for all $s\in S$. By Lemma 0, $\gcd(x_s,m_s)=1$, so every prime factor of $x_s$ has symbol $\pm1$. Then:

- **$s=3$.** Theorem 2 says shift 3 fails iff no prime factor has $\left(\frac q{15}\right)=-1$, i.e. iff (A). Correct.
- **$m_s$ safe.** The contrapositive of Theorem 5 says that if shift $s$ fails, then either $x_s$ has no nonresidue prime factor, which is (A), or $\Omega_{m_s}(x_s)<r_s$, which is (B). Theorem 5's hypotheses all hold: $p$ residual, $s\ge1$, $m_s<p$ safe. The "nonresidue factor" hypothesis is exactly the case split.
- **$s=2$.** Theorem 3 already gives the dichotomy without Theorem 5: (b) has $\Omega_{11}(x_2)\le3<5$.

Computation: for every residual $p<10^7$ and every tame $s\in\{1,2,3,5,11,14,20,26\}$ with $m_s<p$, all 116900 failures satisfy (A) or (B).

## 3. Residue distinctness and the exceptional sets

- **Distinctness.** The residues $0$, $-3$ and $-m_s$ have pairwise differences $3$, $m_s$, $m_s-3=4s$ and $4|s-t|$. All are nonzero **provided $s\ge1$** and smaller than $L<\ell$. So the residues are distinct for $\ell>L$. For $s=0$, $-m_0=-3$ collides with the residual residue (see F1). The program checked distinctness for all ten sets and all primes $L<\ell<10^5$.
- **$E_s$ has fewer than $r_s$ elements.** Its elements are distinct primes $\ell\not\equiv\pm1\pmod{m_s}$ dividing $x_s$ (and $\ell\nmid m_s$ since $\ell>L$). Each one counts in $\Omega_{m_s}(x_s)<r_s$. Correct.
- **The $E_s$ are disjoint.** If $\ell\mid p+m_s$ and $\ell\mid p+m_t$, then $\ell\mid4(s-t)$, which is impossible for $\ell>L$. Correct.
- **$p$ avoids $\Omega_\tau(\ell)$ for $\ell\nmid d_E$.** The residue $0$ is avoided since $p>z\ge\ell$; $-3$ by residuality; $-m_s$ for $s\notin B_\tau$ by (A); and $-m_s$ for $s\in B_\tau$ because $\ell\notin E_s$. Correct.
- **Computation**, for $p<10^7$, $\ell\le1000$, the ten sets, and $\tau$ chosen by the actual factorization: 8198188 checks of $(p,S,\ell)$ found no avoidance failure outside $\bigcup E_s$. The largest $|E_s|$ seen was 2, below every $r_s$, and no two $E_s$ overlapped.

## 4. The sieve on $\mathcal A_E=\{n\le X:n\equiv c_E\ (\mathrm{mod}\ d_E)\}$

| Hypothesis | Check | Result |
|---|---|---|
| Local root count $\nu_\tau(\ell)=\lvert\Omega_\tau(\ell)\rvert$ | $1+[\ell\equiv2\ (3)]+\sum_{s\notin B}[\chi_s(\ell)=-1]+\sum_{s\in B}[\ell\not\equiv\pm1\ (m_s)]\le2+\lvert S\rvert$ | OK |
| $\nu_\tau(\ell)<\ell/2$ for $\ell>L$ | $L=4\max m_s\ge16\max s+12>2(2+\lvert S\rvert)$ for $S\subseteq\mathbb Z_{\ge1}$ | OK; checked for $\ell<10^5$ |
| Small primes $\ell\le L$ | not sieved at all; dropping conditions only enlarges an upper bound, and small primes affect only the constant | OK; no local-density hypothesis is needed at small primes |
| Remainders | $\mathcal A_E$ is an arithmetic progression. For squarefree $e$ coprime to $d_E$, the count in $\omega(e)$ classes is $X\omega(e)/(d_Ee)+R_e$ with $\lvert R_e\rvert\le\omega(e)$ (CRT) | OK |
| Uniformity in $d_E\le z^K$ | the sieve constants depend only on $\kappa$ and the $(\Omega_1)/(\Omega_2)$ constants, which do not depend on $E$. Removing the primes dividing $d_E$ only lowers the $(\Omega_2)$ sum | OK |
| Level and choice of $\delta$ | per $E$, Selberg's sieve with level $z^2$ has remainder $\ll z^2(\log z)^{O(1)}$ | OK, but the text compares this only with a single $E$'s main term. The remainders must be **summed over $E$**: there are at most $(\pi(z)+1)^K\le z^K$ choices, giving $\ll z^{K+2}(\log z)^{O(1)}\le X^{1/2}$ when $\delta(K+3)\le1/2$. The conclusion stands (fix F4) |
| Local correction $\prod_{\ell\mid d_E}(1-\nu/\ell)^{-1}\le2^K$ | at most $\sum(r_s-1)<K$ primes, each factor $<2$ since $\nu<\ell/2$ | OK |
| Which sieve | the text says "the upper-bound sieve (Theorem 4)". Theorem 4 is not a sieve lemma, and its proof says "we have not matched this to a specific theorem number" | **expository gap**: state the sieve lemma used (fix F3). The condition $\delta(K+3)\le1/2$ fits Selberg's $\Lambda^2$ sieve (level $z^2$). With Brun's sieve in the form $\lvert R_d\rvert\le\omega(d)$ (H–R Ch. 2), even less is needed |
| $K$ | written "$K=\sum_sr_s$" | should be $K=\sum_{s\in B_\tau}r_s$ ($r_3$ is undefined), with $\delta$ fixed from $K_S=\sum_{s\in S,\,m_s\text{ safe}}r_s$ so that it does not depend on $\tau$ (fix F5) |
| Small $X$ | if $z=X^\delta\le L$ the sieve range is empty | the bound is then trivial with an $S$-dependent constant; worth one sentence (F5) |

## 5. The dimension $\kappa_\tau$

- **$\chi_s$ is nonprincipal and real for every $s\ge1$.** $m_s\equiv3\pmod4$ is not a square, so some prime divides $m_s$ to an odd power. Hence $\chi_s$ is $-1$ on exactly half of the reduced classes. This includes composite $m$ such as $15$ and $27$; for $27$, $\chi=(\cdot/3)$ has conductor 3. The program checked this for all $s\le300$.
- **(B) density.** For safe $m_s$, the share of classes $\not\equiv\pm1$ is $1-2/(m_s-1)$. Correct.
- **Additivity.** $\kappa_\tau$ is the average of $\nu_\tau(\ell)$, which is additive regardless of any dependence between the characters, because the residues are distinct. Correct.
- **Empirical check.** For every assignment $\tau$ of every tested tame set, the mean of $\nu_\tau(\ell)$ over primes $L<\ell<10^7$ agrees with the formula to within $10^{-3}$. Examples: $\{1,2,3,5,11\}$ with $\tau=$ABABB has formula $5.16561$ and empirical mean $5.16605$; with $\tau=$AAAAA, $4.0$ and $4.00067$.
- **Mertens in APs** to the fixed modulus $3\prod m_s$ gives $\prod_{L<\ell\le z}(1-\nu_\tau/\ell)\asymp_S(\log X)^{-\kappa_\tau}$. Only the upper bound is used.

## 6. The sum over $E$ and absorption

$\sum_E1/d_E\le\prod_{s\in B_\tau}\sum_{k<r_s}\bigl(\sum_{\ell\le z}1/\ell\bigr)^k\ll_S(\log\log X)^{K}$. Correct; the exponent is even $\sum(r_s-1)$.

If $B_\tau\ne\varnothing$, each $s\in B_\tau$ adds $1-2/(m_s-1)-\tfrac12\ge\tfrac16$, with equality at $m=7$. The extra factor $(\log X)^{-1/6}$ absorbs $(\log\log X)^K$. Correct. The resulting bound for that $\tau$ is $\ll X(\log X)^{-3/2-|S|/2}$; it is not $X(\log X)^{-3/2-|S|/2-1/6}$ when some $m_s=7$.

## 7. Part (a) for arbitrary $S$ (not necessarily tame)

The proof needs only the all-(A) assignment: distinct residues (needs $s\ge1$), nonprincipal $\chi_s$ (true for all $s$), and the sieve. Tameness is not used. Correct for every finite $S\subseteq\mathbb Z_{\ge1}$.

**Why $s\ge1$ is needed.** For $s=0$, $m_0=3$ and $\chi_0=(\cdot/3)$, so "every prime factor of $(p+3)/4$ has $\chi_0=+1$" is exactly residuality. Then $L_{\{0\}}=N_{\{0\}}=R(X)$, and (a) would claim $R(X)\ll X/(\log X)^2$. That contradicts $R(X)\gg X/(\log X)^{3/2}$ (Corollary 3, conditional on FHRSS Prop. 3.8). The data agree: $R(X)/(X/(\log X)^2)=0.80,\,0.87,\,0.93,\,0.98$ at $10^5,\dots,10^8$, still rising. The proof's own distinctness step ("$4s$ nonzero") silently assumes $s\ge1$, and the note's earlier sections call $s=0$ a shift.

## 8. Empty $S$, finitely many small $p$, effectivity

- **$S=\varnothing$.** $L_\varnothing=N_\varnothing=R(X)$, and Theorem 4.1 gives the bound. Correct.
- **Small $p$.** $N_S$ excludes $p\le\max m_s$ by definition. In $L_S$ they are finitely many and absorbed. All $p\le z$ are counted trivially. Correct.
- **Effectivity.** Correct, for three reasons. Selberg's and Brun's upper-bound constants are explicit in $\kappa$ and the $(\Omega_1)/(\Omega_2)$ constants. Mertens' theorem in progressions to a *fixed* modulus is effective: Siegel's ineffectivity concerns only uniformity in the modulus, and for each fixed real $\chi$, $L(1,\chi)$ has an effective positive lower bound. Finally, $\delta$, $L$ and the cut-offs are explicit.

## 9. The $32/11$ specialization (prime-weighted section)

For $E_{\{1,5\}}$ in the nonresidue branch, shift 1 is (A) by Theorem 1, and shift 5 is (B) with $m=23$, $r=11$:

- $\kappa=1+\tfrac12+\tfrac12+(1-\tfrac2{22})=\tfrac{32}{11}$, and the program confirms this exactly with `Fraction`;
- the loss is $(\log\log)^{\le11}$;
- so $N_B\ll_\epsilon P/(\log P)^{32/11-\epsilon}$. Correct.

The coarser "$8/3$" equals $\tfrac52+\tfrac16$, and it is valid here because $32/11>8/3$ strictly. The derived range $0<\eta<\min(\delta,9/22)$ is consistent, since $32/11-5/2=9/22$.

## 10. Claims in the surrounding text

- **"$N_{\{1,2,3\}}(X)\ll X/(\log X)^3$."** Correct: $\{1,2,3\}$ is tame and $\tfrac32+\tfrac32=3$.
- **"a bound Theorem 4 could not give because of case (b) of Theorem 3. Theorem 5 is what removes that obstacle."** Imprecise. For $s=2$ the $\Omega$-budget comes from Theorem 3(b) itself, since $\Omega_{11}(x_2)\le3$. The new ingredient is the exceptional-set decomposition ($E$, $d_E$). Theorem 5 is needed for the other safe shifts (F6, optional).
- **"The shifts are correlated, but only by a constant … so the dependence sits in the constant, not in the exponent."** **Not justified as worded.** There are three reasons:
  - Theorem 6 is an upper bound. No lower bound is known for $|S|\ge1$, as Conjecture A's paragraph says, so the true exponent is unknown.
  - Three decades of $X$ cannot separate a constant from a slowly varying factor.
  - The ratios do drift for several sets. Share/product at $10^6,10^7,10^8$: $\{1,2\}$ $1.090,1.122,1.137$; $\{1,2,3,5\}$ $2.53,2.76,2.84$; $\{1,2,3,5,11\}$ $3.67,3.36,3.80$. (The repository JSON leaves the last one blank; I recomputed it with the single-shift-11 counts $1371,9855,72689$.)

  The sentence also conflicts with the note's own later caution, "These calculations do not establish the sieve exponent or a limiting correlation constant". See fix F7.
- **"Fitted exponents follow $\tfrac32+\tfrac{|S|}2$ to within about 0.3."** True for the ten tabulated sets; I recomputed all ten fits: $2.09, 2.19, 2.05, 2.14, 2.57, 2.54, 2.59, 2.99, 3.38, 4.30$. But this is not general evidence of sharpness. For non-tame sets, where only part (a) applies, the same fit gives:
  - $L_{\{1,4,7\}}$: $2.40$ ($10^6\to10^8$) and $2.39$ ($10^7\to10^8$), against the bound exponent $3$;
  - $L_{\{4,6,7,10\}}$: $2.68$ and $2.62$, against $3.5$. The normalized ratio rises from $0.41$ to $0.60$.

  This does not contradict Theorem 6(a): it is a rigorous upper bound with an unspecified constant, and the constant is large because $z=X^\delta$ with small $\delta$. It does show that finite-range fits can sit $0.6$–$0.9$ away from the sieve exponent. Suggest adding one sentence (F7).

## 11. Computational check

```sh
python3 -B research/review/check_theorem6_independent.py --limit 100000000 --mech-limit 10000000 \
    --ell-max 1000 --json research/review/data/check_theorem6_independent_1e8.json
```

The run took 52.6 s on one thread (Apple Silicon, Python 3.14, NumPy 2.3.4), with peak memory of about 0.49 GB, and exited with status 0. Shift success is decided by enumerating every divisor $d$ of $D^2$ and testing both congruences mod $m_s$, without Lemma 0 or Lemma 1; every solution found is verified with `Fraction`. $L_S$ uses an independent Jacobi-symbol routine.

**Exact comparison with `data/erdos_joint_failures_1e8.json`.** All 4 rows ($10^5$ to $10^8$) were compared: residual counts and $(N_S,L_S)$ for the 10 sets, 84 numbers in all. There were **0 mismatches**.

| $S$ | $N_S$ at $10^6/10^7/10^8$ | $L_S$ at $10^6/10^7/10^8$ | normalized $N_S$ | fit $10^6\to10^8$ |
|---|---|---|---|---:|
| $\{1\}$ | 989 / 7144 / 54226 | 989 / 7144 / 54226 | 0.189, 0.186, 0.184 | 2.09 |
| $\{2\}$ | 1664 / 11962 / 88571 | 1411 / 10214 / 76220 | 0.318, 0.311, 0.301 | 2.19 |
| $\{3\}$ | 1576 / 11601 / 87425 | 1576 / 11601 / 87425 | 0.301, 0.301, 0.297 | 2.05 |
| $\{5\}$ | 1398 / 10087 / 75443 | 1334 / 9653 / 72557 | 0.267, 0.262, 0.256 | 2.14 |
| $\{1,2\}$ | 395 / 2681 / 18868 | 347 / 2366 / 16813 | 0.280, 0.280, 0.275 | 2.57 |
| $\{1,3\}$ | 605 / 4122 / 29171 | 605 / 4122 / 29171 | 0.429, 0.430, 0.425 | 2.54 |
| $\{2,3\}$ | 587 / 4022 / 27841 | 516 / 3547 / 24778 | 0.416, 0.420, 0.406 | 2.59 |
| $\{1,2,3\}$ | 266 / 1732 / 11250 | 227 / 1513 / 10005 | 0.701, 0.725, 0.703 | 2.99 |
| $\{1,2,3,5\}$ | 98 / 605 / 3709 | 78 / 498 / 3131 | 0.961, 1.017, 0.995 | 3.38 |
| $\{1,2,3,5,11\}$ | 43 / 203 / 1247 | 28 / 137 / 896 | 1.567, 1.370, 1.436 | 4.30 |

The residual-prime counts are 606, 4540, 35750 and 289372. The note's table matches in every entry, and so do the correlation ratios it quotes ($1.04$, $1.78$, $2.24$ at $10^8$).

**Other checks**, all passing:

- Lemma-2 flag implies direct failure: 0 violations, for $p<10^8$ and $s\in\{1,2,3,5,11\}$.
- The dichotomy: 116900 failures checked, 0 violations.
- Avoidance and $E_s$ structure: 8198188 checks of $(p,S,\ell)$, 0 violations; largest $|E_s|=2$; no overlaps.
- Residue distinctness and $\nu<\ell/2$ for $\ell<10^5$.
- The Jacobi half-class property for $s\le300$.
- The $\kappa_\tau$ formula against empirical means, for all 43 assignments of the tested sets.
- The tame list, and the $S=\{18\}$, $p=73$ example.

These checks test finite instances only. They are not a substitute for the proof audit above.

## 12. Required and optional fixes (exact wording)

**F1 (required, statement of (a)).** Replace "**(a)** For every finite set $S$ of shifts" with:

> **(a)** For every finite set $S$ of shifts $s\ge1$, $L_S(X)\ll_S X/(\log X)^{3/2+|S|/2}$.

and add after the theorem:

> The restriction $s\ge1$ is needed in (a): for $s=0$, $m_0=3$ and the condition defining $L_{\{0\}}$ is residuality itself, so $L_{\{0\}}(X)=R(X)$. Part (b) is unaffected, since $s=0$ is not tame.

**F2 (required, notation).** Replace "So $L_S(X)\le N_S(X)$." with:

> If $m_s<p$ for every $s\in S$, such a $p$ fails every shift in $S$ by Lemma 2. So $L_S(X)\le N_S(X)+O_S(1)$, the $O_S(1)$ counting residual $p\le\max_{s\in S}m_s$.

**F3 (required, sieve citation).** Replace "Apply the upper-bound sieve (Theorem 4) to" with "Apply the following upper-bound sieve to". Insert, before the proof of Theorem 6 (or after Theorem 4), this lemma:

> **Sieve lemma (Selberg's upper bound).** Let $\mathcal A$ be a finite set of integers and $\mathcal P$ a finite set of primes. For $\ell\in\mathcal P$ let $\Omega(\ell)$ be a set of residues with $|\Omega(\ell)|\le\ell/2$, and suppose that $\sum_{\ell\in\mathcal P,\,w\le\ell<z}|\Omega(\ell)|\log\ell/\ell\le\kappa\log(z/w)+A$ for $2\le w\le z$. For squarefree $e$ composed of primes of $\mathcal P$, suppose the number of $n\in\mathcal A$ lying in $\Omega(\ell)$ modulo every $\ell\mid e$ is $Y\omega(e)/e+R_e$, where $\omega(e)=\prod_{\ell\mid e}|\Omega(\ell)|$. Then the number of $n\in\mathcal A$ avoiding $\Omega(\ell)$ modulo every $\ell\in\mathcal P$, $\ell\le z$, is at most
> $$C(\kappa,A)\,Y\prod_{\ell\in\mathcal P,\ \ell\le z}\Bigl(1-\frac{|\Omega(\ell)|}{\ell}\Bigr)+\sum_{e<z^2,\ e\mid P(z)}3^{\nu(e)}|R_e|,$$
> with $C(\kappa,A)$ effective. (Selberg's $\Lambda^2$ sieve together with the standard lower bound for $G(z)$; see Halberstam and Richert, Chs. 3–4. The theorem numbers should be checked against the book.)

I could not consult Halberstam–Richert, so the chapter and theorem numbers must be confirmed. The mathematical content is standard.

**F4 (required, remainders summed over $E$).** Replace "The remainder terms total $\ll z^2(\log z)^{O(1)}$, and the main term is at least $X/z^{K}$. So with $\delta(K+3)\le1/2$, the remainders are negligible, and the sieve gives" with:

> For each $E$ the remainder terms total $\ll z^2(\log z)^{O(1)}$. There are at most $(\pi(z)+1)^{K}\le z^{K}$ choices of $E$, so over all $E$ the remainders contribute $\ll z^{K+2}(\log z)^{O(1)}\le X^{1/2}$ once $\delta(K+3)\le1/2$, which is negligible. For each $E$ the main term gives

**F5 (required, notation).**
- Replace "where $K=\sum_sr_s$" with "where $K=\sum_{s\in B_\tau}r_s$".
- After "let $z=X^\delta$ with $\delta=\delta(S)>0$ small, fixed below", add: "we take $\delta=1/(2K_S+6)$ with $K_S=\sum_{s\in S,\ m_s\text{ safe}}r_s$, so that $\delta(K+3)\le1/2$ for every $\tau$; for $X\le L^{1/\delta}$ the bound is trivial."
- Define $N_\tau(X)$ explicitly: "$N_\tau(X)$ counts residual $z<p\le X$ such that each $s\in S$ satisfies the alternative assigned by $\tau$."

**F6 (optional).** Replace "a bound Theorem 4 could not give because of case (b) of Theorem 3. Theorem 5 is what removes that obstacle." with:

> Theorem 4's sieve did not treat the exceptional case (b) of Theorem 3. The exceptional-set decomposition above does: for shift 2 the $\Omega$-budget comes from Theorem 3(b) itself ($\Omega_{11}(x_2)\le3$), and Theorem 5 supplies it for the other safe-prime shifts.

**F7 (required, correlation paragraph).** Replace the paragraph headed "The shifts are correlated, but only by a constant." with:

> **Correlations, computed only.** The share of residual primes failing all of $S$, divided by the product of the single-shift shares, is $1.04$ for $\{2,3\}$, $1.78$ for $\{1,3\}$ and $2.24$ for $\{1,2,3\}$ at $10^8$. For these sets it changes little between $10^7$ and $10^8$. For others it still drifts: $1.090, 1.122, 1.137$ for $\{1,2\}$, and $2.53, 2.76, 2.84$ for $\{1,2,3,5\}$, at $10^6, 10^7, 10^8$. This is consistent with Conjecture A, under which the dependence affects only the constant. But Theorem 6 is an upper bound, and three decades of $X$ cannot separate a constant from a slowly varying factor. Finite-range exponent fits can also sit well below the sieve exponent: for $L_{\{1,4,7\}}$ and $L_{\{4,6,7,10\}}$ they are $2.39$ and $2.62$ from $10^7$ to $10^8$, against $3$ and $3.5$.

## 13. Verdicts

| Part | Verdict |
|---|---|
| **Theorem 6(a)** | **CORRECT WITH FIXES.** **F1** (restrict to shifts $s\ge1$; as literally stated, with $s=0$ allowed, the claim fails for $S=\{0\}$ under Corollary 3); **F2** ($L_S\le N_S$ only up to $O_S(1)$); **F3** (state the sieve lemma); **F5** (notation and small $X$). The proof is otherwise complete, and the constants are effective. |
| **Theorem 6(b)** | **CORRECT WITH FIXES.** **F3** (sieve lemma); **F4** (sum the remainders over the $\le z^K$ choices of $E$; the stated $\delta(K+3)\le1/2$ suffices); **F5** ($K=\sum_{s\in B_\tau}r_s$, $\delta$ uniform in $\tau$, definition of $N_\tau$). The dichotomy, distinctness, disjointness of the $E_s$, the $2^K$ correction, $\kappa_\tau$, the $(\log\log X)^K$ absorption, empty $S$ and effectivity are all correct. No gap. |
| $32/11$ specialization | **CORRECT.** |
| "$N_{\{1,2,3\}}(X)\ll X/(\log X)^3$" | **CORRECT.** |
| "dependence sits in the constant, not in the exponent" | **NOT JUSTIFIED as worded.** Replace with F7. |
| Ledger status "Reviewed" | **Premature when set** (no written record). It is supported by this report once F1–F5 are applied; part (a) should carry "statement correction pending ($s\ge1$)" until F1 is made. |
