# Erdős–Straus conjecture: first investigation

**Status checked:** 2026-12-12  
**Scope:** an exact construction for one family of primes, plus a finite search beyond it. This is not a claim of a full solution.

## Statement and status

The conjecture says that for every integer $n>2$, there are distinct positive integers $x<y<z$ such that

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

Thomas Bloom's [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242) lists the conjecture as open. That page notes that it suffices to prove the claim for prime $n$, and it reports computational verification for all $n\le10^{18}$. A finite check does not establish the universal statement. Elsholtz and Tao's [paper on counting solutions](https://arxiv.org/abs/1107.1010) also states the conjecture and studies how many representations exist.

## An exact construction

Let $p>3$ be a prime with $p\equiv1\pmod4$, and set

$$
a=\frac{p+3}{4},\qquad A=pa=\frac{p(p+3)}{4}.
$$

Since $4a=p+3$ and $4\equiv1\pmod3$, we have $a\equiv p\pmod3$. As $p\not\equiv0\pmod3$, it follows that $A\equiv p^2\equiv1\pmod3$.

Suppose $A$ has a prime divisor $q\equiv2\pmod3$. Define

$$
x=a,\qquad y=\frac{A+q}{3},\qquad z=\frac{A+A^2/q}{3}.
$$

These are positive integers: $A\equiv1$, $q\equiv2$, and $A^2/q\equiv2\pmod3$, so both numerators are divisible by $3$. Since $a\ge2$, $A=pa$ is composite, so $q<A<A^2/q$ and therefore $y<z$. Finally, $x<y$ because $3a<pa<pa+q$ when $p>3$.

The identity follows directly:

$$
\frac1y+\frac1z
=\frac3{A+q}+\frac{3q}{A(A+q)}
=\frac3A,
\qquad
\frac4p-\frac1a=\frac{4a-p}{pa}=\frac3A.
$$

Thus every prime $p\equiv1\pmod4$ for which $p(p+3)/4$ has a prime factor congruent to $2$ modulo $3$ has an explicit three-term representation.

### Consequences and limits

- If $p\equiv5\pmod8$, then $p+3\equiv0\pmod8$, so $a$ and $A$ are even, and $q=2$ works.
- If $p\equiv17\pmod{24}$, then $p\equiv2\pmod3$, so $q=p$ works.
- The construction leaves a prime $p\equiv1\pmod4$ untreated only if $p\equiv1\pmod{24}$ and every prime factor of $(p+3)/4$ is congruent to $1$ modulo $3$. We call these primes *residual*.

Primes $p\equiv3\pmod4$ are covered by a classical identity: with $k=(p+1)/4$,

$$
\frac4p=\frac1k+\frac1{pk}=\frac1k+\frac1{pk+1}+\frac1{pk(pk+1)},
$$

and $k<pk+1<pk(pk+1)$. Combined with the construction above and the reduction to prime $n$, the conjecture therefore holds for every $n>2$ if it holds for every residual prime. This reduction is weaker than known results: Mordell showed that the conjecture holds unless $n$ is congruent to $1$, $121$, $169$, $289$, $361$, or $529$ modulo $840$ (see the discussion in Elsholtz and Tao). Every residual prime is $1$ modulo $24$, consistent with those six classes.

A failed construction is not a counterexample. For example, $p=73\equiv1\pmod{24}$ is residual, since $A=73\cdot19$ has no prime factor congruent to $2$ modulo $3$. Shifting $x$ by one works: take $x=20$, so that $m=4x-p=7$ and $D=px=1460$. The factorization $(my-D)(mz-D)=D^2$ with factors $10$ and $213160$ gives $y=210$ and $z=30660$. Thus

$$
\frac4{73}=\frac1{20}+\frac1{210}+\frac1{30660}.
$$

## Shifting the first denominator

For a residual prime $p$, try $x=a+s$ for small $s\ge0$. The remainder is

$$
\frac4p-\frac1x=\frac{4x-p}{px}=\frac mD,
\qquad m=4x-p=4s+3,\quad D=px.
$$

A split into two unit fractions requires positive integers $y,z$ with

$$
\frac mD=\frac1y+\frac1z
\quad\Longleftrightarrow\quad
(my-D)(mz-D)=D^2.
$$

Both factors on the right are positive, since $1/y$ and $1/z$ are each less than $m/D$. So a search at fixed $x$ becomes a divisor and congruence problem: for each divisor $d$ of $D^2$ with $d<D^2/d$, set $e=D^2/d$ and require

$$
D+d\equiv0\pmod m,\qquad D+e\equiv0\pmod m,
$$

then put $y=(D+d)/m$ and $z=(D+e)/m$, keeping only solutions with $x<y<z$.

**The unshifted case $s=0$ always fails for residual primes.** Here $m=3$ and $D=A\equiv1\pmod3$, so the congruence needs a divisor $d\equiv-D\equiv2\pmod3$. Every prime factor of $D^2=p^2a^2$ is congruent to $1$ modulo $3$, so every divisor is too. Hence no representation with first denominator $x=a$ exists for a residual prime, and a shift $s\ge1$ is necessary.

### Search below $100000$

[`erdos_shift_search.py`](erdos_shift_search.py) runs this exact search for every residual prime $p<100000$. It finds 606 residual primes, and every one has a solution with $1\le s\le7$. The first successful shift is distributed as follows:

| First successful $s$ | Number of primes |
|---:|---:|
| 1 | 475 |
| 2 | 83 |
| 3 | 11 |
| 4 | 16 |
| 5 | 15 |
| 6 | 1 |
| 7 | 5 |

This is a finite observation, and the bound $s\le7$ does not persist: see [the counterexample below](#counterexample-shifts-1-to-7-do-not-always-suffice).

The required shift is not uniform. For $p=1129$, the shift $s=1$ gives $x=284$, $m=7$, and $D=320636$, and checking every divisor finds no admissible factor pair. At $s=2$, however, $x=285$, $m=11$, and $D=321765$, and the factors $d=95$ and $e=1089818055$ give

$$
\frac4{1129}=\frac1{285}+\frac1{29260}+\frac1{99103620}.
$$

## An exact criterion for a fixed shift

Throughout this section, $p$ is a residual prime (so $p\equiv1\pmod{24}$ and $p\ge73$), $s\ge1$, $x=a+s$, $m=4s+3$, and $D=px$. We assume $m<p$, which holds for every shift used here. The symbol $\left(\frac{\cdot}{m}\right)$ is the Jacobi symbol.

**Lemma 0.** $\gcd(D,m)=1$.

*Proof.* Since $m<p$, we have $0<x<p$, so $\gcd(x,m)=\gcd(x,4x-p)=\gcd(x,p)=1$. Also $\gcd(p,m)=\gcd(p,4x)=1$, because $p$ is odd and does not divide $x$. $\square$

**Lemma 1 (divisor criterion).** The equation $4/p=1/x+1/y+1/z$ has a solution in integers $x<y<z$ with this $x$ if and only if $x^2$ has a divisor $t$ with

$$
t\equiv-x\pmod m\qquad\text{or}\qquad t\equiv-\tfrac14\equiv-(s+1)\pmod m.
$$

In the first case take $d=pt$; in the second, $d=p^2t$. Then $y$ and $z$ are $(D+d)/m$ and $(D+D^2/d)/m$, in increasing order.

*Proof.* As shown above, solutions $y<z$ correspond to divisors $d<D^2/d$ of $D^2$ with $d\equiv-D$ and $D^2/d\equiv-D\pmod m$. By Lemma 0, $d$ is invertible modulo $m$, and then $D^2/d\equiv D^2(-D)^{-1}=-D$, so the second congruence follows from the first. The pair $\{d,D^2/d\}$ is never a repeated divisor $d=D$, since $2D\not\equiv0\pmod m$ for odd $m$. The condition $y>x$ is automatic: $y>D/m=px/m>x$ because $p>m$.

Since $\gcd(p,x)=1$, every divisor of $D^2=p^2x^2$ is $d=p^kt$ with $k\in\{0,1,2\}$ and $t\mid x^2$. Modulo $m$ we have $4x\equiv p$, so $-D=-px\equiv-4x^2$, and the condition $d\equiv-D$ becomes

$$
k=0:\ t\equiv-4x^2,\qquad k=1:\ t\equiv-x,\qquad k=2:\ t\equiv-\tfrac14 .
$$

The cases $k=0$ and $k=2$ are exchanged by $t\mapsto x^2/t$, which is the swap $d\leftrightarrow D^2/d$. Finally $4(s+1)=m+1$, so $\tfrac14\equiv s+1$. $\square$

The criterion involves only $x$ and $m$: the prime $p=4x-m$ enters only through the residue of $x$.

**Lemma 2 (Jacobi obstruction).** If $\left(\frac pm\right)=1$ and every prime factor $q$ of $x$ has $\left(\frac qm\right)=1$, then shift $s$ fails.

*Proof.* Since $m\equiv3\pmod4$, $\left(\frac{-1}m\right)=-1$. From $4x\equiv p$ we get $\left(\frac xm\right)=\left(\frac pm\right)=1$, so both targets in Lemma 1 have Jacobi symbol $-1$:

$$
\left(\frac{-x}m\right)=-1,\qquad\left(\frac{-1/4}m\right)=-1.
$$

But every divisor $t$ of $x^2$ is a product of primes $q$ with $\left(\frac qm\right)=1$, so $\left(\frac tm\right)=1$. No divisor hits a target. $\square$

Lemma 2 gives only a sufficient condition for failure. For larger $m$, the divisors of $x^2$ need not cover every residue class with the right Jacobi symbol, and other failures occur.

## Theorem: shift 1

**Theorem.** Let $p$ be a residual prime and $x=(p+7)/4$. The shift $s=1$ succeeds if and only if

$$
p\equiv3,5,6\pmod7\qquad\text{or}\qquad x\text{ has a prime factor }q\equiv3,5,6\pmod7.
$$

Equivalently, shift $1$ fails exactly when $p\equiv1,2,4\pmod7$ and every prime factor of $(p+7)/4$ is congruent to $1$, $2$, or $4$ modulo $7$.

*Proof.* Here $m=7$, whose quadratic residues are $H=\{1,2,4\}$ and whose nonresidues are $\{3,5,6\}$. Because $p\equiv1\pmod8$, we have $p+3\equiv4\pmod8$, so $a$ is odd and $x=a+1$ is even. Hence $1$, $2$, and $4$ all divide $x^2$, and their residues are exactly $H$.

- If $p\equiv3,5,6\pmod7$, then $\left(\frac{-x}7\right)=-\left(\frac p7\right)=1$, so the target $-x$ lies in $H$ and one of $t=1,2,4$ hits it. (Concretely: $t=1$ when $p\equiv3$, $t=4$ when $p\equiv5$, and $t=2$ when $p\equiv6\pmod7$.)
- If $p\equiv1,2,4\pmod7$ and some prime $q\mid x$ has $q\equiv3,5,6\pmod7$, then $q$, $2q$, and $4q$ all divide $x^2$, because $4\mid x^2$ and $\gcd(q,2)=1$. Their residues form the coset $qH=\{3,5,6\}$, which contains the target $-\tfrac14\equiv5$.
- Otherwise Lemma 2 applies, and shift $1$ fails.

No prime factor of $x$ is $7$, by Lemma 0. $\square$

For example, $p=73\equiv3\pmod7$, so shift $1$ succeeds. For $p=1129\equiv2\pmod7$ we have $x=284=2^2\cdot71$ and $71\equiv1\pmod7$, so shift $1$ fails, as the direct search found.

The proof uses $s=1$ in two places: $x$ is even, and the powers of $2$ already cover every quadratic residue modulo $7$. Neither holds for general $s$. For even $s$, $x$ is odd. For other odd $s$, the multiplicative order of $2$ modulo $m$ is usually too large for $1,2,4$ to cover the residues.

The search data agree with the theorem: below $10^8$, all 54226 residual primes that fail shift $1$ are of the kind Lemma 2 predicts. Below $10^8$ the same holds for every failure at $s=3$ (11250 primes), but this is not proved.

## Counterexample: shifts 1 to 7 do not always suffice

The prime $p=118801$ is residual: $p\equiv1\pmod{24}$ and $(p+3)/4=29701=7\cdot4243$, with $7\equiv4243\equiv1\pmod3$. Shifts $s=1,\dots,13$ all fail, and the first successful shift is $s=14$:

$$
\frac4{118801}=\frac1{29715}+\frac1{59875704}+\frac1{84724121160}.
$$

Nine of the thirteen failures are forced by Lemma 2:

| $s$ | $m$ | $\left(\frac pm\right)$ | $x=a+s$ | Forced by Lemma 2 |
|---:|---:|---:|---|:---:|
| 1 | 7 | $+1$ | $2\cdot14851$ | yes |
| 2 | 11 | $+1$ | $3\cdot9901$ | yes |
| 3 | 15 | $+1$ | $2^3\cdot47\cdot79$ | yes |
| 4 | 19 | $-1$ | $5\cdot13\cdot457$ | no |
| 5 | 23 | $+1$ | $2\cdot3\cdot4951$ | yes |
| 6 | 27 | $+1$ | $61\cdot487$ | yes |
| 7 | 31 | $+1$ | $2^2\cdot7\cdot1061$ | yes |
| 8 | 35 | $+1$ | $3^2\cdot3301$ | yes |
| 9 | 39 | $-1$ | $2\cdot5\cdot2971$ | no |
| 10 | 43 | $+1$ | $11\cdot37\cdot73$ | no |
| 11 | 47 | $+1$ | $2^4\cdot3\cdot619$ | yes |
| 12 | 51 | $-1$ | $43\cdot691$ | no |
| 13 | 55 | $+1$ | $2\cdot83\cdot179$ | yes |
| 14 | 59 | $-1$ | $3\cdot5\cdot7\cdot283$ | succeeds |

This is the smallest residual prime with no solution for $s\le7$. It does not bear on the conjecture itself, since $p=118801$ still has a representation. It shows only that no bound on the shift can be read off the data below $100000$.

The prime $p=8803369$ goes further. It is residual, with $(p+3)/4=2200843$ prime. Shifts $1$ through $25$ all fail, 19 of them by Lemma 2, and $s=26$ succeeds:

$$
\frac4{8803369}=\frac1{2200869}+\frac1{181085300330}+\frac1{3293760527702370}.
$$

The original divisor search in [`erdos_shift_search.py`](erdos_shift_search.py) confirms both minimal shifts independently.

### Search below $10^8$

[`erdos_shift_criterion.py`](erdos_shift_criterion.py) applies Lemma 1, factoring only $x$. It finds 289372 residual primes below $10^8$. All of them have a solution with $s\le26$. Record minimal shifts occur at

| $p$ | 73 | 1129 | 1201 | 21169 | 118801 | 8803369 |
|---|---:|---:|---:|---:|---:|---:|
| minimal $s$ | 1 | 2 | 5 | 7 | 14 | 26 |

The full distribution is in [`data/erdos_shift_criterion_1e8.json`](data/erdos_shift_criterion_1e8.json). Lemma 2 suggests why the records keep growing. A prime fails shifts $1,\dots,S$ whenever $p$ is a quadratic residue modulo each $m$ involved and each of $a+1,\dots,a+S$ has only prime factors with Jacobi symbol $+1$. These are conditions on the factorizations of $S$ different integers, not on $p$ modulo a fixed number, so we do not expect a congruence argument to exclude them. We expect the minimal shift to be unbounded, but this is a heuristic, not a theorem.

### Reproducing the searches

The scripts need Python 3.10 or later and [SymPy](https://www.sympy.org/):

```sh
pip install -r requirements.txt
python3 research/erdos_shift_search.py                           # divisor search, p < 100000
python3 research/erdos_shift_criterion.py --limit 100000000 --smax 60  # criterion search, about 1 minute
```

Both scripts verify every representation they report with exact rational arithmetic. The criterion script also checks Lemma 2 on every case and confirms that the counts sum correctly. Below $100000$, the two scripts agree exactly.

**Review status:** Lemmas 0–2 and the shift-1 theorem were derived on 2026-12-12 and are consistent with every case below $10^8$. An independent proof audit is in progress, and we have not yet checked whether they appear in the literature.

## Next questions

- **Shift 2.** For $m=11$, $x$ is odd, so the powers of $2$ are unavailable. Find the exact failure condition, and explain the 2055 failures below $10^8$ that Lemma 2 does not force.
- **Prove or refute the $s=3$ pattern.** Below $10^8$, every failure at $s=3$ is forced by Lemma 2.
- **Literature.** Lemma 1 looks like the classical divisor reformulation of $m/D=1/y+1/z$, and Lemma 2 like the quadratic-residue obstruction behind Mordell's six classes modulo $840$. Pin down both connections.

## References

- T. F. Bloom, [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242), accessed 2026-12-12.
- C. Elsholtz and T. Tao, [“Counting the number of solutions to the Erdős–Straus equation on unit fractions”](https://arxiv.org/abs/1107.1010), *Journal of the Australian Mathematical Society* 94 (2013), 50–105.
- E. W. Weisstein, [“Erdős–Straus Conjecture”](https://mathworld.wolfram.com/Erdos-StrausConjecture.html), *MathWorld*, for a status summary and further references.
