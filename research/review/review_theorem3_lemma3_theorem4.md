# Referee report: Theorem 3, Lemma 3, Theorem 5, Theorem 4 and Corollary 2

**Date:** 2026-12-13  
**Object of review:** [`../erdos_straus.md`](../erdos_straus.md), sections "Theorem for shift 2", "The subgroup obstruction, and what fails at other shifts" (including the subsection "Safe-prime shifts: many prime factors suffice") and "Density: upper bounds from the sieve". Lemmas 0–2 and Theorems 1–2 were reviewed earlier ([`review_theorems_1_2.md`](review_theorems_1_2.md)).  
**Reviewer's programs**, written from scratch with no imports from the repository and no SymPy:

- [`check_shift2_density_independent.py`](check_shift2_density_independent.py) covers Theorem 3, Corollary 2, Lemma 3 and its table, the Type II reformulation, the sieve sets of Theorem 4, and the density table.
- [`check_theorem5_independent.py`](check_theorem5_independent.py) covers Theorem 5 and the $m=31$ examples.

## Verdicts

| Statement | Verdict |
|---|---|
| Theorem 3 (shift 2) | **Correct.** One optional clarification to the "in words" version of (b). |
| Corollary 2 | **Correct with a small fix.** The proof should also cite "residual $\Rightarrow p\not\equiv8\pmod{11}$", which is stated only inside the proof of Theorem 3. |
| Lemma 3 | **Correct.** |
| Type II reformulation | **Correct.** I did not check the attribution to Elsholtz–Tao §2. |
| Remark after Lemma 3 ("such as 15, 35, 39, or 51") | **Misleading; fix suggested.** For residual primes, Lemma 3 can never be stronger than Lemma 2 at $m=15,35,39$, only at $51$ among these. |
| Theorem 5 (safe primes) | **Correct.** The computational check is vacuous for $m\ge47$; fix suggested. |
| Theorem 4 (sieve bounds) | **Correct with fixes.** The densities, the Mertens step and the distinctness are right. The sieve citation should name the theorem and its hypotheses, and say how the problem is put in sieve form. |

No counterexample was found. Every number I recomputed matches the note exactly: 289372 residual primes; 88571 shift-2 failures, 76220 by (a) and 12351 by (b); the whole density table; the whole Lemma 3 table; the $m=31$ examples; and the maximal $\Omega_m$ values.

---

## 1. Theorem 3 (shift 2)

| Step | Check | Result |
|---|---|---|
| $x$ odd | $p\equiv1\pmod8\Rightarrow a$ odd $\Rightarrow x=a+2$ odd | OK |
| $3\mid x$ | $a\equiv p\equiv1\pmod3$ (as $4\equiv1$), so $x=a+2\equiv0\pmod3$ | OK; true for all 289372 primes |
| $m=11<p$ | $p\ge73$ | OK |
| $\tfrac14\equiv3$, Type I target $8$, $x\equiv3p$ | $4\cdot3=12\equiv1$, $-3\equiv8$ | OK |
| $2$ is a primitive root; index table | $2^k\bmod11$ for $k=0,\dots,9$: $1,2,4,8,5,10,9,7,3,6$. So ind$(1..10)=0,1,8,2,4,9,7,3,6,5$ | OK, matches |
| $\iota$ row | $k\mapsto(k\bmod2,k\bmod5)$ gives $(0,0),(1,1),(0,3),(0,2),(0,4),(1,4),(1,2),(1,3),(0,1),(1,0)$; this is an isomorphism $\mathbb Z/10\cong\mathbb Z/2\times\mathbb Z/5$ by CRT | OK, matches |
| First coordinate $0$ exactly on $H=\{1,3,4,5,9\}$ | even index means square | OK |
| $3$ generates $H$ | $3^0,\dots,3^4\equiv1,3,9,5,4$ | OK |
| Case 1 ($9\mid x$) | $81\mid x^2$; $q_0\ne3$, so $q_0\cdot3^j\mid x^2$ for $j\le4$; $q_0H$ is the set of nonresidues, which contains $8$ (index $3$, odd) | OK |
| Case 2 | Second coordinates of $\iota(3^j)$: $0,3,6\equiv1$. For a residue $r\ne1$ the first coordinate is $0$, so $c\ne0$, and $\{0,c,2c\}$ has 3 elements. Cauchy–Davenport in $\mathbb Z/5$ gives $\ge5$. Divisibility: $q_0\cdot9r^2\mid x^2$ because $q_0,3,r$ are distinct primes dividing $x$ | OK; the sumset was also checked by enumeration for all $c\ne0$ |
| Case 3 | $9\cdot7=63\equiv8$; $8$; $3\cdot10=30\equiv8$; $9q\mid x^2$ | OK |
| Remaining case | $3\,\|\,x$. Other primes are not $\equiv3,4,5,9$ (case 2), not $\equiv7,8,10$ (case 3), and not $0$ (Lemma 0), so they are $\equiv1,2,6$. $\iota(2)=(1,1)$, $\iota(6)=(1,4)=(1,-1)$ | OK |
| All triples $(j,E_P,E_M)$ attained | The exponents can be raised one at a time, independently across disjoint sets of primes | OK |
| $\iota(t)=(E_P+E_M,\;3j+E_P-E_M)$ | $\iota(3)=(0,3)$, and the primes $\equiv1$ contribute $(0,0)$ | OK |
| Type I parity | $S=E_P-E_M\equiv E_P+E_M\pmod2$ | OK |
| $S$ fills $[-2M,2P]$ | difference of two independent integer intervals starting at $0$ | OK |
| $3-3j\bmod5$ | $j=0,1,2$: $3,0,2$ | OK |
| Odd $S\equiv0,2,3\pmod5$ | $1\equiv1$ and $-1\equiv4$ fail; $3$ and $-3\equiv2$ work. The interval contains $0$, so it contains an admissible odd $S$ iff it contains $3$ or $-3$, iff $P\ge2$ or $M\ge2$ | OK |
| Type II | $\iota(-1)=\iota(10)=(1,0)$; $\iota(x)=(P+M,3+P-M)$. After $F_P=E_P-P$ and $F_M=E_M-M$, the conditions are $F_P+F_M$ odd and $3j+F_P-F_M\equiv3$. $T=F_P-F_M$ fills $[-(P+M),P+M]$. Success iff $P+M\ge3$, which implies $\max(P,M)\ge2$ | OK |
| Failure in the last case iff $P,M\le1$ (with $P+M\ge1$) | this is exactly formal (b) | OK |
| Converse | (b) $\Rightarrow$ $q_0$ exists (so not (a)), cases 1–3 are excluded, and $P,M\le1$ | OK |
| $p\not\equiv8\pmod{11}$ | $p\equiv8\Rightarrow11\mid p+3\Rightarrow11\mid a$ (as $\gcd(11,4)=1$), and $11\equiv2\pmod3$ | OK; none among the 289372 |
| $p\equiv7,10$ | both are nonresidues (index $7$ and $5$). $\left(\frac x{11}\right)=\left(\frac3{11}\right)\left(\frac p{11}\right)=\left(\frac p{11}\right)$ since $3\in H$. In (b), $x\equiv3u$, so $p\equiv u\in\{2,6,1\}$ | OK; no failure at $p\equiv7,10$ |

**Optional clarification.** The "in words" sentence after Theorem 3 omits "at least one prime factor is $\equiv2$ or $6$". Without that clause, the words version overlaps (a) when $P=M=0$. The iff statement is unaffected (I checked that the words reading gives the same answer for all 289372 primes), but the disjoint counts 76220 and 12351 use the formal (b). Suggested wording:

> In words, (b) says: $3$ divides $x$ exactly once, every other prime factor of $x$ is $\equiv1$, $2$, or $6\pmod{11}$, at least one is $\equiv2$ or $6$, and, counted with multiplicity, at most one is $\equiv2$ and at most one is $\equiv6$.

**Smallest examples.** These are confirmed as the smallest of each kind of $u$: $193$ ($u=q'=17$), $1201$ ($u=q=101$), and $19801$ ($u=qq'=13\cdot127$).

**Proof witnesses.** For each of the 200801 residual primes below $10^8$ where shift 2 succeeds, the program builds the divisor $t$ named by the proof, checks $t\mid x^2$ and $t\equiv8$, and verifies the solution with `Fraction`. The case counts are:

| Case | Count |
|---|---:|
| 1: $9\mid x$ | 70054 |
| 2: a residue prime $r\ne3$ | 89517 |
| 3: $q\equiv7$ / $8$ / $10$ | 21217 / 7759 / 9987 |
| last case, $P\ge2$ ($S=3$, $j=0$) | 1138 |
| last case, $M\ge2$ ($S=-3$, $j=2$) | 1129 |

## 2. Corollary 2

The proof is correct, but "the final claim of Theorem 3" (shift 2 succeeds for $p\equiv7,10$) does not exclude $p\equiv8$ or $p\equiv0\pmod{11}$ by itself. Suggested wording:

> *Proof.* If the minimal shift exceeds $3$, shifts $1$, $2$, and $3$ all fail. By the first corollary, $p$ lies in one of Mordell's six classes. By Theorem 3, $p\not\equiv7,10\pmod{11}$. As shown in its proof, a residual prime is never $\equiv8\pmod{11}$, and $p\ne11$. Hence $p\equiv1,2,3,4,5,6,9\pmod{11}$. $\square$

**Computation.** Below $10^8$, 11250 residual primes have minimal shift $>3$. All lie in Mordell's classes and in the allowed classes mod 11. The classes $2$ and $6$ do occur (537 and 505 primes), as they must, via (b).

## 3. Lemma 3, the Type II reformulation, and the table

**Lemma 3.** Correct. Its first claim implicitly uses Lemma 0: the residues of the prime factors of $x$ must be units for $G_x\subseteq(\mathbb Z/m)^*$ to make sense. Each step of the prime-power part checks out:

- $\ell^k\equiv3\pmod4$ forces $k$ odd, so the Jacobi symbol mod $\ell^k$ equals the Legendre symbol mod $\ell$.
- $(\mathbb Z/\ell^k)^*$ is cyclic for odd $\ell$.
- The kernel of the symbol has index 2.
- A subgroup not contained in that kernel has order $d$ with $v_2(d)=v_2(N)\ge1$, so $d$ is even, and the subgroup contains $-1$, the unique element of order 2.

**Type II reformulation.** Correct. One implicit step: "$u/w=t/x\equiv-1$" needs $w$ invertible mod $m$, which holds since $w\mid x$ and $\gcd(x,m)=1$ (Lemma 0). The converse does not need $\gcd(u,w)=1$. I checked the equivalence by brute force on 13272 pairs $(p,s)$, $p<2\cdot10^5$, $s\le12$: there were no mismatches. I did not check the attribution to Elsholtz–Tao §2.

**Remark after Lemma 3, which overstates.** "For composite $m$ that is not a prime power, such as $15$, $35$, $39$, or $51$, the group is not cyclic, and Lemma 3 can be strictly stronger than Lemma 2." For residual primes this cannot happen at $15$, $35$ or $39$. In each case $x$ has a forced prime factor $g$ whose residue generates the kernel of the Jacobi symbol (index 2):

| $m$ | $s$ | forced factor | why forced | order of $g$ | group order | $\left(\frac gm\right)$ |
|---:|---:|---|---|---:|---:|---:|
| 15 | 3 | $g=2$ | $x$ even | 4 | 8 | $+1$ |
| 35 | 8 | $g=3$ | $x=a+8\equiv0\pmod3$ | 12 | 24 | $+1$ |
| 39 | 9 | $g=2$ | $x$ even | 12 | 24 | $+1$ |

So $\langle g\rangle$ equals the kernel. Any prime factor with symbol $-1$ then makes $G_x$ the whole group, which contains $-x$. This is why the table's "Lemma 3 only" column is $0$ at $m=15,35,39$. Suggested wording:

> For composite $m$ that is not a prime power, the group is not cyclic and the argument above fails. At $m=15$, $35$ and $39$ Lemma 3 still adds nothing, because $x$ is always divisible by $2$, $3$ and $2$ respectively, and that prime generates the kernel of the Jacobi symbol. At $m=51$ no prime is forced, and Lemma 3 is strictly stronger.

**Table (shifts 1–12, residual $p<3\cdot10^6$).** I recomputed it independently. Success is decided by full divisor search on $D^2$, and the subgroup $G_x$ by closure. All 12 rows match exactly (12105 primes).

## 4. Theorem 5 (safe-prime shifts)

| Step | Check | Result |
|---|---|---|
| $(\mathbb Z/m)^*\cong\mathbb Z/2\times\mathbb Z/r$ | cyclic of order $2r$ with $r$ odd | OK |
| $\varepsilon_q=1$ iff nonresidue | index parity | OK |
| $c_q=0$ iff $q\equiv\pm1$ | index $\in\{0,r\}$ iff $q^2\equiv1$ | OK |
| Type I target has first coordinate 1 | $-1$ is a nonresidue ($m\equiv3\pmod4$) and $\tfrac14$ is a square | OK |
| Every listed $t$ has first coordinate 1 | $e_{q_0}$ odd plus even exponents on the other nonresidues; residues contribute 0 | OK |
| $t\mid x^2$ | every $e_q\le2v_q$ | OK |
| Length for $q_0$ | odd $e\in[1,2v-1]$: $v$ values, step $2c_{q_0}\ne0$ in $\mathbb Z/r$ (as $r$ odd) | OK |
| Length for other nonresidues | even $e\in[0,2v]$: $v+1$ values, step $2c_q\ne0$ | OK |
| Length for residues | $e\in[0,2v]$: $2v+1$ values, step $c_q$ | OK |
| Progressions longer than $r$ | then the set is all of $\mathbb Z/r$, so the bound $\min(r,\cdot)$ still holds | OK (implicit) |
| Cauchy–Davenport | needs $r$ prime, which is exactly the safe-prime hypothesis | OK |
| $\sum(\text{len}-1)\ge\Omega_m(x)-1$ | $q_0$ gives $v_{q_0}-1$, other nonresidues $v_q$, residues $2v_q\ge v_q$; primes $\equiv\pm1$ give 0 and are not counted in $\Omega_m$ | OK |
| Case $c_{q_0}=0$ | $q_0\equiv-1$ adds nothing to the sum and nothing to $\Omega_m$, so the sum is $\ge\Omega_m(x)$ | OK |
| Conclusion | second coordinates fill $\mathbb Z/r$, so some $t\equiv-\tfrac14$ (Type I by Lemma 1, needing $m<p$) | OK |

The proof is correct. Optional sharpening: residues count twice, so the proof actually needs only $1+[c_{q_0}\ne0](v_{q_0}-1)+\sum_{q\ne q_0\text{ nonres},\,q\not\equiv-1}v_q+2\sum_{q\text{ res},\,q\not\equiv1}v_q\ge r$.

My program checks the proof's mechanism directly. For every safe $m\le107$ and every $x$ with a nonresidue factor (any $\Omega_m$), it computes the exact residue set $R$ of the proof's restricted divisors. Below $10^8$ there were no violations of any of the following:

- $R$ lies in the nonresidue coset.
- $|R|\ge\min(r,1+\sum(\text{len}_q-1))$ with the stated lengths.
- $-\tfrac14\in R$ and direct search succeeds whenever the hypothesis holds.

**$m=31$ examples, confirmed from scratch** (trial division and full divisor search):

- $p=11730913$: prime, $\equiv1\pmod{24}$, $a=43\cdot241\cdot283$ (residual), $x=2^{14}\cdot179$, $179\equiv24$ (nonresidue), $\Omega_{31}=15=r$. Shift 7 fails.
- $p=22740961$: prime, $a=5685241$ prime (residual), $x=2^{14}\cdot347$, $347\equiv6$ (nonresidue), $\Omega_{31}=15$. Shift 7 fails.
- $2$ has order $5$ mod $31$.

Below $3\cdot10^7$ these are the only two failures of the statement at $m=31$. Below $10^8$ there are 11, the next being $43384801$ ($x=2^{15}\cdot331$). Among the other non-safe primes $m\in\{19,43,67,71,79,103\}$, the statement holds below $10^8$, but its hypothesis is met only once ($m=19$).

**Gap: the computational check is vacuous for $m\ge47$.** For $m\ge47$, $r\ge23$, so $\Omega_m(x)\ge r$ forces $x\ge2^{23}$, i.e. $p>3.3\cdot10^7$. In my runs the hypothesis of Theorem 5 holds this many times:

| $m$ | 7 | 11 | 23 | 47 | 59 | 83 | 107 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $p<3\cdot10^7$ | 61728 | 17002 | 921 | 0 | 0 | 0 | 0 |
| $p<10^8$ | 188343 | 55092 | 3166 | 0 | 0 | 0 | 0 |

So "no counterexample … for $m=7,11,23,47,59,83,107$" is true but tests nothing beyond $m=23$. Suggested wording:

> It finds no counterexample to Theorem 5. The hypothesis $\Omega_m(x)\ge r$ is met for $m=7$, $11$, $23$ (61728, 17002 and 921 times) but never for $m\ge47$ in this range, so for those $m$ the check is vacuous.

The claimed maxima of $\Omega_m(x)$ over failing $x$ with a nonresidue factor below $3\cdot10^7$ are confirmed: $3$ ($m=11$), $4$ ($m=23$) and $11$ ($m=107$). The Selberg–Delange paragraph is correctly labelled a heuristic. Its exponent $-1+2/(m-1)$ is the right one for "at most $r-1$ prime factors from a set of primes of relative density $1-2/(m-1)$".

## 5. Theorem 4 (sieve upper bounds)

| Step | Check | Result |
|---|---|---|
| Residues of $\Omega(\ell)$ distinct | the pairwise differences are $3,7,15,4,12,8$, and a prime $\ell>7$ divides none of them | OK; also checked for all $\ell<10^5$ |
| $p$ avoids $\Omega(\ell)$ | $p>z\ge\ell$ gives $p\not\equiv0$; $\ell$ odd, so $\ell\mid(p+3)/4\iff\ell\mid p+3$ (likewise for $p+7$, $p+15$); residuality, Theorem 1 and Theorem 2 do the rest ($p\ge73>15$) | OK; checked for all $\ell<\min(p,1000)$ on all 29171 primes below $10^8$ failing shifts 1 and 3 |
| Each extra condition covers half of the reduced classes | $\ell\equiv2$ mod 3: 1 of 2; $\left(\frac\ell7\right)=-1$: 3 of 6; $\left(\frac\ell{15}\right)=-1$: 4 of 8 | OK; empirical proportions among primes up to $10^7$: 0.5001, 0.5001, 0.5000 |
| Mertens in APs | $\sum_{\ell\le z,\ \ell\equiv a\,(q)}1/\ell=\frac1{\varphi(q)}\log\log z+O_q(1)$, so the sum is $(1+\tfrac12+\tfrac12+\tfrac12)\log\log z+O(1)$ | OK |
| Product | $\log\prod(1-\omega/\ell)=-\sum\omega/\ell+O(\sum16/\ell^2)$, so the product is $\asymp(\log z)^{-5/2}\asymp(\log X)^{-5/2}$ for $z=X^{1/10}$ | OK |
| Items 1, 2 | $\Omega(\ell)=\{0,-3\}$ gives $3/2$; adding $-7$ gives $2$ | OK |
| Primes $p\le z$ | at most $z=X^{1/10}$ of them | OK |
| Small $X$ (empty product when $z<11$) | absorbed into the constant | OK |

**Is the sieve citation legitimate?** Yes in substance, but it should be made precise, because the problem is not literally in the form "$d\mid a_n$" that Halberstam–Richert use. The set removed mod $\ell$ depends on $\ell$, for example $-3$ only when $\ell\equiv2\pmod3$. Three facts should be stated.

1. **Sieve form.** For squarefree $d$ composed of primes in $(7,z]$, let $\mathcal A_d=\{n\le X:\ n\bmod\ell\in\Omega(\ell)\ \forall\,\ell\mid d\}$. By CRT, $|\mathcal A_d|=X\omega(d)/d+R_d$ with $|R_d|\le\omega(d)=\prod_{\ell\mid d}|\Omega(\ell)|$. To use the "$d\mid a$" formalism of H–R literally, take $a_n=\prod_{\ell\le z,\ n\bmod\ell\in\Omega(\ell)}\ell$. Alternatively, cite a sieve stated for arbitrary residue sets: Selberg's sieve as in Friedlander–Iwaniec, *Opera de Cribro*, or the arithmetic large sieve (Montgomery), $\#\le(X+Q^2)/H$ with $Q=z$.
2. **Hypotheses**, in the H–R Ch. 2 names, as I recall them:
   - $(\Omega_1)$: $\omega(\ell)/\ell\le1-1/A_1$. This holds since $\omega(\ell)\le4<\ell$.
   - $(\Omega_2(\kappa))$: $\sum_{w\le\ell<z}\omega(\ell)\log\ell/\ell\le\kappa\log(z/w)+A_2$. This holds with $\kappa=4$, or $5/2$, by Mertens.
   - $(R)$: $|R_d|\le\omega(d)$.
   - $2\le z\le X$.

   Under these, Theorem 2.2 of H–R (Brun's sieve) gives $S\ll_{\kappa,A_1,A_2}X\,W(z)$. All constants here are absolute.
3. **The text's wording.** "Counts in residue classes have bounded error" is the remainder condition $(R)$. The dimension condition $(\Omega_2)$ is not mentioned and should be.

Suggested replacement for the first sentence of the sieve paragraph:

> For squarefree $d$ composed of primes in $(7,z]$, the number of $n\le X$ with $n\bmod\ell\in\Omega(\ell)$ for every $\ell\mid d$ is $X\omega(d)/d+R_d$ with $|R_d|\le\omega(d)$, where $\omega(d)=\prod_{\ell\mid d}|\Omega(\ell)|$, by the Chinese remainder theorem. Since $\omega(\ell)\le4<\ell$ and $\sum_{w\le\ell<z}\omega(\ell)\log\ell/\ell\le4\log(z/w)+O(1)$, the conditions $(\Omega_1)$, $(\Omega_2(\kappa))$ with $\kappa=4$, and $(R)$ of Halberstam and Richert, Ch. 2, hold. Their Theorem 2.2 (Brun's sieve), or Selberg's sieve, then gives that the number of $n\le X$ avoiding $\Omega(\ell)$ for all $7<\ell\le z$ is $\ll X\prod_{7<\ell\le z}(1-|\Omega(\ell)|/\ell)$ for $z\le X$.

I could not consult H–R here, so the theorem number should be checked against the book.

**Missing hypotheses?** None in substance. The two implicit ones are $\omega(\ell)<\ell$ (true) and that $\ell$ is odd and $\ell\nmid4$, so that $\ell\mid(p+c)/4\iff\ell\mid p+c$. The text states the second for $p+3$ but not for $p+7$ and $p+15$. Theorems 1 and 2 are stated in terms of $(p+7)/4$ and $(p+15)/4$, so add "since $\ell$ is odd" there too.

**"What Theorem 4 does not give."** The arithmetic is right: $(3/2\to2)$ gives a share of $O((\log X)^{-1/2})$. The Iwaniec reference (primes $\varphi(x,y)+A$) is correctly described as not checked for the stricter condition.

## 6. Density table, recomputed independently

Success is decided by full divisor search on $D^2$ for $s=1,3$; ratios use natural logarithms.

| $X$ | residual | ratio $X/(\log X)^{3/2}$ | shift 1 fails | ratio $X/(\log X)^2$ | shifts 1 and 3 fail | ratio $X/(\log X)^{5/2}$ | shift-1 failure share |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $10^5$ | 606 | 0.237 | 131 | 0.174 | 90 | 0.405 | 21.62% |
| $10^6$ | 4540 | 0.233 | 989 | 0.189 | 605 | 0.429 | 21.78% |
| $10^7$ | 35750 | 0.231 | 7144 | 0.186 | 4122 | 0.430 | 19.98% |
| $10^8$ | 289372 | 0.229 | 54226 | 0.184 | 29171 | 0.425 | 18.74% |

Every entry matches the note.

## 7. Computational check: commands, ranges, runtimes

Machine: Apple Silicon, Python 3.14, NumPy 2.3.4, single thread. Every run exited with status 0, meaning no mismatch.

```sh
python3 -B research/review/check_shift2_density_independent.py --limit 100000000 --brute-limit 10000 \
    --table-limit 3000000 --json research/review/data/check_shift2_density_independent_1e8.json   # 23.4 s
python3 -B research/review/check_theorem5_independent.py --limit 30000000 \
    --json research/review/data/check_theorem5_independent_3e7.json                               # 32.1 s
python3 -B research/review/check_theorem5_independent.py --limit 100000000 \
    --json research/review/data/check_theorem5_independent_1e8.json                               # 105.8 s
```

Shift 2 is decided independently by enumerating all divisors of $D^2$ and testing both congruences mod 11, without Lemma 0 or Lemma 1, and every solution is verified with `Fraction`. For the 84 residual primes below $10^4$ it is also decided by a loop over $y$ that uses no divisor theory.

| Check | Range | Result |
|---|---|---|
| Theorem 3: direct vs (a)/(b) | 289372 residual $p<10^8$ | 0 mismatches. 88571 failures: 76220 (a) + 12351 (b) |
| Theorem 3 "in words" reading | same | 0 mismatches |
| Brute-force loop over $y$ | 84 residual $p<10^4$ | 0 mismatches |
| Proof witnesses (cases 1–3, $S=\pm3$) | 200801 successes | all verified |
| $x$ odd and $3\mid x$; $p\not\equiv8$; success at $p\equiv7,10$ | $p<10^8$ | all hold |
| Corollary 2 | 11250 primes with minimal shift $>3$ | all hold |
| Lemma 3 table | 12105 residual $p<3\cdot10^6$, $s=1..12$ | all 12 rows match exactly |
| Type II reformulation | 13272 pairs $(p,s)$, $p<2\cdot10^5$ | 0 mismatches |
| $\Omega(\ell)$ distinct / avoided | $\ell<10^5$ / $p<10^8$, $\ell<10^3$ | all hold |
| Density table | $10^5$ to $10^8$ | matches |
| Theorem 5, safe $m\le107$ | residual $p<10^8$ | no failures; CD bound and $-\tfrac14\in R$ always hold; non-vacuous only for $m=7,11,23$ |
| $m=31$ examples | from scratch | both confirmed; 2 failures below $3\cdot10^7$, 11 below $10^8$ |

## Summary of requested changes

1. **Corollary 2 proof:** add the steps $p\not\equiv8$ (residual) and $p\ne11$ (wording in §2).
2. **Remark after Lemma 3:** at $m=15,35,39$, Lemma 3 never adds anything for residual primes; only $51$ is a genuine example (wording in §3).
3. **Theorem 5 computational check:** say that it is vacuous for $m\ge47$ below $3\cdot10^7$ (wording in §4).
4. **Theorem 4 proof:** state the sieve setup, the hypotheses $(\Omega_1)$, $(\Omega_2(\kappa))$, $(R)$, the theorem used, and "$\ell$ odd" for $p+7$ and $p+15$ (wording in §5). Check the H–R theorem number against the book.
5. **Optional:** add "at least one is $\equiv2$ or $6$" to the "in words" form of (b). Optionally, add the sharper residue-weighted count in Theorem 5.
