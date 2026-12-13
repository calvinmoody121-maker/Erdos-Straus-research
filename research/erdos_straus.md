# Erdős–Straus conjecture: first investigation

**Status checked:** 2026-12-13  
**Scope:** an exact construction for one family of primes, exact criteria for the shifts $s=1$, $2$ and $3$, sieve upper bounds for how often they fail, and finite searches. Known results are credited where they appear. This is not a claim of a full solution.

## Statement and status

The conjecture says that for every integer $n>2$, there are distinct positive integers $x<y<z$ such that

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

Thomas Bloom's [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242) lists the conjecture as open. That page notes that it suffices to prove the claim for prime $n$. It reports verification for all $n\le10^{18}$, citing a 2025 preprint ([arXiv:2509.00128](https://arxiv.org/abs/2509.00128), not peer reviewed) that extended Salez's 2014 verification up to $10^{17}$. A claimed proof was posted in February 2026 ([arXiv:2602.11774](https://arxiv.org/abs/2602.11774)); it has not been verified, and the problem is still listed as open. A finite check does not establish the universal statement. Elsholtz and Tao's [paper on counting solutions](https://arxiv.org/abs/1107.1010) also states the conjecture and studies how many representations exist.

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
- The construction leaves a prime $p\equiv1\pmod4$ untreated only if $p\equiv1\pmod{24}$ and every prime factor of $(p+3)/4$ is congruent to $1$ modulo $3$. We call these primes *residual*. This is our own term, not a standard one. As shown below, they are exactly the primes $p\equiv1\pmod4$ that have no representation with first denominator $(p+3)/4$, the smallest value possible.

Primes $p\equiv3\pmod4$ are covered by a classical identity: with $k=(p+1)/4$,

$$
\frac4p=\frac1k+\frac1{pk}=\frac1k+\frac1{pk+1}+\frac1{pk(pk+1)},
$$

and $k<pk+1<pk(pk+1)$. Combined with the construction above and the reduction to prime $n$ (together with $n=4$, where $4/4=1/2+1/3+1/6$), the conjecture therefore holds for every $n>2$ if it holds for every residual prime. This reduction is weaker than known results: Mordell showed that the conjecture holds unless $n$ is congruent to $1$, $121$, $169$, $289$, $361$, or $529$ modulo $840$ (see the discussion in Elsholtz and Tao). Every residual prime is $1$ modulo $24$, consistent with those six classes.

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

[`erdos_shift_search.py`](erdos/erdos_shift_search.py) runs this exact search for every residual prime $p<100000$. It finds 606 residual primes, and every one has a solution with $1\le s\le7$. The first successful shift is distributed as follows:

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

Throughout this section, $p$ is a residual prime (so $p\equiv1\pmod{24}$ and $p\ge73$), $s\ge1$, $x=a+s$, $m=4s+3$, and $D=px$. We assume $m<p$, which holds for every shift used here and implies $x<p/2$. The symbol $\left(\frac{\cdot}{m}\right)$ is the Jacobi symbol.

**Prior work.** Lemma 1 is not new. It is Bradford's criterion for a fixed first denominator [Bradford 2024, Propositions 1–4]. It rests on the classical fact that $m/N$ is a sum of two unit fractions exactly when two divisors of $N$ have a sum divisible by $m$ (see Elsholtz and Tao, §2). In the terminology of Elsholtz and Tao, its two cases are the *Type II* solutions, in which $p$ divides two denominators, and the *Type I* solutions, in which $p$ divides one. Dahan states the same criterion as two branches, untwisted (Type II) and twisted (Type I) [Dahan 2026a, Thm 2.6 and Cor 2.7]. We give a short proof in our notation because the later results use this form.

**Lemma 0.** $\gcd(D,m)=1$.

*Proof.* Since $0<m<p$ and $p$ is prime, $\gcd(p,m)=1$. Any common divisor of $x$ and $m$ divides $4x-m=p$, so $\gcd(x,m)=1$. $\square$

**Lemma 1 (Bradford's criterion).** The equation $4/p=1/x+1/y+1/z$ has a solution in integers $y<z$ with this $x$ if and only if $x^2$ has a divisor $t$ with

$$
t\equiv-x\pmod m\qquad\text{or}\qquad t\equiv-\tfrac14\equiv-(s+1)\pmod m.
$$

In the first case put $d=pt$; this gives a Type II solution, with $p$ dividing both $y$ and $z$. In the second case put $d=p^2t$; this gives a Type I solution, with $p$ dividing exactly one of $y$ and $z$. In both cases $y<z$ are the two numbers $(D+d)/m$ and $(D+D^2/d)/m$, sorted. Every solution has $x<y$, so $x$ is automatically the smallest denominator.

*Proof.* As shown above, solutions $y<z$ correspond to divisors $d<D^2/d$ of $D^2$ with $d\equiv-D$ and $D^2/d\equiv-D\pmod m$. By Lemma 0, $d$ is invertible modulo $m$, and then $D^2/d\equiv D^2(-D)^{-1}=-D$, so the second congruence follows from the first. The case $d=D$ cannot occur, because $m$ is odd and coprime to $D$, so $m\nmid2D$. Also $y>D/m=px/m>x$, because $p>m$.

Since $x<p$, we have $\gcd(p,x)=1$, so every divisor of $D^2=p^2x^2$ is $d=p^kt$ with $k\in\{0,1,2\}$ and $t\mid x^2$. Modulo $m$ we have $4x\equiv p$, so $-D=-px\equiv-4x^2$, and the condition $d\equiv-D$ becomes

$$
k=0:\ t\equiv-4x^2,\qquad k=1:\ t\equiv-x,\qquad k=2:\ t\equiv-\tfrac14 .
$$

The cases $k=0$ and $k=2$ are exchanged by $t\mapsto x^2/t$, which is the swap $d\leftrightarrow D^2/d$. Finally, $4(s+1)=m+1$, so $\tfrac14\equiv s+1$. For the types: if $k=1$, both $D+d=p(x+t)$ and $D+D^2/d=p(x+x^2/t)$ are divisible by $p$; if $k=2$, only $D+d$ is. Since $\gcd(p,m)=1$, the same holds for $y$ and $z$. $\square$

The criterion involves only $x$ and $m$: the prime $p=4x-m$ enters only through the residue of $x$.

**Lemma 2 (Jacobi obstruction).** If shift $s$ succeeds, then $x$ has a prime factor $q$ with $\left(\frac qm\right)=-1$. More precisely, a Type I solution always requires such a factor, and a Type II solution requires one whenever $\left(\frac xm\right)=1$.

*Proof.* Since $m\equiv3\pmod4$, $\left(\frac{-1}m\right)=-1$; also $\left(\frac4m\right)=1$. So the Type I target always has symbol $\left(\frac{-1/4}m\right)=-1$, and the Type II target has symbol $\left(\frac{-x}m\right)=-\left(\frac xm\right)$. If every prime factor of $x$ had symbol $+1$, every divisor $t$ of $x^2$ would too, and no divisor could hit a target with symbol $-1$. This proves the second sentence. For the first, note that if $\left(\frac xm\right)=-1$, then some prime factor of $x$ has symbol $-1$ by multiplicativity. $\square$

Because $4x\equiv p\pmod m$, we have $\left(\frac xm\right)=\left(\frac pm\right)$. In particular, if $\left(\frac pm\right)=-1$, then $x$ always has a prime factor with symbol $-1$.

The same reciprocity mechanism drives Schinzel's theorem that polynomial identities cannot solve the equation on a residue class of squares, and the proof of Proposition 1.6 in Elsholtz and Tao. **Prior work (found 2026-12-13).** Lemma 2 is not new. Dahan states this obstruction for primes $p\equiv1\pmod{24}$ at a fixed shift [Dahan 2026a, Thms 4.7–4.8 and the remark after Prop 4.9, numbered as in v2; v1 posted 25 Aug 2026]. Jiang stated it with the Jacobi symbol [Jiang 2026, v1, Prop 7.4 and Cor 8.4], but that paper was withdrawn in v2 for "some errors". The Type II half is implicit in Yamamoto (1965, Lemma 4). We derived it independently; the credit belongs to them.

Lemma 2 is only a necessary condition, and in general it is not sufficient. These are the smallest residual primes for which $x$ has a prime factor with symbol $-1$, yet the shift still fails:

| $s$ | $m$ | $p$ | $x=a+s$ | Factor with symbol $-1$ |
|---:|---:|---:|---|---:|
| 2 | 11 | 193 | $3\cdot17$ | 17 |
| 4 | 19 | 193 | $53$ | 53 |
| 5 | 23 | 7489 | $2\cdot3\cdot313$ | 313 |
| 6 | 27 | 73 | $5^2$ | 5 |
| 7 | 31 | 73 | $2\cdot13$ | 13 |

For example, at $p=193$ and $s=2$ the targets are $-x\equiv4$ and $-(s+1)\equiv8\pmod{11}$, but the divisors of $x^2=3^2\cdot17^2$ fall only in the classes $\{1,3,5,6,7,9,10\}$. For $s=1$ and $s=3$, by contrast, the condition is also sufficient.

## Theorems for shifts 1 and 3

**Prior work (found 2026-12-13).** Theorem 1 is not new. Dahan proves the same equivalence for every prime $p\equiv1\pmod{24}$, $p>7$, not only for residual primes: both branches fail if and only if every prime factor of $(p+7)/4$ is $\equiv1,2,4\pmod7$ [Dahan 2026b, Thm 2.9(b),(c), posted 5 Nov 2026]. His proof uses the divisors $1,2,q,2q$. Our derivation was independent and later. We keep the proof below because Theorem 2 uses the same pattern.

**Theorem 1 (shift 1).** Let $p$ be a residual prime. Shift $1$ succeeds if and only if $(p+7)/4$ has a prime factor $q\equiv3,5,6\pmod7$, that is, a quadratic nonresidue modulo $7$. In particular, shift $1$ succeeds whenever $p\equiv3,5,6\pmod7$.

*Proof.* Here $m=7$ and $x=(p+7)/4$. The quadratic residues modulo $7$ are $H=\{1,2,4\}$, and the nonresidues are $\{3,5,6\}$. Because $p\equiv1\pmod8$, we have $p+3\equiv4\pmod8$, so $a$ is odd and $x=a+1$ is even. Hence $1$, $2$, and $4$ all divide $x^2$, and their residues are exactly $H$.

If $x$ has no nonresidue prime factor, shift $1$ fails by Lemma 2. Suppose $x$ has a prime factor $q\equiv3,5,6\pmod7$.

- If $\left(\frac x7\right)=-1$, the Type II target $-x$ has symbol $+1$, so it lies in $H$ and one of $t=1,2,4$ hits it. (Concretely, $t=1$, $4$, or $2$ when $p\equiv3$, $5$, or $6\pmod7$.)
- If $\left(\frac x7\right)=1$, then $q$, $2q$, and $4q$ all divide $x^2$, since $4\mid x^2$ and $q$ is odd. Their residues form the coset $qH=\{3,5,6\}$, which contains the Type I target $-\tfrac14\equiv5$.

The final claim holds because $\left(\frac x7\right)=\left(\frac p7\right)$. $\square$

For example, $p=73\equiv3\pmod7$, so shift $1$ succeeds. For $p=1129$, $x=284=2^2\cdot71$ with $71\equiv1\pmod7$, so shift $1$ fails, as the direct search found.

**Theorem 2 (shift 3).** Let $p$ be a residual prime. Shift $3$ succeeds if and only if $(p+15)/4$ has a prime factor $q$ with $\left(\frac q{15}\right)=-1$, that is, $q\equiv7,11,13,14\pmod{15}$. In particular, shift $3$ succeeds whenever $p\equiv2,3\pmod5$.

*Proof.* Here $m=15$ and $x=(p+15)/4$. The Jacobi symbol modulo $15$ is $+1$ on $K=\{1,2,4,8\}$ and $-1$ on $N=\{7,11,13,14\}$. Since $p\equiv1\pmod3$, we have $\left(\frac p{15}\right)=\left(\frac p5\right)$ and $p\equiv1,4,7,13\pmod{15}$. As before, $x=a+3$ is even, so $1$, $2$, and $4$ divide $x^2$. Since $\tfrac14\equiv4\pmod{15}$, we have $x\equiv4p$, and the targets of Lemma 1 are:

| $p\bmod15$ | $\left(\frac p{15}\right)$ | Type II target $-x$ | Type I target $-\tfrac14$ |
|---:|---:|---:|---:|
| 7 | $-1$ | 2 | 11 |
| 13 | $-1$ | 8 | 11 |
| 1 | $+1$ | 11 | 11 |
| 4 | $+1$ | 14 | 11 |

If $x$ has no prime factor in $N$, shift $3$ fails by Lemma 2. Otherwise, let $q\mid x$ be a prime in $N$. The divisors $q$, $2q$, and $4q$ of $x^2$ have residues

$$
q\equiv7:\ \{7,14,13\},\qquad q\equiv11:\ \{11,7,14\},\qquad q\equiv13:\ \{13,11,7\},\qquad q\equiv14:\ \{14,13,11\}.
$$

So if some such $q$ is congruent to $11$, $13$, or $14$, the Type I target $11$ is hit. It remains to treat the case where every prime factor of $x$ in $N$ is congruent to $7$.

- If $p\equiv7$, then $t=2$ hits the Type II target.
- If $p\equiv13$, then $t=2q^2\equiv2\cdot49\equiv8$ hits the Type II target.
- If $p\equiv1$ or $4$, then $\left(\frac x{15}\right)=\left(\frac p{15}\right)=1$. By Lemma 0, no prime factor of $x$ is $3$ or $5$, so by multiplicativity $\left(\frac x{15}\right)=\prod_q\left(\frac q{15}\right)^{v_q(x)}=(-1)^{\sum_{q\in N}v_q(x)}$. Primes in $K$ contribute $+1$; this includes $2$, since $2\in K$. So the prime factors of $x$ in $N$ have even total multiplicity, hence at least $2$. There are therefore primes $q_1,q_2\equiv7\pmod{15}$, not necessarily distinct, with $q_1q_2\mid x$. Put $u=q_1^2q_2$. Then $u\mid x^2$, $u$ is odd, and $4\mid x^2$, so $t=2u$ divides $x^2$, and $t\equiv2\cdot7^3\equiv2\cdot13\equiv11$ hits the Type I target.

Finally, if $p\equiv2,3\pmod5$, then $\left(\frac x{15}\right)=\left(\frac p{15}\right)=-1$, so $x$ has a prime factor in $N$. $\square$

A residual prime is never $\equiv2\pmod5$, since then $5\mid(p+3)/4$ and $5\equiv2\pmod3$. So the row $p\equiv7\pmod{15}$ never occurs, and the last claim of Theorem 2 effectively reads $p\equiv3\pmod5$. The proofs of Theorems 1 and 2 use only $p\equiv1\pmod8$ with $p>7$, and $p\equiv1\pmod{24}$ with $p>15$, respectively. The condition $p\equiv1\pmod8$ is needed: at $p=29$, $x=9$ has the nonresidue factor $3$, yet shift 1 fails.

**Corollary (Mordell's classes).** Every residual prime outside the six classes $1$, $121$, $169$, $289$, $361$, $529$ modulo $840$ has minimal shift at most $3$.

*Proof.* Since $840=24\cdot35$ and every residual prime is $1$ modulo $24$, the class of $p$ modulo $840$ is determined by $p$ modulo $5$ and $7$. The six listed classes reduce to $(1,1)$, $(1,2)$, $(4,1)$, $(4,2)$, $(1,4)$, and $(4,4)$ modulo $(5,7)$: exactly the six pairs of quadratic residues. So a residual prime outside them is a nonresidue modulo $7$, and shift $1$ succeeds by Theorem 1, or a nonresidue modulo $5$, and shift $3$ succeeds by Theorem 2. $\square$

This recovers, for residual primes, only the congruence half of Mordell's result: classical polynomial identities already handle every class modulo $840$ except these six. What the theorems add is an exact description, inside the six classes, of when shifts $1$ and $3$ work, in terms of the factorizations of $(p+7)/4$ and $(p+15)/4$. That the answer depends on factorizations, not on congruences, fits Schinzel's theorem.

**Computational check.** [`erdos_shift_theorems_check.py`](erdos/erdos_shift_theorems_check.py) compares both theorems and the corollary with the direct criterion for all 289372 residual primes below $10^8$. There are no mismatches; shift $1$ fails for 54226 of these primes, and shift $3$ for 87425.

The proportion of residual primes for which shift $1$ fails falls slowly: $21.6\%$ below $10^5$, $20.0\%$ below $10^7$, and $18.7\%$ below $10^8$. Theorem 1 suggests why. Failure requires every prime factor of $(p+7)/4$ to lie in three of the six residue classes modulo $7$, and integers of that kind have density roughly $C/\sqrt{\log X}$. We expect the proportion to tend to $0$, but we have not proved it.

## Theorem for shift 2

For shift $2$ the divisors $1,2,4$ used in Theorems 1 and 2 are unavailable, because $x$ is odd. The prime $3$ takes their place: it always divides $x$, and it generates the quadratic residues modulo $11$. Lemma 2 is then sufficient except when $x$ has very few prime factors.

**Theorem 3 (shift 2).** *Domain: residual primes only, that is, primes $p\equiv1\pmod{24}$ such that every prime factor of $(p+3)/4$ is $\equiv1\pmod3$.* Let $p$ be a residual prime and $x=(p+11)/4$. Then $x$ is odd and divisible by $3$. (Both facts use $p\equiv1\pmod{24}$; for example, $p=13$ gives $x=6$, and $p=29$ gives $x=10$.) Shift $2$ fails if and only if one of the following holds:

- **(a)** every prime factor of $x$ is a quadratic residue modulo $11$, that is, $\equiv1,3,4,5,9\pmod{11}$; or
- **(b)** $x=3uw$, where every prime factor of $w$ is $\equiv1\pmod{11}$, and $u$ is $q$, $q'$, or $qq'$ for primes $q\equiv2$ and $q'\equiv6\pmod{11}$.

In words, (b) says: $3$ divides $x$ exactly once, every other prime factor of $x$ is $\equiv1$, $2$, or $6\pmod{11}$, and, counted with multiplicity, at most one is $\equiv2$ and at most one is $\equiv6$, with at least one of the two present. In particular, shift $2$ succeeds whenever $p\equiv7$ or $10\pmod{11}$.

*Proof.* Since $p\equiv1\pmod8$, $a=(p+3)/4$ is odd, so $x=a+2$ is odd. Since $p\equiv1\pmod3$ and $4\equiv1\pmod3$, $a\equiv p\equiv1\pmod3$, so $3\mid x$. Here $m=11$ and $\tfrac14\equiv3\pmod{11}$, so the Type I target of Lemma 1 is $-3\equiv8$, and $x\equiv3p$.

We use indices to the primitive root $2$ modulo $11$, and identify $\mathbb Z/10$ with $\mathbb Z/2\times\mathbb Z/5$ by $k\mapsto(k\bmod2,\,k\bmod5)$. Write $\iota(r)$ for the image of the index of $r$:

| $r\bmod11$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| index | 0 | 1 | 8 | 2 | 4 | 9 | 7 | 3 | 6 | 5 |
| $\iota(r)$ | (0,0) | (1,1) | (0,3) | (0,2) | (0,4) | (1,4) | (1,2) | (1,3) | (0,1) | (1,0) |

The first coordinate is $0$ exactly for the quadratic residues $H=\{1,3,4,5,9\}$. A divisor $t=\prod q^{e_q}$ of $x^2$, with $0\le e_q\le2v_q$ and $v_q=v_q(x)$, has $\iota(t)=\sum e_q\,\iota(q)$. The Type I target is $\iota(8)=(1,3)$.

If (a) holds, shift $2$ fails by Lemma 2. From now on, let $q_0$ be a prime factor of $x$ that is a nonresidue modulo $11$. We prove that shift $2$ succeeds in each of three easy cases, then settle the rest.

1. *$9\mid x$.* Then $1,3,9,27,81$ divide $x^2$, and their residues $1,3,9,5,4$ are all of $H$. Multiplying by $q_0$ gives the coset $q_0H$, which is the set of all nonresidues and contains $8$.
2. *$x$ has a prime factor $r\ne3$ with $r\equiv3,4,5,9\pmod{11}$.* The second coordinates of $\iota(3^j)$, $j=0,1,2$, are $\{0,3,1\}$, and those of $\iota(r^k)$, $k=0,1,2$, are $\{0,c,2c\}$ with $c\ne0$. By the Cauchy–Davenport theorem in $\mathbb Z/5$, their sumset has at least $\min(5,3+3-1)=5$ elements. So the divisors $3^jr^k$ again give all of $H$, and $q_0\cdot3^jr^k$ hits $8$.
3. *$x$ has a prime factor $q\equiv7,8,10\pmod{11}$.* Then $9q$, $q$, or $3q$, respectively, is $\equiv8$: indeed $9\cdot7=63\equiv8$ and $3\cdot10=30\equiv8$.

Suppose none of these holds. Then $3\,\|\,x$, every other prime factor of $x$ is $\equiv1$, $2$, or $6\pmod{11}$, and $\iota$ takes the values $(0,0)$, $(1,1)$, and $(1,-1)$ on these. Let $P$ and $M$ be the numbers of prime factors $\equiv2$ and $\equiv6$, counted with multiplicity. Then $P+M\ge1$, because $q_0$ exists. A divisor of $x^2$ is described modulo $11$ by $j=e_3\in\{0,1,2\}$, by the total exponent $E_P\in[0,2P]$ of the primes $\equiv2$, and by the total exponent $E_M\in[0,2M]$ of the primes $\equiv6$. Every triple of integers in these ranges occurs, and

$$
\iota(t)=\bigl(E_P+E_M,\;3j+E_P-E_M\bigr).
$$

*Type I.* We need $E_P+E_M$ odd and $3j+E_P-E_M\equiv3\pmod5$. Put $S=E_P-E_M$. Then $S$ has the parity of $E_P+E_M$, and it takes every integer value in $[-2M,2P]$. Since $3-3j\in\{3,0,2\}\pmod5$ for $j=0,1,2$, we need an odd $S\equiv0,2,3\pmod5$. The odd integers of smallest absolute value with this property are $\pm3$, and $\pm1$ do not have it. So Type I succeeds if and only if $2P\ge3$ or $2M\ge3$, that is, $P\ge2$ or $M\ge2$.

*Type II.* Here $\iota(x)=(P+M,\,3+P-M)$, and the target $-x$ has $\iota(-x)=\iota(x)+(1,0)$. Put $F_P=E_P-P\in[-P,P]$ and $F_M=E_M-M\in[-M,M]$. We need $F_P+F_M$ odd and $3j+F_P-F_M\equiv3\pmod5$. As before, $T=F_P-F_M$ takes every integer value in $[-(P+M),P+M]$, and we need an odd $T\equiv0,2,3\pmod5$. So Type II succeeds if and only if $P+M\ge3$, which already implies $P\ge2$ or $M\ge2$.

So in this last case shift $2$ fails exactly when $P\le1$ and $M\le1$, which is (b). Conversely, if (b) holds, then $q_0$ exists, cases 1–3 do not apply, and $P,M\le1$. So shift $2$ fails.

For the final claim, residual primes are never $\equiv8\pmod{11}$: that would put $11\mid a$, and $11\equiv2\pmod3$. If $p\equiv7$ or $10$, then $p$ is a nonresidue, so $\left(\frac x{11}\right)=\left(\frac p{11}\right)=-1$ and (a) fails. In case (b), $x\equiv3u$ with $u\equiv2$, $6$, or $12\equiv1$, so $p\equiv x/3\equiv2$, $6$, or $1\pmod{11}$. Hence (b) fails too. $\square$

The exception (b) explains every failure of shift 2 that Lemma 2 does not force. The smallest examples are $p=193$, with $x=3\cdot17$ and $17\equiv6$; $p=1201$, with $x=3\cdot101$ and $101\equiv2$; and $p=19801$, with $x=3\cdot13\cdot127$, $13\equiv2$, and $127\equiv6\pmod{11}$.

**Computational check.** [`erdos_shift2_check.py`](erdos/erdos_shift2_check.py) compares Theorem 3 with the criterion of Lemma 1 for all 289372 residual primes below $10^8$. There are no mismatches. Below $10^6$ it also compares with a search over every divisor of $D^2$ that does not use Lemma 1, again with no mismatches. Shift 2 fails for 88571 of these primes: 76220 by (a) and 12351 by (b). The output is in [`data/erdos_shift2_check_1e8.json`](data/erdos_shift2_check_1e8.json).

**Corollary 2.** A residual prime whose minimal shift exceeds $3$ lies in one of Mordell's six classes modulo $840$ and satisfies $p\equiv1,2,3,4,5,6,9\pmod{11}$.

*Proof.* By the first corollary, $p$ lies in one of Mordell's six classes. By the final claim of Theorem 3, $p\not\equiv7,10\pmod{11}$. As shown in the proof of Theorem 3, residual primes are never $\equiv8\pmod{11}$. Finally, $p\ne11$, since $11\not\equiv1\pmod{24}$, so $p\not\equiv0$. $\square$

**Prior work.** Corollary 2 is known as a congruence statement: Ionascu and Wilson's exceptional residues modulo $1320$ reduce to exactly $\{1,2,3,4,5,6,9\}$ modulo $11$ [Ionascu–Wilson 2011, Thm 2.1]. For shift 2, Dahan gives sufficient conditions: $\Omega(x)\ge3$ counted over nonresidue primes, or at least one such prime when $9\mid x$ [Dahan 2026b, Thm 9.9]. These overlap case 1 and the Type II count $P+M\ge3$ in our proof. We did not find the exact condition of Theorem 3, with its exceptional case (b), in any source we read (see [literature_connections.md](extra_info/literature_connections.md)).

## The subgroup obstruction, and what fails at other shifts

**Lemma 3 (subgroup obstruction).** Let $G_x$ be the subgroup of $(\mathbb Z/m)^*$ generated by the residues of the prime factors of $x$. If shift $s$ succeeds, then $-x\in G_x$ or $-\tfrac14\in G_x$. If $m$ is a prime power and $x$ has a prime factor $q$ with $\left(\frac qm\right)=-1$, then $-x\in G_x$. So for such $m$, Lemma 3 gives nothing beyond Lemma 2.

**Prior work (found 2026-12-13).** Lemma 3 is not new. The subgroup obstruction is Dahan 2026a, Prop 4.9 (v2), and Jiang 2026 v1 (withdrawn), Prop 7.3. The statement for prime $m$ is Dahan 2026b, Thm 2.9(a).

*Proof.* Every divisor of $x^2$ has its residue in $G_x$, which proves the first claim by Lemma 1. Now let $m=\ell^k$. Since $m\equiv3\pmod4$, $k$ is odd, so $\left(\frac\cdot m\right)=\left(\frac\cdot\ell\right)^k=\left(\frac\cdot\ell\right)$. Its kernel is the unique subgroup of index $2$ in the cyclic group $(\mathbb Z/m)^*$, which has even order $N$. Since $q\in G_x$ has symbol $-1$, $G_x$ is not contained in that kernel. In a cyclic group, a subgroup of order $d$ lies in the index-$2$ subgroup exactly when $d\mid N/2$, so $|G_x|$ is even. Then $G_x$ contains the unique element of order $2$, namely $-1$. It also contains $x$, so $-x\in G_x$. $\square$

So when $m$ is a prime power, every failure not forced by Lemma 2 is an *exponent failure*. The target lies in $G_x$, but $x$ has too few prime factors, counted with multiplicity, for a divisor of $x^2$ to reach it. Case (b) of Theorem 3 is an exponent failure. Shifts $1$ and $3$ have none, because $1,2,4$ already supply enough. For composite $m$ that is not a prime power, the group is not cyclic, and Lemma 3 can in principle be stronger than Lemma 2. For residual primes this happens at $m=51$ but not at $m=15$, $35$, or $39$. There $x$ is always divisible by $2$, $3$, or $2$ respectively, and that prime generates the whole kernel of the Jacobi symbol, so any nonresidue factor makes $G_x$ the full group. (Pointed out by the referee, 2026-12-13.)

For Type II there is a classical reformulation (Elsholtz and Tao, §2). A divisor $t\mid x^2$ with $t\equiv-x\pmod m$ exists if and only if $x$ has coprime divisors $u,w$ with $m\mid u+w$. Indeed, given $t$, put $g=\gcd(t,x)$, $u=t/g$, and $w=x/g$. Then $u\mid xw$ and $\gcd(u,w)=1$, so $u\mid x$, and $u/w=t/x\equiv-1$. Conversely, $t=u\cdot(x/w)$ divides $x^2$.

[`erdos_density_counts.py`](erdos/erdos_density_counts.py) sorts the failures of shifts $1$–$12$ for the 12105 residual primes below $3\cdot10^6$ into these three kinds. For each prime, every shift is tested, not only those up to its minimal shift.

| $s$ | $m$ | succeeds | fails by Lemma 2 | by Lemma 3 only | exponent failure |
|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 9594 | 2511 | 0 | 0 |
| 2 | 11 | 7876 | 3612 | 0 | 617 |
| 3 | 15 | 8084 | 4021 | 0 | 0 |
| 4 | 19 | 5176 | 3955 | 0 | 2974 |
| 5 | 23 | 8537 | 3404 | 0 | 164 |
| 6 | 27 | 5151 | 4636 | 0 | 2318 |
| 7 | 31 | 6979 | 3469 | 0 | 1657 |
| 8 | 35 | 5808 | 4139 | 0 | 2158 |
| 9 | 39 | 7809 | 3305 | 0 | 991 |
| 10 | 43 | 2687 | 3710 | 0 | 5708 |
| 11 | 47 | 8652 | 2695 | 0 | 758 |
| 12 | 51 | 2950 | 3888 | 3450 | 1817 |

Exponent failures are common for shifts where no small prime is forced to divide $x$ (for example $s=4$ and $s=10$). They come from $x$ with few prime factors, and we expect their share to fall slowly as $p$ grows. The column for Lemma 3 is zero except at $m=51=3\cdot17$. There $(\mathbb Z/51)^*\cong\mathbb Z/2\times\mathbb Z/16$, and $-1$ need not lie in $G_x$.

### Safe-prime shifts: many prime factors suffice

When $m$ is a *safe prime*, meaning $m=2r+1$ with $r$ also prime, the argument of Theorem 3 extends to every shift. The shifts in question are $s=1,2,5,11,14,20,26,\dots$, that is, $m=7,11,23,47,59,83,107,\dots$. Write $\Omega_m(x)=\sum v_q(x)$, summed over the primes $q\mid x$ with $q\not\equiv\pm1\pmod m$.

**Theorem 5.** Let $p$ be a residual prime and $s\ge1$, and suppose $m=4s+3<p$ is a safe prime, $m=2r+1$. If $x=a+s$ has a prime factor that is a quadratic nonresidue modulo $m$, and $\Omega_m(x)\ge r$, then shift $s$ succeeds.

*Proof.* The group $(\mathbb Z/m)^*$ is cyclic of order $2r$, so it is isomorphic to $\mathbb Z/2\times\mathbb Z/r$. Write $\iota(q)=(\varepsilon_q,c_q)$. Then $\varepsilon_q=1$ exactly for nonresidues, and $c_q=0$ exactly when $q^2\equiv1$, that is, $q\equiv\pm1$. Since $m\equiv3\pmod4$, $-1$ is a nonresidue, and $4$ is a square. So the Type I target $-\tfrac14$ has $\iota=(1,c^*)$ for some $c^*$.

Fix a nonresidue prime $q_0\mid x$. Consider the divisors $t=\prod q^{e_q}$ of $x^2$ with:

- $e_{q_0}$ odd in $[1,2v_{q_0}-1]$;
- $e_q$ even in $[0,2v_q]$ for every other nonresidue $q$;
- $e_q$ arbitrary in $[0,2v_q]$ for every residue $q$.

Each such $t$ has first coordinate $1$. For each $q$ with $c_q\ne0$, the second coordinates $e_qc_q$ form an arithmetic progression with nonzero difference in $\mathbb Z/r$. Its length is $v_{q_0}$ for $q_0$, $v_q+1$ for the other nonresidues, and $2v_q+1$ for the residues. By the Cauchy–Davenport theorem in $\mathbb Z/r$, the second coordinates of these $t$ form a set of size at least $\min\bigl(r,\,1+\sum_q(\text{length}_q-1)\bigr)$. The sum is at least $\Omega_m(x)-1$, and at least $\Omega_m(x)$ when $c_{q_0}=0$. So when $\Omega_m(x)\ge r$, every second coordinate is reached, including $c^*$. Thus some $t$ hits the Type I target. $\square$

Theorem 5 confines the exponent failures of a safe-prime shift to $x$ with fewer than $r=2s+1$ prime factors outside $\pm1\pmod m$, counted with multiplicity. Integers with so few such factors are much rarer than those caught by Lemma 2: by the standard Selberg–Delange estimates, their count up to $X$ is $\ll X(\log\log X)^{r-1}(\log X)^{-1+2/(m-1)}$, against roughly $X(\log X)^{-1/2}$. We have not written this estimate out for our setting, so take it as a heuristic. Its meaning is that, for safe-prime shifts, Lemma 2 is asymptotically the whole story. The bound is far from sharp. Below $3\cdot10^7$ the largest $\Omega_m(x)$ of any failing $x$ with a nonresidue factor is $3$ for $m=11$ ($r=5$), $4$ for $m=23$ ($r=11$), and $11$ for $m=107$ ($r=53$).

#### A Kneser criterion for arbitrary shifts

The fixed-shift criterion (Lemma 1) is exact for every $s$. The following factorization test is a general sufficient condition for success; it is not a classification of failures.

Let $p$ be residual, $s\ge1$, $m=4s+3<p$, $x=(p+m)/4$, and $\chi(q)=\left(\frac qm\right)$. Let $K=\{u\in(\mathbb Z/m)^*:\chi(u)=1\}$. This is an index-two subgroup: $m\equiv3\pmod4$ makes $\chi$ nonprincipal. Suppose $q_0\mid x$ is prime with $\chi(q_0)=-1$, and write $e_q=v_q(x)$. Define subsets of $K$ by

$$
B_{q_0}=\{q_0^{2j}:0\le j<e_{q_0}\},\qquad
B_q=
\begin{cases}
\{q^{2j}:0\le j\le e_q\},&q\ne q_0,\ \chi(q)=-1,\\
\{q^j:0\le j\le2e_q\},&\chi(q)=1.
\end{cases}
$$

All residues here are modulo $m$. Let $B=\prod_{q\mid x}B_q$ be the product set in $K$.

**Proposition (Kneser shift criterion).** If $B=K$, then shift $s$ succeeds by a Type I solution. In particular, it suffices that for every proper subgroup $H<K$,

$$
\sum_{q\mid x}\bigl(|B_qH|-|H|\bigr)\ge |K|-|H|,
\tag{K}
$$

where $B_qH=\{bh:b\in B_q,\ h\in H\}$. This sufficient test may fail even when $B=K$; failure of (K) alone says nothing about whether the shift succeeds.

Equivalently, let $(n_q,g_q)=(e_{q_0},q_0^2)$ for $q=q_0$, $(e_q+1,q^2)$ for another Jacobi-nonresidue factor, and $(2e_q+1,q)$ for a Jacobi-residue factor. Then (K) is

$$
\sum_{q\mid x}\left(\min\{n_q,\operatorname{ord}_{K/H}(g_qH)\}-1\right)
\ge [K:H]-1
\quad\text{for every proper }H<K.
\tag{K'}
$$

*Proof.* The Type I target $T=-1/4$ has $\chi(T)=-1$, so $q_0^{-1}T\in K$. A product $b\in B$ corresponds to a divisor $t=q_0b\mid x^2$: the exponent of $q_0$ is odd, the exponents of the other Jacobi-nonresidue primes are even, and those of the Jacobi-residue primes are unrestricted. Thus if $B=K$, some such $t$ equals $T$ modulo $m$, and Lemma 1 gives a Type I solution.

For (K), let $H$ be the stabilizer of the product set $B$. If $B\ne K$, then $H<K$. Kneser's addition theorem in the finite abelian group $K$ gives

$$
|B|\ge\sum_{q\mid x}|B_qH|-(\omega(x)-1)|H|
=|H|+\sum_{q\mid x}(|B_qH|-|H|).
$$

Condition (K) would force $|B|\ge|K|$, a contradiction; hence (K) implies $B=K$. Each $B_q$ is a geometric progression of length $n_q$ and ratio $g_q$. Its image in $K/H$ has $\min\{n_q,\operatorname{ord}_{K/H}(g_qH)\}$ elements, giving (K'). $\square$

**Exact quotient diagnosis.** Let $H=\operatorname{Stab}_K(B)$ and let $\overline B_q$ be the image of $B_q$ in $K/H$. Then $B$ is a union of $H$-cosets and

$$
B=K\quad\Longleftrightarrow\quad \prod_{q\mid x}\overline B_q=K/H.
$$

For the chosen nonresidue factor $q_0$, the Type I target is reached exactly when the coset of $q_0^{-1}(-1/4)$ lies in this quotient product. If $B\ne K$, then $H<K$ and Kneser's inequality at this actual stabilizer forces

$$
\sum_{q\mid x}(|B_qH|/|H|-1)<[K:H]-1.
$$

Thus a proper stabilizer quotient explains noncoverage. The converse does not hold for an arbitrary tested subgroup: failure of (K) at a subgroup that is not $\operatorname{Stab}_K(B)$ does not imply $B\ne K$. More generally, if all $B_q$ lie in a proper subgroup $H$ but the normalized target lies outside $H$, this Type I family misses the target. Full shift failure still requires the separate Type II target to be absent, by Lemma 1.

The implications supplied by the sufficient test are

$$
\text{(K)}\Longrightarrow B=K
\Longrightarrow q_0^{-1}(-1/4)\in B
\Longrightarrow\text{Type I solution}
\Longrightarrow\text{shift success}.
$$

Each reverse implication can fail for a different reason: (K) may fail at a subgroup other than the actual stabilizer even when $B=K$; the target may belong to a proper $B$; another parity pattern may reach the Type I target although the chosen $B$ misses it; and Type I may fail while Type II succeeds. The exact ratio-set theorem below removes these successive losses for the combined shift question.

**Exact stabilizer-quotient obstruction.** The restricted set $B$ above only tests one chosen parity pattern among the divisor exponents. The full fixed-shift criterion has an exact quotient formulation. Put $G=(\mathbb Z/m)^*$ and

$$
\mathcal Q(x)=\{d_1d_2^{-1}\bmod m:d_1,d_2\mid x\}.
$$

Let $H=\operatorname{Stab}_G(\mathcal Q(x))$, and for each prime $q\mid x$, put $e_q=v_q(x)$ and $d_q=\operatorname{ord}_{G/H}(qH)$. Let

$$
r_H=\big|\{-H,-pH,-p^{-1}H\}\big|
$$

be the number of distinct target cosets in $G/H$. Then shift $s$ succeeds exactly when $\mathcal Q(x)$ meets $\{-1,-p,-p^{-1}\}$; equivalently, the image of at least one of these target residues lies in

$$
\overline{\mathcal Q}(x)=
\prod_{q\mid x}\{(qH)^j:-e_q\le j\le e_q\}\subseteq G/H.
$$

If the shift fails, $H<G$, all $r_H$ target cosets are absent from $\overline{\mathcal Q}(x)$, and

$$
1+\sum_{q\mid x}\min(2e_q,d_q-1)
\le |\overline{\mathcal Q}(x)|
\le [G:H]-r_H.
\tag{QK}
$$

In particular, the exact necessary obstruction is

$$
\sum_{q\mid x}\min(2e_q,d_q-1)\le [G:H]-r_H-1.
$$

Here $H$ is the actual stabilizer of the full ratio set, not the stabilizer of the restricted Type I set $B$. The distinction matters at composite moduli.

*Proof.* The ratio set is the product of symmetric progressions $\{q^j:-e_q\le j\le e_q\}$, since every exponent difference $i-j\in[-e_q,e_q]$ occurs from two divisors of $x$. For $t\mid x^2$, write $t=d_1(x/d_2)$ with $d_1,d_2\mid x$; then $t/x=d_1/d_2$. The Type II target $t\equiv-x$ therefore corresponds to $-1\in\mathcal Q(x)$, and the Type I target $t\equiv-1/4$ corresponds to $-p^{-1}\in\mathcal Q(x)$ because $p\equiv4x\pmod m$. The set $\mathcal Q(x)$ is closed under inversion, so meeting $-p^{-1}$ is equivalent to meeting $-p$; this proves the exact success criterion. If the shift fails, $\mathcal Q(x)$ omits $-1$, so $H<G$. By definition, $\overline{\mathcal Q}(x)$ has trivial stabilizer in $G/H$. The image of each progression has $\min(2e_q+1,d_q)$ elements. Kneser's theorem in $G/H$ gives the left inequality in (QK), while the $r_H$ distinct absent target cosets give the right inequality. $\square$

**Two-prime quotient-trap corollary.** Suppose $x=q^e r$ for distinct primes $q,r\nmid m$. Let $H=\langle q\bmod m\rangle<G$, assume $2e+1\ge|H|$, and put $z=rH\in G/H$. If $\operatorname{ord}(z)\ge4$ and

$$
\{-H,-pH,-p^{-1}H\}\cap\{H,z,z^{-1}\}=\varnothing,
\tag{T}
$$

then shift $s$ fails. Indeed, the $q$-progression fills $H$, so $\overline{\mathcal Q}(x)=\{H,z,z^{-1}\}$. This three-element set has trivial stabilizer: a nontrivial translation stabilizer would have order $3$ and make the set a coset of a subgroup of order $3$, forcing $\operatorname{ord}(z)=3$. Thus $H$ is the actual stabilizer of the full ratio set, and (T) plus the exact criterion proves failure. The target-coset disjointness is essential; a proper stabilizer alone is not sufficient.

**Finite quotient classification (computed; not proof).** An independent standard-library implementation classified all fixed-shift failures for residual primes $p<10^6$ and $1\le s\le20$ with $4s+3<p$. It processed 4,540 residual primes and 49,048 failing prime-shift pairs, computing $|K|$, the actual stabilizer and quotient index, quotient product, target cosets, and factor-coset orders in each case. The results aggregate into 1,154 coarse invariant profiles across moduli $m=7,11,\ldots,83$. The checker also verifies the divisor/ratio criterion and both sides of the quotient Kneser bound for every case. This finite computation is an implementation cross-check only; it proves no general statement or full classification of obstruction moduli. Reproduction data and hashes are in [the manifest](data/MANIFEST.json); the profile output is [ratio_quotient_failures_1e6.json](review/data/ratio_quotient_failures_1e6.json).

The exact quotient theorem and two-prime quotient-trap corollary are **proved here and independently reviewed**; see [the review report](review/review_ratio_quotient.md). The exact ratio-set criterion is already known (Bradford 2024; Dahan 2026a, Theorem 2.6 and Corollary 2.7), and Dahan 2026b, Theorem 2.10(c), gives the prime-shift specialization and its three-coset consequence. No novelty is claimed for the exact criterion or for Kneser's theorem; priority for the general-modulus formulation and corollary remains undetermined.

**Proposition (comparison with Dahan 2026b, Theorem 2.10(c)).** On Dahan's common domain, let $n$ denote the residual prime, $m$ the prime shift modulus, $x=(n+m)/4$, and $\mathcal Q(x)$ the ratio set above. The exact fixed-shift criterion is

$$
\mathcal Q(x)\cap\{-1,-n,-n^{-1}\}\ne\varnothing.
$$

The target $-n$ is redundant because $\mathcal Q(x)=\mathcal Q(x)^{-1}$. The repository's Kneser test (K) implies this exact criterion: (K) implies $B=K$, so some Type I divisor has residue $-1/4$, hence $-n^{-1}\in\mathcal Q(x)$. The reverse implication is false, even on Dahan's prime-shift domain.

For an explicit counterexample, take $n=409$, $m=59$, $s=14$, and $x=117=3^2\cdot13$. We have $n\equiv1\pmod{24}$ and $(n+3)/4=103$ is prime with $103\equiv1\pmod3$, so $n$ is residual. Also $m$ is prime, $m\equiv3\pmod4$, and $n>m$. Reciprocity gives

$$
\left(\frac{m}{n}\right)=\left(\frac{n}{m}\right)
=\left(\frac{-4}{59}\right)=-1,
$$

so this is in Dahan's set of nonresidue prime shifts. Since $x\equiv-1\pmod{59}$, the divisor-ratio choice $d_1=1,d_2=x$ gives $-1\in\mathcal Q(x)$; Dahan's criterion says the shift succeeds (equivalently, the Type II divisor $t=1$ works). In contrast, the Jacobi kernel $K$ modulo $59$ has prime order $29$, so the only proper subgroup is $\{1\}$. With $q_0=13$, the Kneser product is $B=\{1,3,9,27,22\}$, and the left side of (K) at $\{1\}$ is $4<28$. Thus Dahan success does not imply (K).

Consequently, on the common domain, the repository test is a **strict sufficient subcriterion** of Dahan's exact success criterion. The repository test also allows composite $m$, beyond the stated scope of Theorem 2.10(c), but this broader scope alone does not establish novelty. The comparison proposition is **proved here and independently reviewed**; priority for (K) remains **undetermined**.

When $m=2r+1$ is a safe prime, $K$ has prime order $r$, so (K') has only the trivial-subgroup check. For a factor $q\not\equiv\pm1\pmod m$, its image in $K$ has order $r$. In (K'), its contribution is at least $\min(e_q,r-1)$, except that the distinguished $q_0$ contributes at least $\min(e_{q_0},r)-1$; if $q_0\equiv-1\pmod m$, it contributes $0$ and is excluded from $\Omega_m$. Thus $\Omega_m(x)\ge r$ forces the sum in (K') to be at least $r-1$, recovering Theorem 5. For non-safe moduli, (K') makes the relevant subgroup orders explicit; it is a sufficient criterion, not a necessary condition for shift success.

**Why $m=31$ fails the $\Omega_m$ threshold.** Here the Jacobi kernel $K$ has order $15$, and $H=\langle2\rangle=\{1,2,4,8,16\}$ has order $5$ because $2$ has order $5$ modulo $31$. Thus $K/H$ has order $3$. For $x=2^{14}q_0$ with $q_0=179$ or $347$, the factor $2$ is a Jacobi residue and $q_0$ is a Jacobi nonresidue. The distinguished factor has exponent one, so $B_{q_0}=\{1\}$, while $B_2=\{2^j:0\le j\le28\}=H$. Hence the restricted Type I product is $B=H$. The normalized Type I target $q_0^{-1}(-1/4)$ is $10$ for $q_0=179$ and $9$ for $q_0=347$, both outside $H$. This is why that Type I subfamily misses the target. For the full ratio set, the same $H$ is the actual stabilizer, $[G:H]=6$, and $\overline{\mathcal Q}(x)=\{H,179H,179^{-1}H\}$ (or $\{H,347H,347^{-1}H\}$); each has three elements. The three target cosets are distinct and disjoint from this set, and the bound (QK) is sharp: the sum is $2=[G:H]-4$. The full divisor residues of $x^2$ modulo $31$ are

$$
\{1,2,3,4,5,6,8,9,10,12,16,17,18,20,24\}.
$$

The Type I target is $23$ in both examples. The Type II target $-x$ is $19$ for $q_0=179$ and $28$ for $q_0=347$. All three targets are absent from the divisor-residue set, proving that both shifts fail despite $\Omega_{31}(x)=15$. The subgroup test identifies the obstruction, while the divisor-residue check—not failure of (K)—establishes failure.

**A smaller realized quotient obstruction.** The same two-prime quotient-trap theorem already occurs at $m=19$: $p=2473$ is residual, $s=4$, and $x=(p+19)/4=623=7\cdot89$. Here $K$ has order $9$, $H=\langle7\rangle=\{1,7,11\}$ has order $3$, and $K/H$ has order $3$. The factor $q_0=89\equiv13\pmod{19}$ is a Jacobi nonresidue, while $B_7=H$ and $B_{q_0}=\{1\}$, so $B=H$. In the full ratio set, $H$ is again the stabilizer, $[G:H]=6$, and the quotient product has representatives $\{1,2,10\}$, while the three target cosets have representatives $\{8,5,4\}$. The normalized Type I target is $q_0^{-1}(-1/4)\equiv4\notin H$; the Type II target is also $-x\equiv4\pmod{19}$, absent from the divisor residues of $x^2$, which are $\{1,5,7,10,11,13,15,16,17\}$. Thus the shift fails. This is the smallest modulus below $31$ with a realized nontrivial proper-stabilizer obstruction: $m=7,11$ have prime-order $K$, and at $m=15$ Theorem 2 makes any shift with a nonresidue factor succeed.

**The same quotient-trap theorem at $m=63$.** At $m=63$, $p=769$ is residual, $s=15$, and $x=208=2^4\cdot13$. Both $2$ and $13$ are Jacobi nonresidues modulo $63$. For the restricted Type I set with $q_0=13$, this gives $B_{13}=\{1\}$ and $B_2=\{1,4,16\}=\langle4\rangle$; hence $B=\langle4\rangle$ has order $3$, its stabilizer in the Jacobi kernel also has order $3$, and the quotient of that kernel has order $6$. The normalized Type I target is $13^{-1}(-1/4)\equiv23\pmod{63}$, outside $B$.

For the full ratio set, the stabilizer is different: $\mathcal Q(x)$ has stabilizer $H=\langle2\rangle$ of order $6$ in $G=(\mathbb Z/63)^*$, so $[G:H]=6$ and $\overline{\mathcal Q}(x)=\{H,13H,13^{-1}H\}$ has size $3$. The three target cosets $-1H$, $-769H$, and $-769^{-1}H$ are distinct and disjoint from it. Here $\operatorname{ord}_{G/H}(13H)=6$, so the left side of (QK) is $1+\min(2,5)=3$, exactly $[G:H]-3$. Equivalently, the Type II divisor target $-x\equiv44\pmod{63}$ is absent from the divisor residues of $x^2$. This is the first further realized example with the same full-ratio-set stabilizer mechanism in our scan of residual primes below $10^7$ and shifts at most $30$; the scan does not prove a global minimality statement.

**Which prime moduli admit the $2$-generated Jacobi-kernel mechanism?** For prime $m\equiv3\pmod4$, the exact condition for $\langle2\rangle\le K$ is $(2/m)=1$, and

$$
[\ K:\langle2\rangle\ ]=\frac{m-1}{2\,\operatorname{ord}_m(2)}.
$$

Thus $\langle2\rangle$ is a proper subgroup of $K$ exactly when $(2/m)=1$ and $\operatorname{ord}_m(2)<(m-1)/2$. This characterizes the specific $2$-generated subgroup mechanism for prime $m$; it is not a classification of all moduli or all ratio-set stabilizers. In particular, it does not apply to the $m=63$ full ratio-set stabilizer, because $2$ is a Jacobi nonresidue modulo $63$.

**Infinitely many obstruction moduli and factorizations, but not prime examples.** There are infinitely many prime moduli $m\equiv7\pmod{24}$ for which $2$ is both a square and a cube modulo $m$. Indeed, Chebotarev applied to the compositum of $\mathbb Q(\zeta_{24})$ and the splitting field $\mathbb Q(\zeta_3,\sqrt[3]{2})$ gives infinitely many primes whose Frobenius is $7$ on the cyclotomic factor and trivial on the latter splitting field; their intersection is $\mathbb Q(\zeta_3)$, so these conditions are compatible. Since $m\equiv7\pmod{24}$, the multiplicative group modulo $m$ is cyclic and $2$ is a sixth power. Hence $\operatorname{ord}_m(2)\mid(m-1)/6$, and $H=\langle2\rangle$ is a proper subgroup of the Jacobi kernel $K$ with index at least $3$.

Choose $k\in K\setminus H$, put $T=-1/4$, and choose a prime $q_0\equiv T k^{-1}\pmod m$ by Dirichlet. For any $e$ with $2e+1\ge\operatorname{ord}_m(2)$, the factorization $x=2^e q_0$ has restricted Type I product $B=H$ and misses $T$. In the full ratio quotient, $pH=q_0H$ and

$$
\overline{\mathcal Q}(x)=\{H,(-H)(kH)^{-1},(-H)(kH)\},\qquad
\{-H,-pH,-p^{-1}H\}=\{-H,k^{-1}H,kH\}.
$$

Because $K/H$ has odd order and $kH\ne H$, these target cosets are distinct and disjoint from $\overline{\mathcal Q}(x)$. Thus both shift targets are missed. This proves infinitely many moduli with factorization-level obstructions, not infinitely many residual prime counterexamples.

For fixed $m,k,e$, choose the residue of $q_0$ modulo $6m$ so that $q_0\equiv Tk^{-1}\pmod m$ and $p(q_0)=4\cdot2^eq_0-m\equiv1\pmod{24}$. This class is coprime to $6m$, so Dirichlet gives infinitely many prime $q_0$ in it. The two forms in the progression parameter $t$,

$$
q_0(t)=c+6mt,\qquad
p(t)=4\cdot2^e(c+6mt)-m,
$$

are locally admissible: modulo $2,3,m$ they are units by the chosen classes, and for any other prime at most two residue classes of $t$ are forbidden. Dirichlet proves that each form is prime infinitely often separately, but not simultaneously. Simultaneous primality is an admissible two-linear-form prime problem (a special case of the Hardy–Littlewood/Bateman–Horn or Dickson conjecture), which is not known in this generality and does not follow from Dirichlet or Schur. In addition, residuality requires every prime factor of

$$
\frac{p(q_0)+3}{4}=2^e q_0-s
$$

to be $1\pmod3$. This further half-dimensional sifted-value condition is not supplied by the prime-pair conjecture alone. Thus no unconditional infinite family of genuine residual-prime counterexamples follows from this construction.

**Independent review.** A separate referee verified the field intersection, compatible Frobenius, sixth-power conclusion, proper subgroup, target-coset construction, and Dirichlet step; see [review_infinite_obstruction_moduli.md](review/review_infinite_obstruction_moduli.md). Status: **PROVED HERE — REVIEWED** for infinitely many factorization-level obstruction moduli only. Genuine residual-prime infinitude remains open.

**The safe-prime hypothesis is needed for the $\Omega_m$ shortcut.** The $m=31$ examples show that merely requiring $\Omega_m(x)\ge(m-1)/2$ does not suffice when $(m-1)/2$ is composite. Criterion (K) replaces this count with checks against the subgroups generated by the prime-factor residue progressions.

**Computational check.** [`erdos_safe_prime_check.py`](erdos/erdos_safe_prime_check.py) `--limit 30000000 --smax 30` tests every residual prime in $[124,3\cdot10^7)$ (96724 primes) at every shift $s\le30$ with $m$ prime. It finds no counterexample to Theorem 5 for the safe primes $m=7,11,23,47,59,83,107$. It also finds the two failures above for $m=31$. The test has content only for $m=7$, $11$, and $23$. In this range, no $x$ with a nonresidue factor has $\Omega_m(x)\ge r$ for $m\ge47$, so the hypothesis of Theorem 5 is never met there. The referee's independent program found the same to $10^8$, with 11 failures of the $m=31$ kind. Output: [`data/erdos_safe_prime_check_3e7.json`](data/erdos_safe_prime_check_3e7.json).

## Density: upper bounds from the sieve

**Prior work.** Item 1 is Dahan 2026a, Prop 4.14 (v2). His counts of residual primes below $10^4,\dots,10^7$ (84, 606, 4540, 35750) agree with ours. Dahan 2026a, Thm 4.15, also shows that about $N(\log N)^{-3/2}$ primes $p\equiv1\pmod{24}$ fail shift 1 by Lemma 2. That set is not intersected with the residual primes. We did not find items 2 and 3 stated. They follow from the same standard sieve.

**Notation.** For $X\ge3$ let

$$
R(X)=\#\{p\le X:\ p\text{ residual}\},\qquad
N_{\{1\}}(X)=\#\{p\le X:\ p\text{ residual and shift }1\text{ fails}\},
$$

$$
N_{\{1,3\}}(X)=\#\{p\le X:\ p\text{ residual, and shifts }1\text{ and }3\text{ both fail}\}.
$$

Here "shift $s$ fails" means that $4/p=1/x+1/y+1/z$ has no solution in integers $y<z$ with $x=(p+3)/4+s$.

**Theorem 4.** There is an absolute constant $C$ such that, for all $X\ge3$,

1. $R(X)\le C\,X/(\log X)^{3/2}$;
2. $N_{\{1\}}(X)\le C\,X/(\log X)^{2}$;
3. $N_{\{1,3\}}(X)\le C\,X/(\log X)^{5/2}$.

The constant is effective: the proof uses the upper-bound sieve and the prime number theorem in progressions to the fixed moduli $3$, $7$ and $15$, all with effective constants. We have not computed $C$.

*Proof.* We prove item 3; items 1 and 2 drop conditions. Let $z=X^{1/10}$. For each prime $7<\ell\le z$, let $\Omega(\ell)$ be the set of residues modulo $\ell$ consisting of:

- $0$;
- $-3$, if $\ell\equiv2\pmod3$;
- $-7$, if $\left(\frac\ell7\right)=-1$;
- $-15$, if $\left(\frac\ell{15}\right)=-1$.

These residues are distinct, because $\ell\nmid3,7,15,4,8,12$. Let $p>z$ be a residual prime for which shifts 1 and 3 fail. Then $p\not\equiv0$. A prime $\ell\equiv2\pmod3$ does not divide $(p+3)/4$, and since $\ell$ is odd, it does not divide $p+3$. By Theorem 1, a nonresidue $\ell$ modulo $7$ does not divide $(p+7)/4$, and since $\ell$ is odd, it does not divide $p+7$. By Theorem 2, an $\ell$ with $\left(\frac\ell{15}\right)=-1$ does not divide $(p+15)/4$, nor, being odd, $p+15$. So $p$ avoids $\Omega(\ell)$ for every $7<\ell\le z$.

In sieve form, take $\mathcal A=\{n\le X\}$ and the primes $7<\ell\le z$. For squarefree $d$ composed of such primes, let $\omega(d)=\prod_{\ell\mid d}|\Omega(\ell)|$. By the Chinese remainder theorem, the number of $n\le X$ lying in $\Omega(\ell)$ modulo every $\ell\mid d$ is $X\omega(d)/d+R_d$ with $|R_d|\le\omega(d)$. The upper-bound sieve needs three hypotheses, in the notation of Halberstam and Richert, Ch. 2:

- $(\Omega_1)$: $|\Omega(\ell)|/\ell\le1-1/A$ for some constant $A$. This holds because $|\Omega(\ell)|\le4<\ell$.
- $(\Omega_2(\kappa))$ with $\kappa=5/2$: $\sum_{w\le\ell<z}|\Omega(\ell)|\log\ell/\ell\le\kappa\log(z/w)+O(1)$. This follows from the prime number theorem in progressions modulo $105$.
- $(R)$: $|R_d|\le\omega(d)$, which holds as computed above.

With these, Brun's or Selberg's upper-bound sieve shows that the number of $n\le X$ avoiding $\Omega(\ell)$ for all $7<\ell\le z$ is $\ll X\prod_{7<\ell\le z}\bigl(1-|\Omega(\ell)|/\ell\bigr)$, provided $z=X^{c}$ with $c$ small. Here $c=1/10$ suffices, since $\sum_{d\le z^2}3^{\nu(d)}\omega(d)\ll z^2(\log z)^{O(1)}$. See Halberstam and Richert, Ch. 2, or Friedlander and Iwaniec; we have not matched this to a specific theorem number. Each of the three extra conditions holds for exactly half of the reduced residue classes modulo $3$, $7$, or $15$. Mertens' theorem for arithmetic progressions therefore gives $\sum_{\ell\le z}|\Omega(\ell)|/\ell=\tfrac52\log\log z+O(1)$. So the product is $\asymp(\log z)^{-5/2}\asymp(\log X)^{-5/2}$. The at most $z$ primes $p\le z$ do not affect the bound. $\square$

The orders match the data closely. [`erdos_density_counts.py`](erdos/erdos_density_counts.py) gives:

| $X$ | residual primes | ratio to $X/(\log X)^{3/2}$ | shift 1 fails | ratio to $X/(\log X)^2$ | shifts 1 and 3 fail | ratio to $X/(\log X)^{5/2}$ |
|---:|---:|---:|---:|---:|---:|---:|
| $10^5$ | 606 | 0.237 | 131 | 0.174 | 90 | 0.405 |
| $10^6$ | 4540 | 0.233 | 989 | 0.189 | 605 | 0.429 |
| $10^7$ | 35750 | 0.231 | 7144 | 0.186 | 4122 | 0.430 |
| $10^8$ | 289372 | 0.229 | 54226 | 0.184 | 29171 | 0.425 |

**A matching lower bound, and what it would give.** Theorem 4 alone does not show that almost all residual primes succeed at shift $1$. That also needs the number of residual primes to be *at least* a constant times $X/(\log X)^{3/2}$. The data support this, with a ratio near $0.23$.

A route was found on 2026-12-13 (see [literature_connections.md](extra_info/literature_connections.md)). For a prime $p>3$, $p$ is residual if and only if $p=4(U^2+UV+V^2)-3$ for some coprime integers $U,V$.

*Proof of the equivalence.* An integer $a$ prime to $3$ is primitively represented by $U^2+UV+V^2$ exactly when every prime factor of $a$ is $\equiv1\pmod3$. Such a value with $\gcd(U,V)=1$ is always odd, since at least one of $U,V$ is odd. If $p=4a-3$ is a prime $>3$, then $a\equiv p\pmod3$, so $3\nmid a$. And $a$ odd with $a\equiv1\pmod3$ means $p\equiv1\pmod{24}$. $\square$

[`erdos_residual_form_check.py`](erdos/erdos_residual_form_check.py) confirms the equivalence below $10^7$. Both descriptions give the same 35750 primes; the output is in [`data/erdos_residual_form_check_1e7.json`](data/erdos_residual_form_check_1e7.json).

The lower bound needed here follows already from Proposition 3.8 of Fuchs, Hsu, Rickards, Schindler and Stange (FHRSS 2025), in the proof of their Theorem 1.1. Proposition 3.8 counts primes for which $(p-A)/B$ is squarefree outside $\{2,3\}$ and primitively represented by a form in the genus of $f$. Use $f=u^2+uv+v^2$, $D=-3$, $A=-3$, $B=4$, and no progression restriction ($\bar m=1$). The hypotheses $\gcd(A,B)=1$, $\gcd(a,2D)=1$, and $2\mid AB$ hold. The local-admissibility condition is also met: their Lemma 4.1 has no exceptional case when $2\mid AB$. The form of discriminant $-3$ has class number one, so its genus consists only of $f$. The residual-prime/form equivalence above therefore shows that every prime counted by Proposition 3.8, apart from at most finitely many small primes, is residual. In particular, $R(X)\gg X/(\log X)^{3/2}$. This route does not use FHRSS Theorem 3.9, whose discussion says the bounded-exponent extension is not proved there. Dahan uses FHRSS Theorem 1.1 for discriminant $-7$ in his Theorem 4.15.

> **Conditional; application and deduction reviewed.** An independent audit checked the specialization, local admissibility, inclusion in the residual set, and the logical dependency chain for FHRSS Proposition 3.8. The external analytic proof of the proposition, including its half-dimensional sieve input, has not been independently reconstructed. The claim below assumes that proposition as stated.

**Corollary 3.** Assume [FHRSS 2025, Proposition 3.8], which appears in an unrefereed preprint. Then $R(X)\asymp X/(\log X)^{3/2}$, and

$$
\frac{N_{\{1\}}(X)}{R(X)}=O\!\left((\log X)^{-1/2}\right),\qquad
\frac{N_{\{1,3\}}(X)}{R(X)}=O\!\left((\log X)^{-1}\right).
$$

In particular, almost all residual primes succeed at shift $1$.

*Proof.* The lower bound above and Theorem 4.1 give $R(X)\asymp X/(\log X)^{3/2}$. Divide Theorem 4.2 and Theorem 4.3 by this lower bound. $\square$

**Dependency-chain audit.** Proposition 3.8 is obtained from FHRSS Lemma 3.1 (removing nonsquarefree values), Lemma 3.2 (bounding the square-divisor contribution using Iwaniec's Theorem 1), and Proposition 3.7 (the half-dimensional lower sieve). Proposition 3.7 uses Lemma 3.6, the level-of-distribution calculation in §3.4, and Iwaniec's half-dimensional sieve theorem; its local pair is supplied by FHRSS Lemma 4.1 and the genus criterion in Theorem 2.4. For our parameters the local data can be chosen explicitly: $d=1$, $Q=3$, and $L\equiv1\pmod3$, so $L=1$ and $\gcd(BdL+A,QBd)=\gcd(1,12)=1$. At $2$, $D=-3\equiv1\pmod4$ gives the table row with $\tau=1$; at $3$, $\theta_3=1$ and exponent $\varepsilon_3=0$ give $\tau=3$ and the admissible class $L\equiv a d_3\equiv1\pmod3$. The exceptional local cases do not apply.

The two prime sets in the sieve must be distinguished: prime factors of the auxiliary integer $m$ belong to $\mathcal P=\{q:(-3/q)=1\}$, hence $q\equiv1\pmod3$; the sieve primes are $\mathscr P=\{\ell:(-3/\ell)=-1\}$, hence $\ell\equiv2\pmod3$, with weighted density $1/2$. The fixed modulus in the level calculation is $QBd\bar m=12$; with fixed $Z$, all extra factors are fixed, so the stated logarithmic level condition holds for sufficiently large $N$. The squarefree error bound is summable with any fixed $0<\epsilon<1$, after which $Z$ is chosen large and $N$ tends to infinity.

For the inclusion, primitive values of $u^2+uv+v^2$ are odd and have no prime factor $q\equiv2\pmod3$; if $3\mid n=(p+3)/4$, then $3\mid p$, impossible for the prime $p$ here. Hence every such counted $n$ has only prime factors $1\pmod3$ and $p=4n-3\equiv1\pmod{24}$. Conversely, the norm form has class number one and every residual $n$ is primitively represented, though Proposition 3.8 only needs to count its squarefree-outside-$\{2,3\}$ subset.

No missing parameter or local hypothesis was found. The conditional deduction is reviewed, while FHRSS's external analytic proposition remains an assumption from an unrefereed preprint and its proof has not been independently reconstructed. Thus Corollary 3 is **conditional on FHRSS Proposition 3.8**, not an unconditional project theorem. The predicted decay $(\log X)^{-1/2}$ fits the slow fall in the shift-1 failure share, from $21.6\%$ to $18.7\%$.

## A general law for several shifts

Theorems 1–5 treat one shift at a time. This section asks how the set of residual primes that defeat *several* shifts shrinks, as each shift is added.

**Notation.** Write $m_s=4s+3$. For a finite set $S$ of shifts, let

$$
N_S(X)=\#\{p\le X:\ p\text{ residual},\ m_s<p\text{ and shift }s\text{ fails, for every }s\in S\},
$$

and let $L_S(X)$ count those residual $p\le X$ for which, for every $s\in S$, the failure is forced by Lemma 2. That is, every prime factor $q$ of $(p+m_s)/4$ has $\left(\frac q{m_s}\right)=1$. If $m_s<p$ for every $s\in S$, such a $p$ fails every shift in $S$ by Lemma 2. So $L_S(X)\le N_S(X)+O_S(1)$, the $O_S(1)$ counting residual $p\le\max_{s\in S}m_s$. Call a shift $s$ **tame** if $s=3$ or $m_s$ is a safe prime. The tame shifts begin $s=1,2,3,5,11,14,20,26,41,44$.

**Theorem 6.**

- **(a)** For every finite set $S$ of shifts $s\ge1$, $L_S(X)\ll_S X/(\log X)^{3/2+|S|/2}$.
- **(b)** If every shift in $S$ is tame, then $N_S(X)\ll_S X/(\log X)^{3/2+|S|/2}$.

The implied constants depend only on $S$ and are effective.

The restriction $s\ge1$ is needed in (a): for $s=0$, $m_0=3$ and the condition defining $L_{\{0\}}$ is residuality itself, so $L_{\{0\}}(X)=R(X)$. Part (b) is unaffected, since $s=0$ is not tame.

**Sieve lemma (Selberg's upper bound).** Let $\mathcal A$ be a finite set of integers and $\mathcal P$ a finite set of primes. For $\ell\in\mathcal P$ let $\Omega(\ell)$ be a set of residues with $|\Omega(\ell)|\le\ell/2$, and suppose that $\sum_{\ell\in\mathcal P,\,w\le\ell<z}|\Omega(\ell)|\log\ell/\ell\le\kappa\log(z/w)+A$ for $2\le w\le z$. For squarefree $e$ composed of primes of $\mathcal P$, suppose the number of $n\in\mathcal A$ lying in $\Omega(\ell)$ modulo every $\ell\mid e$ is $Y\omega(e)/e+R_e$, where $\omega(e)=\prod_{\ell\mid e}|\Omega(\ell)|$. Then the number of $n\in\mathcal A$ avoiding $\Omega(\ell)$ modulo every $\ell\in\mathcal P$, $\ell\le z$, is at most

$$
C(\kappa,A)\,Y\prod_{\ell\in\mathcal P,\ \ell\le z}\Bigl(1-\frac{|\Omega(\ell)|}{\ell}\Bigr)+\sum_{e<z^2,\ e\mid P(z)}3^{\nu(e)}|R_e|,
$$

with $C(\kappa,A)$ effective. This is Selberg's $\Lambda^2$ sieve together with the standard lower bound for $G(z)$ (Halberstam and Richert, Chs. 3–4; the chapter and theorem numbers have not yet been checked against the book).

*Proof.* If $S=\varnothing$, then $L_\varnothing(X)=N_\varnothing(X)=R(X)$ by the vacuous convention, and both claims follow from Theorem 4.1. Suppose $S\ne\varnothing$. For part (a), the finitely many residual primes $p\le\max_{s\in S}m_s$ are absorbed into the implied constant; for larger $p$, the shift moduli are all below $p$. Let $L=4\max_{s\in S}m_s$, and let $z=X^{\delta}$ with $\delta=1/(2K_S+6)$, where $K_S$ is the sum of $r_s=(m_s-1)/2$ over the $s\in S$ for which $m_s$ is a safe prime ($K_S=0$ if there are none). Then $\delta(K+3)\le1/2$ for every assignment $\tau$ below. For $X\le L^{1/\delta}$ the bound is trivial. We sieve by the primes $L<\ell\le z$. For such $\ell$, the residues $0$, $-3$, and $-m_s$ for $s\in S$ are pairwise distinct modulo $\ell$, since their differences $3$, $m_s$, $4s$, and $4(s-t)$ are nonzero and smaller than $\ell$. Write $\chi_s$ for the Jacobi symbol modulo $m_s$. It is a real nonprincipal character, because $m_s\equiv3\pmod4$ is not a square, so $\chi_s(\ell)=-1$ for exactly half of the reduced classes modulo $m_s$.

Fix a residual prime $p>z$, and suppose every shift in $S$ fails. By Lemma 2 and Theorem 2, and for safe primes by Theorem 5, each $s\in S$ satisfies at least one of the following, with $x_s=(p+m_s)/4$:

- **(A)** every prime factor $q$ of $x_s$ has $\chi_s(q)=1$. This is always the case for $s=3$, by Theorem 2, and is the definition of the set counted by $L_S$.
- **(B)** $m_s$ is a safe prime, $m_s=2r_s+1$, and $\Omega_{m_s}(x_s)<r_s$. That is, $x_s$ has fewer than $r_s$ prime factors $\not\equiv\pm1\pmod{m_s}$, counted with multiplicity.

So $N_S(X)\le z+\sum_\tau N_\tau(X)$, where $\tau$ runs over the choices of (A) or (B) for each $s$, with (A) forced for $s=3$, and $N_\tau(X)$ counts residual $z<p\le X$ such that each $s\in S$ satisfies the alternative assigned by $\tau$. For (a), take only the all-(A) choice.

Fix $\tau$, and let $B_\tau$ be the set of shifts assigned (B). For a prime $\ell$, define $\Omega_\tau(\ell)$ to contain:

- $0$;
- $-3$ if $\ell\equiv2\pmod3$;
- $-m_s$ if $s\notin B_\tau$ and $\chi_s(\ell)=-1$;
- $-m_s$ if $s\in B_\tau$ and $\ell\not\equiv\pm1\pmod{m_s}$.

Exactly as in Theorem 4, $p$ avoids $\Omega_\tau(\ell)$ modulo every $\ell\in(L,z]$, with one exception. For $s\in B_\tau$, the set $E_s$ of primes $\ell\in(L,z]$ with $\ell\not\equiv\pm1\pmod{m_s}$ and $\ell\mid x_s$ may be nonempty, but has fewer than $r_s$ elements. Since $\ell$ is odd and greater than $L$, a prime cannot divide two different $p+m_s$, so the sets $E_s$ are disjoint.

Fix such sets $E=(E_s)$ and put $d_E=\prod_s\prod_{\ell\in E_s}\ell\le z^{K}$, where $K=\sum_{s\in B_\tau}r_s$. Then $p\equiv-m_s\pmod\ell$ for $\ell\in E_s$, so $p$ lies in one class $c_E$ modulo $d_E$, and $p$ avoids $\Omega_\tau(\ell)$ for every $\ell\in(L,z]$ not dividing $d_E$.

Apply the sieve lemma above to $\mathcal A_E=\{n\le X:\ n\equiv c_E\pmod{d_E}\}$, with the primes $L<\ell\le z$ that do not divide $d_E$. For squarefree $e$ made of such primes, the count in the relevant classes is $X\omega(e)/(d_Ee)+O(\omega(e))$. For each $E$ the remainder terms total $\ll z^2(\log z)^{O(1)}$. There are at most $(\pi(z)+1)^{K}\le z^{K}$ choices of $E$, so over all $E$ the remainders contribute $\ll z^{K+2}(\log z)^{O(1)}\le X^{1/2}$ once $\delta(K+3)\le1/2$, which is negligible. For each $E$ the main term gives

$$
\#\{p\in\mathcal A_E\text{ surviving}\}\ll_S\frac X{d_E}\prod_{L<\ell\le z}\Bigl(1-\frac{|\Omega_\tau(\ell)|}{\ell}\Bigr)\prod_{\ell\mid d_E}\Bigl(1-\frac{|\Omega_\tau(\ell)|}{\ell}\Bigr)^{-1}.
$$

The last product is at most $2^{K}$, because $|\Omega_\tau(\ell)|\le2+|S|<\ell/2$. By the prime number theorem in progressions modulo $3\prod_sm_s$, the average of $|\Omega_\tau(\ell)|$ over primes is

$$
\kappa_\tau=1+\tfrac12+\sum_{s\notin B_\tau}\tfrac12+\sum_{s\in B_\tau}\Bigl(1-\tfrac2{m_s-1}\Bigr).
$$

So the first product is $\asymp_S(\log X)^{-\kappa_\tau}$. Summing over $E$ gives a factor $\sum_E1/d_E\le\prod_{s\in B_\tau}\bigl(\sum_{k<r_s}(\sum_{\ell\le z}1/\ell)^k\bigr)\ll_S(\log\log X)^{K}$. Hence $N_\tau(X)\ll_SX(\log\log X)^{K}(\log X)^{-\kappa_\tau}$.

If $B_\tau$ is empty, then $K$ can be taken to be $0$ and $\kappa_\tau=\tfrac32+\tfrac{|S|}2$. Otherwise each $s\in B_\tau$ has $m_s\ge7$, so it contributes $1-\tfrac2{m_s-1}\ge\tfrac23=\tfrac12+\tfrac16$. Then $\kappa_\tau\ge\tfrac32+\tfrac{|S|}2+\tfrac16$, and the factor $(\log\log X)^{K}$ is absorbed. $\square$

**Prior work and review.** Part (a) uses the same mechanism as Dahan 2026a, Thm 4.3: each independent quadratic-character condition adds $\tfrac12$ to the sieve dimension. His Thm 4.3 bounds primes $p\equiv1\pmod{24}$ without our residual condition, which is why his exponent is $1+|P|/2$ and ours is $\tfrac32+|S|/2$. We count (a) as **rediscovered in substance**. Part (b) counts *actual* failures, including exponent failures, for tame shifts, using Theorems 2 and 5. It is **apparently original**. The written referee report is [review_theorem6.md](review/review_theorem6.md) (2026-12-13). Its independent program reproduces all 84 counts in the table below. An earlier "reviewed" label had no written report behind it. The report found part (b) correct and part (a) correct for shifts $s\ge1$, and it required five fixes, all now applied above:
- restrict (a) to $s\ge1$;
- $L_S\le N_S+O_S(1)$;
- state the sieve lemma;
- sum the remainders over $E$;
- define $K$, $\delta$ and $N_\tau$.

With these fixes the conclusion is **reviewed**.

**Answer to "what does one more shift buy?"** Each tame shift added to $S$ lowers the upper bound by a factor $(\log X)^{-1/2}$. Theorem 4 is the case $S=\{1\}$ or $\{1,3\}$. Shift 2 now fits too: $N_{\{1,2,3\}}(X)\ll X/(\log X)^3$. Theorem 4's sieve did not treat the exceptional case (b) of Theorem 3. The exceptional-set decomposition above does: for shift 2 the $\Omega$-budget comes from Theorem 3(b) itself ($\Omega_{11}(x_2)\le3$), and Theorem 5 supplies it for the other safe-prime shifts.

**Computation.** [`erdos_joint_failures.py`](erdos/erdos_joint_failures.py) tests every shift in $\{1,2,3,5,11\}$ for every residual prime $p<10^8$. Lemma 1 needs $m_s<p$, and the largest modulus here is $m_{11}=47$, which is below the smallest residual prime, $73$. Output: [`data/erdos_joint_failures_1e8.json`](data/erdos_joint_failures_1e8.json).

| $S$ | $N_S(10^8)$ | $L_S(10^8)$ | $\tfrac32+\tfrac{\lvert S\rvert}2$ | $N_S/(X/(\log X)^{\alpha})$ at $10^6,10^7,10^8$ | fitted exponent, $10^6\to10^8$ |
|---|---:|---:|---:|---|---:|
| $\{1\}$ | 54226 | 54226 | 2 | 0.189, 0.186, 0.184 | 2.09 |
| $\{2\}$ | 88571 | 76220 | 2 | 0.318, 0.311, 0.301 | 2.19 |
| $\{3\}$ | 87425 | 87425 | 2 | 0.301, 0.301, 0.297 | 2.05 |
| $\{5\}$ | 75443 | 72557 | 2 | 0.267, 0.262, 0.256 | 2.14 |
| $\{1,2\}$ | 18868 | 16813 | 2.5 | 0.280, 0.280, 0.275 | 2.57 |
| $\{1,3\}$ | 29171 | 29171 | 2.5 | 0.429, 0.430, 0.425 | 2.54 |
| $\{2,3\}$ | 27841 | 24778 | 2.5 | 0.416, 0.420, 0.406 | 2.59 |
| $\{1,2,3\}$ | 11250 | 10005 | 3 | 0.701, 0.725, 0.703 | 2.99 |
| $\{1,2,3,5\}$ | 3709 | 3131 | 3.5 | 0.961, 1.017, 0.995 | 3.38 |
| $\{1,2,3,5,11\}$ | 1247 | 896 | 4 | 1.567, 1.370, 1.436 | 4.30 |

The fitted exponents follow $\tfrac32+\tfrac{|S|}2$ to within about $0.3$. Three decades of $X$ cannot separate exponents more finely than that, because lower-order factors such as powers of $\log\log X$ move them by similar amounts. So the data are *consistent* with Theorem 6 being sharp; they do not prove it.

**Correlations, computed only.** The share of residual primes failing all of $S$, divided by the product of the single-shift shares, is $1.04$ for $\{2,3\}$, $1.78$ for $\{1,3\}$ and $2.24$ for $\{1,2,3\}$ at $10^8$. For these sets it changes little between $10^7$ and $10^8$. For others it still drifts: $1.090, 1.122, 1.137$ for $\{1,2\}$, and $2.53, 2.76, 2.84$ for $\{1,2,3,5\}$, at $10^6, 10^7, 10^8$. This is consistent with Conjecture A, under which the dependence affects only the constant. But Theorem 6 is an upper bound, and three decades of $X$ cannot separate a constant from a slowly varying factor. Finite-range exponent fits can also sit well below the sieve exponent: for $L_{\{1,4,7\}}$ and $L_{\{4,6,7,10\}}$ they are $2.39$ and $2.62$ from $10^7$ to $10^8$, against $3$ and $3.5$ (computed in [review_theorem6.md](review/review_theorem6.md)).

There is a concrete shared local mechanism for shifts 1 and 3. If $7\mid x_3$, then $p\equiv6\pmod7$ and $x_1\equiv5\pmod7$, a nonresidue, so shift 1 succeeds by Theorem 1; also $(7/15)=-1$, so the factor $7\mid x_3$ makes shift 3 succeed by Theorem 2. Thus this progression is excluded from both failure events. It is a rigorous source of dependence, but by itself does not prove the sign or size of the full covariance. The singular-series model of "Is the 5/2 exponent sharp?" now computes the constant $C_{\{1,3\}}$ from local densities. Its predicted correlation ratio, $1.785$, matches the observed $1.781$ at $10^8$. That is a HEURISTIC prediction checked by computation, not a proof.

**Pairwise scan.** A separate run counts all 45 pairs among shifts $1$–$10$ for the 289372 residual primes below $10^8$. For every pair, the output records the joint-failure share divided by the product of the single-failure shares. At that endpoint, the ratio ranges from $0.893$ for $\{1,7\}$ to $1.781$ for $\{1,3\}$. This is a finite-range diagnostic, not evidence that the pairs are asymptotically independent. The all-pairs output is [`data/erdos_pair_failures_1e8.json`](data/erdos_pair_failures_1e8.json). A focused computation gives $N_{\{1,2,3\}}(10^8)=11250$ and a corresponding three-way ratio of $2.244$; see [`data/erdos_triple_failures_123_1e8.json`](data/erdos_triple_failures_123_1e8.json). These calculations do not establish the sieve exponent or a limiting correlation constant.

**First simultaneous quotient constraints: shifts 1 and 5.** Let
\[
a=(p+3)/4,\qquad x_1=a+1=(p+7)/4,\qquad
x_5=a+5=(p+23)/4=x_1+4.
\]
For any shifts $u,v$, $x_v-x_u=v-u$ and
\(\gcd(x_u,x_v)=\gcd(x_u,v-u)\); for this pair the moduli $7,23$ are
coprime and the shifted quantities share no odd prime factor.

**Proposition (proved here; independently reviewed on 2026-12-13).** If a residual prime
$p>23$ lies in $E_{\{1,5\}}$, then:

1. Shift 1 fails exactly when every prime factor of $x_1$ is a quadratic
   residue modulo $7$. Since $p\equiv1\pmod{24}$, $x_1\equiv2\pmod6$ and
   $x_5\equiv0\pmod6$. In particular, $2\mid x_1,x_5$, $3\mid x_5$, and
   \[
   \mathcal Q_1(x_1)=H_1=K_7,
   \qquad |H_1|=3,\qquad [G_1:H_1]=2.
   \]
   Indeed, all factors put $\mathcal Q_1$ inside the order-three square
   subgroup, while the $2$-progression with $v_2(x_1)\ge1$ fills it. Thus
   $p$ is a quadratic residue modulo $7$, and all three target cosets are
   the absent nontrivial coset of $G_1/H_1$.
2. Shift 5 fails exactly when
   \[
   \mathcal Q_5(x_5)\cap\{-1,-p,-p^{-1}\}=\varnothing\pmod{23}.
   \]
   The reviewed safe-prime criterion for $m_5=23=2\cdot11+1$ further implies
   the necessary alternative: either every prime factor of $x_5$ is a
   quadratic residue modulo $23$, or $x_5$ has a nonresidue factor and
   \(\Omega_{23}(x_5)\le10\). In the all-residue branch, $p$ is a quadratic
   residue modulo $23$ as well.
3. Since $\gcd(x_1,x_5)=\gcd(x_1,4)$ and both are even, this gcd is $2$ or
   $4$; the only possible common prime factor is $2$. The forced factor
   $2$ is a residue modulo both $7$ and $23$, and the forced factor $3$ of
   $x_5$ is a residue modulo $23$.

The residue constraints in the all-residue branch are locally compatible
(for example, $p\equiv1\pmod{24\cdot7\cdot23}$); this does not establish
residuality or factor-wise character conditions. No cross-modulus argument
currently rules out either branch.

**Computed profile, not proof.** The exact classifier processed all 4,540
residual primes below $10^6$ and found 350 in $E_{\{1,5\}}$, matching the
existing pair-count output. Of these, 335 have all factors of $x_5$ quadratic
residues modulo $23$; 15 have a nonresidue factor and
\(\Omega_{23}(x_5)<11\). The detailed rows record both factorizations,
characters, stabilizers, quotient products, target cosets, and factor-coset
orders, grouped into 13 coarse profiles:
[pair obstruction data](review/data/pair_obstructions_15_1e6.json);
[reproduction manifest](data/MANIFEST.json).
The exceptional branch really occurs: $p=21841$ is prime, \(p\equiv1\pmod{24}\),
and residual since \((p+3)/4=5461=43\cdot127\), with both factors
\(1\pmod3\). It has
\[
x_1=5462=2\cdot2731,\qquad x_5=5466=2\cdot3\cdot911.
\]
The factors of $x_1$ are prime residues modulo $7$; modulo $23$, $911$ is a
prime nonresidue and \(\Omega_{23}(x_5)=3\). Directly,
\(\mathcal Q_5(x_5)=\{1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,19,20,21\}\)
and the targets are \(\{9,18,22\}\). This disproves the tempting strengthening
that pair failure forces every factor of $x_5$ to be a residue modulo $23$.
The computation is finite evidence only.

**The 15-case branch profile.** In the exact scan below $10^6$, all 15
nonresidue/exponent cases share this computed pattern:

- $v_2(x_1)=v_2(x_5)=1$, so $p\equiv1\pmod{16}$;
- $\Omega_{23}(x_5)=3$, with exactly one prime factor a nonresidue modulo
  $23$; the other two counted factors are $2$ and $3$;
- the actual shift-5 stabilizer is trivial, so the quotient index is $22$;
- the shift-5 ratio set has $19$ of the $22$ quotient classes and misses
  exactly the three target classes;
- the factor images of $2$ and $3$ have order $11$, and the unique
  nonresidue factor has order $22$;
- $p\bmod23$ is $5$ or $14$; together with $p\equiv1\pmod{16}$ this gives
  $p\bmod368\in\{97,129\}$.

Fourteen $x_5$ values have three distinct prime factors. The remaining one is
$x_5=23406=2\cdot3\cdot47\cdot83$, where $47\equiv1\pmod{23}$ contributes
order $1$ and $83$ is the order-$22$ nonresidue. Every row, including the
full $x_1,x_5$ prime factorizations, both moduli's characters, quotient sets,
target classes, orders, valuations, and $p\bmod16,161,368$, is recorded in the
JSON output. This common pattern is a **finite observation**, not a theorem.

The immediate sharpening $\Omega_{23}(x_5)\le3$ is false. The $10^8$ scan
contains, for example,
\[
p=1{,}556{,}641,\quad x_1=389162=2\cdot194581,\quad
x_5=389166=2\cdot3\cdot37\cdot1753,
\]
and
\[
p=7{,}071{,}121,\quad x_1=1767782=2\cdot29^2\cdot1051,\quad
x_5=1767786=2\cdot3\cdot37\cdot7963.
\]
Both are residual primes and pair failures in the nonresidue/exponent branch,
with $\Omega_{23}(x_5)=4$. Thus the finite profile suggests concentration
near $3$ but cannot replace the reviewed bound $\le10$.

**Scale-up, computed only.** The classifier was run at $10^7$ and $10^8$.

| Limit | Residual primes | $E_{\{1,5\}}$ | Shift 5 all factors QR mod 23 | NR/exponent branch | Coarse pair profiles |
|---:|---:|---:|---:|---:|---:|
| $10^6$ | 4,540 | 350 | 335 | 15 | 13 |
| $10^7$ | 35,750 | 2,353 | 2,256 | 97 | 24 |
| $10^8$ | 289,372 | 16,558 | 15,936 | 622 | 37 |

At $10^8$, all 622 exceptional-branch examples still have
$v_2(x_1)=v_2(x_5)=1$; 588 have $\Omega_{23}=3$ and one nonresidue factor,
while 34 have $\Omega_{23}=4$ and two nonresidue factors. Their shift-5
quotient signatures are respectively $(|H|,[G:H],|\overline{\mathcal Q}|,
r_H)=(1,22,19,3)$ and $(1,22,21,1)$. No example with
$\Omega_{23}\ge5$ occurred. The complete row sets are
[pair data below $10^7$](review/data/pair_obstructions_15_1e7.json) and
[pair data below $10^8$](review/data/pair_obstructions_15_1e8.json).
The outputs record Python, platform, runtime, command, and randomness status;
the manifest records file and script hashes. These are all **COMPUTED ONLY**.

**Compatibility matrix at the reviewed necessary-structure level.** Shift 1
has one exact obstruction type: $\mathcal Q_1(x_1)=K_7$, equivalently every
prime factor of $x_1$ is a square modulo $7$. Shift 5 has the reviewed
alternatives below. No cell is proved impossible.

| Shift-1 obstruction | Shift-5 all factors QR mod 23 | Shift-5 NR factor and $\Omega_{23}\le10$ |
|---|---|---|
| $\mathcal Q_1=K_7$ | **PROVED POSSIBLE:** $p=1129$, with $x_1=284=2^2\cdot71$ and $x_5=288=2^5\cdot3^2$ | **PROVED POSSIBLE:** $p=21841$, with $x_1=5462=2\cdot2731$ and $x_5=5466=2\cdot3\cdot911$ |

For $p=1129$, $p$ is residual, the listed factors meet both residue
conditions, $p\\equiv1\\pmod7$ and $\\mathcal Q_7(x_1)=K_7=\\{1,2,4\\}$,
while the target set modulo $7$ is $\\{6\\}$. Modulo $23$,
$\\mathcal Q_{23}(x_5)=K_{23}$ (order $11$), while the targets are
$\\{22,21,11\\}$. For $p=21841$, the shift-5 ratio set is
$\{1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,19,20,21\}$, while its target
classes are $\{9,18,22\}$; shift 1 misses its target class $6$ modulo $7$.
Thus both necessary shift-5 alternatives genuinely coexist with shift-1
failure. These are explicit verified witnesses, not parameterized
constructions. There is no PROVED IMPOSSIBLE cell and no theorem that the
two branches are incompatible.

**Cross-shift arithmetic.** Write $a=(p+3)/4$, so $x_1=a+1$,
$x_5=a+5=x_1+4$, and $x_7=a+7=x_1+6$. For prime residual $p$, $a\equiv1$
and $x_1\equiv2\pmod3$, so $3\mid x_5$ and $3\nmid x_1x_7$. For any
shifts $u,v$,
\[
\gcd(x_u,x_v)=\gcd(x_u,v-u).
\]
Consequently $\gcd(x_1,x_5)\in\{2,4\}$, while
$\gcd(x_1,x_7)=\gcd(x_5,x_7)=2$. If an odd prime $q\mid x_1$, then
$x_5\equiv4\pmod q$ and $x_7\equiv6\pmod q$; if an odd prime $r\mid x_5$,
then $x_1\equiv-4\pmod r$ and $x_7\equiv2\pmod r$. These are genuine
cross-factor restrictions, but they do not constrain the quotient orders
modulo the unrelated prime moduli $7,23,31$ strongly enough to rule out
either pair branch.

**Exact triple criterion for $E_{\{1,5,7\}}$.** For residual $p>31$, put
$x_7=(p+31)/4=x_1+6$. The reviewed exact quotient result gives
\[
p\in E_{\{1,5,7\}}\iff
\begin{cases}
\text{every prime factor of }x_1\text{ is a square modulo }7,\\
\mathcal Q_{23}(x_5)\cap\{-1,-p,-p^{-1}\}=\varnothing,\\
\mathcal Q_{31}(x_7)\cap\{-1,-p,-p^{-1}\}=\varnothing.
\end{cases}
\]
For shift 5 the reviewed pair proposition also gives the necessary all-QR or
NR-with-$\Omega_{23}\le10$ alternative; that alternative must remain
conjoined with exact target avoidance. An independent referee checked this
criterion and its scope in [review_triple_157.md](review/review_triple_157.md).
It is an exact quotient test, not a proof that the pair branches are
incompatible, a finite-cover theorem, or a compression into a few arithmetic
families.

There is a reviewed deterministic family eliminated by shift 7. Let
$H=\langle2\rangle=\{1,2,4,8,16\}\subset(\mathbb Z/31)^*$. If
$p\equiv1\pmod{16}$ and $p\bmod31\in-H=\{30,29,27,23,15\}$, then
$x_7=(p+31)/4$ is divisible by $4$, so its symmetric factor-ratio set
contains $H$; since $-p\in H$, shift 7 succeeds. The independent review is
[review_shift7_local_family.md](review/review_shift7_local_family.md).
This proves a local-family elimination, not elimination of either entire
shift-5 branch. In the $10^8$ pair scan, 1,413 of the 16,558 pair survivors
lie in this family; this count is **COMPUTED ONLY**.

**Triple profiles and shift-7 effect, computed only.** Starting from the exact
$E_{\{1,5\}}$ survivor rows and applying the exact shift-7 quotient test gives:

| Limit | Pair failures | Shift 7 succeeds | $E_{\{1,5,7\}}$ | Pair quotient profiles | Triple-failure shift-7 quotient profiles |
|---:|---:|---:|---:|---:|---:|
| $10^7$ | 2,353 | 1,546 | 807 | 24 | 36 |
| $10^8$ | 16,558 | 11,075 | 5,483 | 37 | 61 |

At $10^8$, shift 7 succeeds for 10,672 of 15,936 shift-5 all-QR cases
(66.98%) and 403 of 622 NR/exponent cases (64.79%). The conditional failure
rates are 33.03% and 35.21%, respectively. These similar finite rates do not
show independence. The row-level transitions and quotient profiles are in
[triple data below $10^7$](review/data/triple_obstructions_157_1e7.json) and
[triple data below $10^8$](review/data/triple_obstructions_157_1e8.json).
No deterministic reason for the remaining 5,483 triple failures is known.

The finite-cover search's best four-shift set remains $\{5,9,11,17\}$ with
1,751 survivors below $10^8$. It is a computed optimum over tested sets. No
fourth shift has been selected on structural grounds: the reviewed shift-7
lemma removes only a congruence family, and no proof-level list of the
remaining triple obstruction families exists. A recursive
obstruction-elimination theorem and a general pair-compatibility theorem
remain open.

The existing reviewed Theorem 6(b) already gives
\(N_{\{1,5\}}(X)\ll X/(\log X)^{5/2}\), since both shifts are tame; this pair
analysis does not improve that exponent. The all-pairs scan gives correlation
ratio $1.171$ for $\{1,5\}$ at $10^8$, versus $1.781$ for $\{1,3\}$ and
$0.893$ for $\{1,7\}$. These are computed correlations, not a theorem about
their cause. The finite-cover search still has best pair $\{1,5\}$, best
triple $\{1,5,7\}$, and best four-shift set $\{5,9,11,17\}$; none covers the
tested range.

**Exact triple-failure condition.** Let $a=(p+3)/4$ and $x_s=a+s$. For a residual prime $p$, shifts $1,2,3$ all fail exactly when all three of the following hold:

1. every prime factor of $x_1$ is a quadratic residue modulo $7$;
2. either every prime factor of $x_2$ is a quadratic residue modulo $11$, or $x_2=3uw$ has the exceptional form in Theorem 3(b);
3. every prime factor of $x_3$ has Jacobi symbol $+1$ modulo $15$.

This is the direct conjunction of the exact shift classifications in Theorems 1–3. Theorem 6(b), now reviewed, gives the rigorous bound $N_{\{1,2,3\}}(X)\ll X/(\log X)^3$; this supplies an explicit exponent $\alpha=3>5/2$. It does not show that the exponent is sharp or compute a lower-order asymptotic.

**Finite-cover search.** The exact criterion search over every subset of $\{1,\ldots,20\}$ of size at most $4$ finds the minimum counts below $10^8$:

| Size | Best set(s) | Minimum $N_S(10^8)$ |
|---:|---|---:|
| 1 | $\{1\}$ | 54226 |
| 2 | $\{1,5\}$ | 16558 |
| 3 | $\{1,5,7\}$ | 5483 |
| 4 | $\{5,9,11,17\}$ | 1751 |

No set of size at most four has zero observed failures. These are computational optima over the specified finite range, not proven covers or optimality statements for all primes. Reproduce with [`erdos_shift_cover_search.py`](erdos/erdos_shift_cover_search.py); raw output: [`data/erdos_shift_cover_search_1e8.json`](data/erdos_shift_cover_search_1e8.json).

**Conjecture A (heuristic).** For every finite set $S$ of shifts, $N_S(X)\asymp_SX/(\log X)^{3/2+|S|/2}$.

Conjecture A would imply that no finite set of shifts covers every residual prime, so the minimal shift is unbounded, as the records suggest. It would also imply that the share of residual primes failing all of $S$ tends to $0$, like $(\log X)^{-|S|/2}$. A proof of the lower bound would need a lower-bound sieve for primes with several half-dimensional conditions at once. FHRSS Proposition 3.8 supplies the case $S=\varnothing$, conditional on its proof (Corollary 3). We do not know a method for $|S|\ge1$.

**Not covered by Theorem 6(b).** Shifts that are not tame, such as $s=4$ ($m=19$), $s=7$ ($m=31$), and $s=10$ ($m=43$), still lack an exponent-failure bound. The $m=31$ counterexamples show that the count $\Omega_m$ alone is not enough there. The Kneser criterion above supplies a subgroup-sensitive sufficient condition, but bounding the exceptional factorizations that fail it is still open; the criterion alone does not extend Theorem 6(b) to every shift.

## Prime-weighted correlation behind the pair bound

This sprint takes the reviewed Theorem 6 sieve as the baseline. Its exponent is already the local sieve dimension. The unresolved question is whether the nearby factorization conditions have a global correlation that improves the local prediction while retaining primality of $4x-7$.

### Exact all-residue count and reduction

For $n\ge1$, let $\mathcal M_3$ contain integers whose prime factors are all $1\pmod3$, let $\mathcal M_7$ contain integers whose prime factors $q$ have $(q/7)=1$, and let $\mathcal M_{23}$ contain integers whose prime factors have $(q/23)=1$. Membership is vacuous at $n=1$.

Write $P$ for the prime bound and $T=(P+7)/4$. The all-residue branch $N_A(P)$ of $E_{\{1,5\}}$ is exactly, up to finitely many $p\le23$,
$$
\#\{2\le x\le T:4x-7\text{ prime},\ x-1\in\mathcal M_3,\ x\in\mathcal M_7,\ x+4\in\mathcal M_{23}\}.
$$
Here $x-1=(p+3)/4$. Its support condition makes $x-1$ odd and $1\pmod3$, so $p\equiv1\pmod{24}$ and is residual. The shift-1 criterion identifies $x\in\mathcal M_7$ with shift-1 failure. If $x+4\in\mathcal M_{23}$, then $p=4(x+4)-23$ is a square modulo $23$, while $-1$ is a nonsquare, so the Jacobi obstruction forces shift 5 to fail. Conversely, every prime in the all-residue branch supplies these indicators.

Define the prime-weighted sum, with $x\ge2$,
$$
C(T)=\sum_{2\le x\le T}\Lambda(4x-7)
1_{\mathcal M_3}(x-1)1_{\mathcal M_7}(x)1_{\mathcal M_{23}}(x+4).
$$
Its prime terms are the all-residue failures weighted by $\log p$. Prime powers contribute at most
$$
\sum_{q^k\le4T,\ k\ge2}\log q\ll\sqrt T(\log T)^2,
$$
which is negligible at every fixed logarithmic scale. Thus
$$
C(T)\ll T/(\log T)^{3/2+\delta}
\tag{PW}
$$
would imply $N_A(P)\ll P/(\log P)^{5/2+\delta}$: split at $p=\sqrt P$, bound the smaller range trivially, and use $\log p\ge\tfrac12\log P$ above it.

The nonresidue/exponent branch $N_B(P)$ is separate. The reviewed Theorem 6 specialization gives $N_B(P)\ll P/(\log P)^{8/3}$. Its proof gives the sharper bound
$$
N_B(P)\ll_\epsilon P/(\log P)^{32/11-\epsilon}
$$
for each fixed $\epsilon>0$: the sieve dimension is $1+1/2+1/2+10/11=32/11$, with a $(\log\log P)^{11}$ factor absorbed by any fixed logarithmic loss. Therefore, for every $0<\eta<\min(\delta,9/22)$, (PW) implies
$$
N_{\{1,5\}}(P)\ll P/(\log P)^{5/2+\eta}.
$$
If one uses only the coarser $8/3$ consequence, the extra exponent is capped at $1/6$. The exact reduction, normalization, prime-power tail, and exceptional-branch specialization are independently checked in [review_prime_weighted_reduction.md](review/review_prime_weighted_reduction.md).

### What Theorem 6 retains and what it loses

Theorem 6 does use factor-by-factor restrictions. For every large sieve prime $\ell$, it retains the roots from the prime form and each shifted form whose factor condition is violated. CRT counts their simultaneous intersection; the proof does not multiply separate one-shift estimates. In its exceptional branch it also records the exceptional small prime factors, their CRT classes, their bounded number, and the fact that a large sieve prime cannot divide two different shifted forms.

| Original condition | Relaxation in the reviewed sieve | Information not used | Possible tool |
|---|---|---|---|
| $4x-7$ is prime | Exclude its prime divisors only through $z=T^\alpha$ | Primality beyond the sieve level; no prime-weighted bilinear estimate | A prime-weighted shifted-support correlation estimate uniform in sieve moduli |
| Every factor of $x-1,x,x+4$ has its specified character | Enforce the condition only for sieve primes $\ell\le z$ | Large forbidden factors and the exact factorization of each form | Dyadic $q\sim Q$ decompositions with Type I/II or dispersion estimates |
| Exact factorization multiplicities | Bound distinct exceptional primes by the $\Omega$ budget | Prime powers, exact nonresidue identity, and quotient orders | Weighted factorization sums or a refined exceptional-branch sieve |
| Shift-5 failure | Count a superset with fewer than 11 non-$\pm1$ factors | Required nonresidue and exact target-coset avoidance | Average the ratio-set/stabilizer data analytically |
| $x_5=x_1+4$ | Keep large-prime disjointness; remove small shared factors with the initial cutoff | Factor-order, stabilizer, target-coset, and exact 2-adic correlations | Shifted multiplicative correlations or a bilinear sieve for $qm$ and $4qm-c$ |
| Exact residual-form structure | Work in the one-variable prime parameter and sieve $x-1$ | The primitive norm representation as geometric structure | A two-variable sieve with representation multiplicity handled |

So Theorem 6 retains joint local residue information and the large-prime disjointness from the fixed difference. It does not use global quotient compatibility or enumerate all large prime factors in the allowed Frobenius classes.

### Splitting fields and the local dimension

Quadratic reciprocity corrects the proposed fields. Away from ramified primes,
$$
q\equiv1\pmod3\iff\left(\frac{-3}{q}\right)=1,\qquad
\left(\frac q7\right)=\left(\frac{-7}{q}\right),\qquad
\left(\frac q{23}\right)=\left(\frac{-23}{q}\right).
$$
Thus the support sets correspond to splitting in $\mathbb Q(\sqrt{-3})$, $\mathbb Q(\sqrt{-7})$, and $\mathbb Q(\sqrt{-23})$. The three square classes are independent because each field has a distinct ramified odd prime. Their compositum has degree 8 and Galois group $C_2^3$; its Frobenius vectors are the eight sign triples, each of density $1/8$. Each support condition is one coordinate being $+1$, hence has prime density $1/2$. This explains the three half-density contributions; Chebotarev alone says nothing about correlation across shifted values.

For $\ell>23$, the forbidden roots in the $x$ variable are
$$
7/4\quad(\ell\mid4x-7),\qquad
1\quad(\ell\equiv2\pmod3),\qquad
0\quad((\ell/7)=-1),\qquad
-4\quad((\ell/23)=-1).
$$
They are distinct, so
$$
\nu(\ell)=1+1_{\chi_{-3}(\ell)=-1}
+1_{\chi_{-7}(\ell)=-1}+1_{\chi_{-23}(\ell)=-1},
\qquad \mathbb E_\ell\nu(\ell)=1+\tfrac12+\tfrac12+\tfrac12=\tfrac52.
$$
This is the reviewed $5/2$ dimension. The small-prime root unions are also nonempty complements: at $2$ the only excluded class is $x=1$; at $3$ the union is $\{0,1\}$; at $5$ it is $\{0,1,3\}$; at $7$ it is $\{0,3\}$; and at $23$ it is $\{1,19\}$. Thus no local factor vanishes. For $\ell>23$, $\nu(\ell)\le4<\ell$. The local conditions do not force the all-residue branch to be empty.

### Large factors, bilinear decompositions, and sieve weights

A forbidden prime factor $q>z$ in a shifted form gives
$$
x-1=qm:\ p=4qm-3,\qquad
x=qm:\ p=4qm-7,\qquad
x+4=qm:\ p=4qm-23.
$$
On dyadic ranges $q\sim Q$, $m\sim M$, $QM\asymp T$, the prime is the bilinear form $4qm-c$. The other two shifted forms become $qm+1,qm+5$, or $qm-1,qm+4$, or $qm-5,qm-4$. A two-form upper-bound sieve in $q$ for $q$ and $4qm-c$ alone gives only the familiar $(\log Q)^{-2}$ scale when $Q$ is large; summing dyadic ranges and dropping the other support conditions does not beat $T/(\log T)^{5/2}$. A saving would need uniform Type I/II or dispersion control retaining the other support indicators and the Frobenian restriction on $q$. No such estimate was found in the checked sources, so this large-factor route remains OPEN.

Brun, Selberg, beta, vector, and Diamond–Halberstam–Richert upper-bound sieves can optimize weights and constants once a level of distribution is available; they do not add logarithmic dimension beyond the local roots above. A Selberg majorant for the prime form reproduces the prime root and the same dimension. The Friedlander–Iwaniec asymptotic sieve needs its bilinear axiom verified for the weighted sequence; no such hypothesis has been verified here. Elliott–Halberstam or Bombieri–Vinogradov for primes alone controls the prime coordinate in progressions, not automatically the product of three shifted support weights. No implication from those named assumptions to (PW) is claimed.

### Prime-weighted literature fit

A close current result is Scott D. Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, [arXiv:2612.15815](https://arxiv.org/abs/2612.15815), submitted 9 Dec 2026. Theorem 3 compares a log-weighted prime sum with the Cramér-model sum for one multiplicative function $f(ap+\nu)$, uniformly in bounded multiplicative $f$. Theorems 5 and 7 treat divisor-bounded or sparse-support weights, and Corollary 8 gives an asymptotic for primes with one shifted value a sum of two squares. This is genuine progress for one shifted support condition. It does not cover the product $1_{\mathcal M_3}(p+3)1_{\mathcal M_7}(p+7)1_{\mathcal M_{23}}(p+23)$: the prime-weighted theorem has one multiplicative shift, while its two-point Chowla theorem is an unweighted sum with a Möbius-type factor and only two affine forms. This is the closest exact conceptual match found, not a solution to our three-shift count.

Henriot's Nair–Tenenbaum correlation bound gives upper bounds for nonnegative multiplicative functions at several shifted polynomial arguments, but has no von Mangoldt prime weight. Fouvry–Tenenbaum's large-arithmetic-progression estimates concern multiplicative functions and shifted additive statistics in progressions, not this simultaneous prime-weighted triple support. FHRSS Proposition 3.8 applies to $p=4F(U,V)-3$, where $F=U^2+UV+V^2$, and proves a lower bound for a subset of residual primes; it imposes no conditions on $F+1,F+5$. The source-by-source audit, including FHRSS and Hughes, is in [review_prime_weighted_literature.md](review/review_prime_weighted_literature.md).

FHRSS Proposition 3.8 has the valid specialization $D=-3$, $a=1$, $A=-3$, $B=4$, $\bar m=1$, $\ell=1$: the gcd and parity hypotheses hold and the local data may be chosen $d=1$, $Q=3$, $L\equiv1\pmod3$. The proposition counts primes for which $(p+3)/4$ is squarefree outside $\{2,3\}$ and primitively represented by the genus. Since the class number at discriminant $-3$ is one, this gives a subset of residual primes. Hence, conditional on the FHRSS preprint, $R(X)\gg X/(\log X)^{3/2}$ and the existing sieve bounds justify Corollary 3. The application is reviewed; the source remains an external unrefereed analytic input. Proposition 3.8 does not control $F+1,F+5$ together with prime $4F-3$.

### Norm-form reformulation and its cost

For residual $p>3$, the reviewed norm equivalence gives
$$
F=U^2+UV+V^2=x-1,\quad \gcd(U,V)=1,\quad
x=F+1,\quad x+4=F+5,\quad p=4F-3.
$$
This replaces $x-1\in\mathcal M_3$ by primitivity, leaving $F+1\in\mathcal M_7$, $F+5\in\mathcal M_{23}$, and $4F-3$ prime. For $\ell>23$, the three target norm values are $3/4,-1,-5$, nonzero and distinct. For $\ell\ne3$, the number of pairs $(U,V)\pmod\ell$ with $F(U,V)=t\ne0$ is
$$
\ell-\left(\frac{-3}{\ell}\right),
$$
and with $F(U,V)=0$ it is $\ell+(\ell-1)(-3/\ell)$. The prime form contributes codimension-one root density $1/\ell$; each forbidden-factor condition contributes another $1/\ell$ on half the primes. The two-variable sieve dimension is $1+1/2+1/2=2$, weaker than the one-variable $5/2$ bound.

When $3\nmid F$ has only split prime factors, the number of primitive representations by $F(U,V)$ is exactly $6\cdot2^{\omega(F)}$: six units and two conjugate choices for each distinct split prime. It is unbounded, although every such $F$ has at least six primitive representations. Dividing a vector-counting bound by six gives no multiplicity gain; using typical multiplicity requires a new joint estimate. The norm parametrization has not improved the exponent.

### Heuristic scale, conditional consequences, and status

All local factors are positive. A positive-singular-series shifted-support model predicts
$$
C(T)\asymp T/(\log T)^{3/2},\qquad
N_{\{1,5\}}(P)\asymp P/(\log P)^{5/2}.
$$
This is a HEURISTIC, not an asymptotic theorem. Ordinary Bateman–Horn for prime values does not include the global restrictions on prime factors of three shifted composite values; the needed assumption is a multi-shift Frobenian-support correlation conjecture. Under its positive-main-term form, a saving beyond $5/2$ would be false. The research direction should allow for proving the predicted order or finding a genuine global obstruction, rather than presume an extra saving exists.

The checked results give no unconditional improvement beyond the reviewed $N_{\{1,5\}}(P)\ll P/(\log P)^{5/2}$, and no verified $\log\log$ saving. The exact missing theorem for a positive saving is (PW); its implication for the pair bound is PROVED — REVIEWED. The source search is bounded: it does not prove an absolute openness or priority claim. This specific prime-weighted shifted-support correlation remains OPEN in the project.

For a finite shift set $S$, define $\mathcal M_s=\{n:\text{every prime }q\mid n\text{ has }(q/(4s+3))=1\}$ for the Jacobi-forced branch, treating primes dividing $4s+3$ separately. Then
$$
C_S(T)=\sum_{2\le x\le T}\Lambda(4x-7)
1_{\mathcal M_3}(x-1)\prod_{s\in S}1_{\mathcal M_s}(x+s-1).
$$
Its local model has weighted exponent $1/2+|S|/2$; removing the prime weight adds one logarithm and gives the Theorem 6 exponent $3/2+|S|/2$. For $S=\{1,5,7\}$, the norm-form coordinates are $F+1,F+5,F+7$. Any triple exponent must come from the joint roots and hypotheses; no triple or general-$S$ improvement beyond Theorem 6 is obtained here.

No $10^8$ scan was rerun. Existing pair/triple data were used only as finite diagnostics. The independent reports [review_prime_weighted_reduction.md](review/review_prime_weighted_reduction.md) and [review_prime_weighted_literature.md](review/review_prime_weighted_literature.md) record the reviewed reduction, field/norm calculations, literature fit, and FHRSS audit.

## Is the 5/2 exponent sharp? Singular series for simultaneous failures

This section asks whether the reviewed bound $N_{\{1,5\}}(X)\ll X/(\log X)^{5/2}$ is the true order, rather than trying to improve it. Labels follow the claims ledger:

| Claim | Status |
|---|---|
| Lemma 4 (reciprocity bookkeeping) and Theorem 7 (no congruence obstruction to simultaneous Jacobi failure, any finite $S$) | PROVED — REVIEWED ([review_sharpness_singular_series.md](review/review_sharpness_singular_series.md); fixes F1–F2 applied) |
| Positivity and convergence of the Jacobi-branch singular series $\mathfrak S^J_S$, every finite $S$ | PROVED — REVIEWED (a statement about an explicitly defined product; fix F4 applied) |
| Local dimension $1+\lvert S\rvert/2+\tfrac12$ for every $S$, independent of the character rank | PROVED — REVIEWED (Dirichlet's theorem; this is the dimension Theorem 6 already uses) |
| The model $N^\psi_S(X)\sim C^\psi_SX/(\log X)^{3/2+\lvert S\rvert/2}$ for each branch choice, the constants, Conjecture B, and the rank law for the constants | HEURISTIC |
| $N_{\{1,5\}}(X)\sim C_{1,5}X/(\log X)^{5/2}$ under Hypothesis FHL$_\Lambda$ (the proposition below; the converse also holds) | CONDITIONAL (the equivalence itself is PROVED — REVIEWED) |
| $R(X)\sim c_RX/(\log X)^{3/2}$ with $c_R\approx0.20749$ | CONDITIONAL (Hughes 2026, Theorem 7, unrefereed; [review_sharpness_literature.md](review/review_sharpness_literature.md) §1.4). Hughes's method follows two unrefereed sources, Lü–Wang–Wu and a manuscript in the openai/math collection. He proves each step himself and assumes neither ([review_openai_math_collection.md](review/review_openai_math_collection.md)). His Lean statement of Theorem 7 matches the printed one, and our use is an instance of it; the kernel check is his record, not reproduced here ([review_hughes_lean_theorem7.md](review/review_hughes_lean_theorem7.md)). |
| Predicted counts against data below $10^8$; residue-class test; character classes, zero search and next-shift ranking for $t\le50$ | COMPUTED ONLY (the local algebra behind the zero search is exact) |
| Any lower bound $N_{\{1,5\}}(X)\gg X/(\log X)^A$ | OPEN |

An independent referee reviewed this section on 2026-12-13: [review_sharpness_singular_series.md](review/review_sharpness_singular_series.md). The referee re-derived every formula by hand. Its own program imports nothing from this repository. It reproduces the constants, counts and ranking rows, apart from the two numbers corrected below. Every proof was found correct. Fixes F1, F2, F4 and F5 tighten statements; F8–F10 and F13 remove overstatements in the data commentary; F7 and F12 correct two numbers. All are applied below. The referee could not check Iwaniec 1972 (its §13), so Corollary 3 keeps its FHRSS label. Agreement between the two independent computations of $\mathfrak S_{1,5}$ is a consistency check; the review is the line-by-line reading.

### Setting: branches in the prime variable

Write $m_t=4t+3$, $x_t=a+t$ with $a=(p+3)/4$, so that
$$
4x_t=p+m_t\qquad(t\ge0),
$$
where $t=0$ is residuality itself ($m_0=3$, $x_0=a$). Every $m_t\equiv3\pmod4$. Let $\psi$ be an **odd** quadratic character of $(\mathbb Z/m_t)^\times$: $\psi(n)=\prod_{q\in Q}(n/q)$ for a set $Q$ of primes dividing $m_t$, with $\psi(-1)=-1$. Put
$$
\mathcal M_\psi=\{n\ge1:\ q\mid n\Rightarrow q\nmid m_t\text{ and }\psi(q)=1\}.
$$
If $x_t\in\mathcal M_\psi$, shift $t$ fails (Lemma 3 with the index-2 subgroup $\ker\psi$): every divisor of $x_t^2$ lies in $\ker\psi$, while $\psi(-x_t)=\psi(-1)=-1$ and $\psi(-1/4)=\psi(-1)=-1$. These are the **leading branches** of shift $t$. The **Jacobi branch** is $\psi=(\cdot/m_t)$, the Jacobi symbol (Lemma 2); for prime $m_t$ it is the only leading branch. Residuality is the Jacobi branch at $t=0$. For $S$ finite, $S_0=\{0\}\cup S$ and a choice $\psi=(\psi_t)_{t\in S_0}$ with $\psi_0=(\cdot/3)$, let
$$
N^\psi_S(X)=\#\{p\le X\text{ prime}:\ x_t\in\mathcal M_{\psi_t}\ \forall t\in S_0,\ m_t<p\ \forall t\}.
$$
Each $N^\psi_S$ counts a subset of the failures $N_S$. For $S=\{1,5\}$ the all-Jacobi branch $N^J_{\{1,5\}}$ is exactly the all-residue count $N_A$ of the previous section; the other part of $E_{\{1,5\}}$ is the reviewed exponent branch $N_B\ll X/(\log X)^{32/11-\epsilon}$.

### Lemma 4 and Theorem 7: no congruence obstruction

**Lemma 4 (reciprocity bookkeeping).** Let $t\ge0$ and $p$ prime, $p\nmid m_t$.
1. For an odd prime $\ell\nmid m_t$: $(\ell/m_t)=(-m_t/\ell)$, Jacobi on the left and Legendre on the right.
2. $\ell\mid x_t$ if and only if $p\equiv-m_t\pmod\ell$ (for odd $\ell$).
3. For $\ell\mid m_t$: $x_t\equiv p/4\pmod\ell$, so $\ell\nmid x_t$ and $(x_t/\ell)=(p/\ell)$.
4. $(2/m_t)=-1$ if and only if $t$ is even.

*Proof.* (1) Jacobi reciprocity gives $(m_t/\ell)(\ell/m_t)=(-1)^{\frac{\ell-1}2\cdot\frac{m_t-1}2}=(-1/\ell)$, since $(m_t-1)/2$ is odd. (2) is $4x_t=p+m_t$ with $4$ invertible. (3) $p+m_t\equiv p$. (4) $m_t\equiv3\pmod8$ iff $t$ is even. $\square$

**Theorem 7 (no congruence obstruction to simultaneous Jacobi failure).** Let $S$ be finite and $L$ a finite set of odd primes. If $a$ is odd and $a\equiv1\pmod\ell$ for every $\ell\in L$ (equivalently $p=4a-3\equiv1\pmod{8\prod_{\ell\in L}\ell}$), then for every $t\in S_0$ and every prime $\ell\in L\cup\{2\}$ that is forbidden for the Jacobi branch at $t$ (that is, $\ell\mid m_t$ or $(\ell/m_t)=-1$), $\ell\nmid x_t$. If moreover $L$ contains every prime dividing $\prod_{t\in S_0}m_t$, then $(x_t/m_t)=1$ for every $t\in S_0$. In particular, for every modulus $M$ the reduced class $p\equiv1\pmod{\operatorname{lcm}(M,\,8\prod_{t\in S_0}m_t)}$ meets every local condition of simultaneous Jacobi failure at the primes dividing $M$ (no forbidden prime divides any $x_t$, and $(x_t/m_t)=1$), so no congruence condition on $p$ excludes simultaneous Jacobi failure at every shift of $S$. This is a statement about local conditions only; it does not show that any prime fails every shift of $S$.

*Proof.* Here $p\equiv1\pmod\ell$. If $\ell\nmid m_t$ is forbidden then $(-m_t/\ell)=-1$ by Lemma 4(1), so $-m_t\not\equiv1\equiv p$, and $\ell\nmid x_t$ by Lemma 4(2). If $\ell\mid m_t$ then $\ell\nmid x_t$ by Lemma 4(3). At $\ell=2$: $a$ is odd and $2$ is forbidden at $t$ only for even $t$ (Lemma 4(4)), so $x_t=a+t$ is odd. Finally $(x_t/m_t)=\prod_{\ell\mid m_t}(x_t/\ell)^{v_\ell(m_t)}=\prod(p/\ell)^{v_\ell(m_t)}=1$ by Lemma 4(3). $\square$

More generally every $p$ that is a quadratic residue modulo each $\ell\in L$ (and $\equiv1\bmod8$) passes all these local tests: the forbidden classes $p\equiv-m_t$ are always nonresidues. This is the shift-by-shift form of the classical obstruction that polynomial identities cannot solve $4/n$ on square classes (Yamamoto 1965; Schinzel 2000; Mordell's identities settle every class modulo 840 except the six square classes; see Elsholtz–Tao 2013, Proposition 1.6, which credits Schinzel and Yamamoto, and the paragraph before Proposition 1.9). It explains why every leading Jacobi branch survives every congruence test.

### The singular series

Fix $S$ and a branch choice $\psi$. Places are each prime $\ell$ dividing no $m_t$ separately, and the set $\mathcal C$ of primes dividing some $m_t$ jointly, because the conditions $\psi_t(x_t)=1$ couple them. Call $\ell$ forbidden at $t$ if $\ell\mid m_t$ or $\psi_t(\ell)=-1$, and let $f_\ell$ count the $t\in S_0$ at which $\ell$ is forbidden.
- For $\ell\notin\mathcal C$: $\rho_\ell$ is the density of $a\bmod\ell$ with $\ell\nmid4a-3$ (odd $\ell$) and $\ell\nmid a+t$ for every forbidden $t$; the marginal is $\mu_\ell=(1-1/\ell)^{1+f_\ell}$.
- For $\mathcal C$: $\rho_{\mathcal C}$ is the density of $a\bmod\prod_{\ell\in\mathcal C}\ell$ with the same non-divisibility conditions and $\psi_t(a+t)=1$ for all $t$; the marginal is $\mu_{\mathcal C}=2^{-\lvert S_0\rvert}\prod_{\ell\in\mathcal C}(1-1/\ell)^{1+f_\ell}$.

Then
$$
\mathfrak S^\psi_S=\frac{\rho_{\mathcal C}}{\mu_{\mathcal C}}\prod_{\ell\notin\mathcal C}\frac{\rho_\ell}{\mu_\ell},
\qquad
C^\psi_S=\frac{\mathfrak S^\psi_S}{4}\prod_{t\in S_0}c_{\psi_t},
$$
where $c_\psi$ is the Selberg–Delange constant, $\#\{n\le y:n\in\mathcal M_\psi\}\sim c_\psi\,y/\sqrt{\log y}$:
$$
c_\psi=\frac1{\sqrt\pi}\Bigl(L(1,\psi)\prod_{\psi(q)=-1}(1-q^{-2})\prod_{q\mid m_t}(1-q^{-1})\Bigr)^{1/2},
$$
with $L(1,\psi)$ for $\psi$ as a character modulo $m_t$. The marginal of each support condition includes the factor $1/2$ for $\psi_t(y)=1$. This is how global reciprocity enters: every $n\in\mathcal M_\psi$ has $\psi(n)=1$, a congruence condition modulo the conductor. The naive root count of the previous section omits it; at $\ell=7$ for $\{1,5\}$ it gives $5/7$ admissible classes where the correct count is $3/7$ inside a half-density marginal.

**Convergence and positivity (PROVED — REVIEWED).** For $\ell>\max_t m_t$ the excluded roots $3/4$ and $-t$ ($t$ forbidden) are distinct, so $\rho_\ell/\mu_\ell=(1-\tfrac{1+f_\ell}\ell)(1-\tfrac1\ell)^{-1-f_\ell}=1-\binom{1+f_\ell}{2}\ell^{-2}+O(\ell^{-3})$, and the product converges absolutely. For the Jacobi branch every factor is positive: $\rho_2=1/2$, since $a$ is odd and $2$ is forbidden only at even $t$ (Lemma 4(4)); at odd $\ell\notin\mathcal C$ the excluded $p$-classes are $0$ and nonresidues, so at least $(\ell-1)/2$ classes remain; $\rho_{\mathcal C}\ge1/\prod_{\mathcal C}\ell$ by Theorem 7. Hence $\mathfrak S^J_S>0$ for every finite $S$. A non-Jacobi branch can have a zero factor; for example shift $3$ with $\psi=(\cdot/3)$ has $t$ odd and $\psi(2)=-1$, so $2\mid x_3$ always.

**The rank law (HEURISTIC constant; the identity and the inequality are PROVED — REVIEWED).** Expanding $\prod_t1[\psi_t=1]=2^{-\lvert S_0\rvert}\sum_{U\subseteq S_0}\prod_{t\in U}\psi_t$ gives
$$
\rho_{\mathcal C}=2^{-\lvert S_0\rvert}\sum_{U\subseteq S_0}\ \prod_{\ell\in\mathcal C}A_\ell(U),
$$
where $A_\ell(U)$ averages $\prod_{t\in U,\ \ell\in Q_t}\bigl((a+t)/\ell\bigr)$ over the admissible $a\bmod\ell$. For Jacobi branches with $e_\ell$ excluded (nonresidue) classes at $\ell$, $A_\ell(U)=(\ell-1-e_\ell)/\ell$ when $U$ uses $\ell$ an even number of times, and $e_\ell/\ell\ge0$ otherwise. The subsets $U$ with $\prod_{t\in U}\psi_t=1$ form a group of order $2^{\lvert S_0\rvert-r}$, where $r=r(S_0)$ is the $\mathbb F_2$-rank of the characters. So
$$
\rho_{\mathcal C}\ \ge\ 2^{-r}\prod_{\ell\in\mathcal C}\Bigl(1-\frac{1+e_\ell}{\ell}\Bigr),
$$
with equality when no excluded class falls at a conductor prime. **The rank changes the constant, not the exponent.** In the equality case each dependency among the characters doubles the conductor factor (in general it doubles the lower bound); the exponent stays $1+\lvert S_0\rvert/2$.

**The exponent (PROVED — REVIEWED local statement).** For $\ell$ outside a finite set, $\ell(1-\rho_\ell)=1+f_\ell$, and by Dirichlet's theorem each nontrivial $\psi_t$ takes the value $-1$ on half the primes, *whether or not* the $\psi_t$ are independent. So the sieve dimension is
$$
\kappa(S)=1+\tfrac12\lvert S_0\rvert=\tfrac32+\tfrac12\lvert S\rvert
$$
for every finite $S$. This is the exponent of Theorem 6. The guess $\alpha(S)=1+\tfrac12r(S)$ is false in this model: dependent shifts still cost a full $1/2$, and only the constant notices the dependency. Example: $m_6=27$ has Jacobi character $(\cdot/3)$, the residual character. Shift 6 still adds $1/2$ to the exponent, but its conductor condition is automatic, so its constant doubles.

### Why quotient data cannot lower the leading exponent

Let the prime-factor classes of $x_t$ generate $H\le(\mathbb Z/m_t)^\times$. When $x_t$ has many prime factors in each class of $H$, the divisor classes of $x_t^2$ fill $H$ (Kneser). Then shift $t$ fails only if $-1\notin H$ (because $x_t\in H$ and $-x_t$ is a target) and $-1/4\notin H$. The largest subgroups avoiding $-1$ are the kernels of odd quadratic characters, of index $2$: exactly the leading branches, of prime density $1/2$. Every other failure either confines the factor classes to a subgroup of index at least $3$, or keeps a bounded number of factors outside one; its local dimension contribution is at least $1-1/3$, or $1-2/(m_t-1)$ for a safe prime (Theorem 5, the reviewed $32/11$ branch). So the exact ratio-set and quotient data change only lower-order terms. Inside a leading branch, failure is automatic and the quotient data impose no further density loss. Status: HEURISTIC, except that Theorem 5 proves the safe-prime case and Theorem 6(b) bounds the tame non-leading branches.

**The 622 exceptional pair cases.** The shift-5 exponent branch has 15, 97 and 622 elements below $10^6,10^7,10^8$, growing $\times6.5$ and $\times6.4$ per decade. The Jacobi branch has 335, 2256 and 15936, growing $\times6.7$ and $\times7.1$. Exponents $5/2$ and $32/11$ predict about $\times6.8,\times7.2$ and $\times6.4,\times6.8$. The exceptional share falls from 4.3% to 3.8%. This fits a lower-order branch carried by quotient information, and gives no sign that such information enters the leading term. COMPUTED ONLY.

### The pair: formula, constant and data

For $S=\{1,5\}$ the characters are $(\cdot/3),(\cdot/7),(\cdot/23)$, splitting in $\mathbb Q(\sqrt{-3}),\mathbb Q(\sqrt{-7}),\mathbb Q(\sqrt{-23})$ (Lemma 4(1)). Their rank is $3$, and the compositum has degree $8$. Each conductor is a single prime, so the conductor factor splits as $E_3E_7E_{23}$. At such a prime $\ell=m_s$, all quadratic-residue classes of $p$ are admissible (the forbidden roots of the other shifts are nonresidues), and
$$
E_\ell=(1-1/\ell)^{-f_\ell}:\qquad E_3=(3/2)^2=\tfrac94,\quad E_7=(7/6)^2=\tfrac{49}{36},\quad E_{23}=(23/22)^2\approx1.09298.
$$
Elsewhere
$$
E_2=2,\quad E_5=\frac{2/5}{(4/5)^4}=\frac{125}{128},\quad E_{11}=0.968,\quad\ldots,\quad E_\ell=\frac{1-(1+f_\ell)/\ell}{(1-1/\ell)^{1+f_\ell}}\ (\ell>23).
$$
At $5$ the roots of $x_0$ and $x_5$ coincide. Numerically (Euler product to $10^7$; truncations at $10^2,10^4,10^6,10^7$ give $5.98887,\,5.96427,\,5.964134,\,5.964133$; tail below $5\cdot10^{-8}$):
$$
\mathfrak S_{1,5}=5.96413,\qquad c_{-3}=0.301217,\ c_{-7}=0.521532,\ c_{-23}=0.743356,
$$
For the $\Lambda$-weighted sum $C(T)$ of the previous section, and for the pair count, the model gives
$$
C(T)\approx\mathfrak S_{1,5}c_{-3}c_{-7}c_{-23}\,\frac{T}{(\log T)^{3/2}}=0.69647\,\frac{T}{(\log T)^{3/2}},\qquad
N_{\{1,5\}}(X)\approx0.17412\,\frac{X}{(\log X)^{5/2}}.
$$
The literature reviewer derived $\mathfrak S\approx5.964$ and $S\approx0.6965$ independently, in separate code ([review_sharpness_literature.md](review/review_sharpness_literature.md) §4.1). Its local factors agree with those above. This is a consistency check, not a review.

**Data (COMPUTED ONLY; the constant was derived before comparison, nothing is fitted).** [`erdos_singular_series.py`](erdos/erdos_singular_series.py) computes every constant here and every count below $10^8$ (18 s); output [`data/erdos_singular_series_1e8.json`](data/erdos_singular_series_1e8.json). Observed is the all-Jacobi branch count. "1st order" is $\mathfrak S\prod c_t\sum_a(\log(4a-3))^{-1}\prod_t(\log(a+t))^{-1/2}$. "SD2" uses the two-term Selberg–Delange density of each $\mathcal M_\psi$, with $\lambda_1$ computed from $L'(1,\psi)$. "Pure" is $C_SX/(\log X)^\alpha$.

| Set | $\alpha$ | $\mathfrak S$ | $C_S$ | obs. $10^6$ | obs./1st | obs./SD2 | obs. $10^8$ | obs./1st | obs./SD2 | obs./pure |
|---|---|---|---|---|---|---|---|---|---|---|
| residual ($S=\varnothing$) | 3/2 | 2.75537 | 0.20749 | 4540 | 0.932 | 0.981 | 289372 | 0.965 | 1.000 | 1.103 |
| $\{1\}$ | 2 | 3.91963 | 0.15394 | 989 | 0.913 | 0.996 | 54226 | 0.971 | 1.030 | 1.195 |
| $\{5\}$ | 2 | 3.52782 | 0.19748 | 1334 | 0.961 | 1.030 | 72557 | 1.013 | 1.062 | 1.247 |
| $\{7\}$ | 2 | 4.06582 | 0.20595 | 1329 | 0.918 | 0.985 | 74068 | 0.991 | 1.040 | 1.220 |
| $\{1,5\}$ | 5/2 | 5.96413 | 0.17412 | 335 | 0.908 | 1.011 | 15936 | 1.003 | 1.077 | 1.333 |
| $\{1,5,7\}$ | 3 | 9.19249 | 0.18052 | 80 | 0.689 | 0.786 | 4125 | 0.993 | 1.081 | 1.428 |

The residual-prime constant $C_\varnothing=0.20749$ equals the reviewer's $c_R$, obtained from Hughes's Theorem 7 recipe. At $10^8$ the observed counts lie between $0.96$ and $1.02$ times the first-order prediction, and between $1.00$ and $1.09$ times the SD2 prediction, for every set in this table. The two normalizations bracket the data except for $\{5\}$ and $\{1,5\}$, which lie $1.3\%$ and $0.3\%$ above the first-order prediction. The pure asymptotic is off by 10–43% at $10^8$: half-dimensional counts converge slowly, with relative second-order terms of order $1/\log X$. Hughes's one-shift constants for primes with $p\pm1$ a sum of two squares show the same size of drift (ratios $1.098,1.085,1.073$ at $10^6,10^7,10^8$; [review_sharpness_literature.md](review/review_sharpness_literature.md) §1.4).

**The direction of the drift.** For the pair, obs./SD2 rises from $1.011$ at $10^6$ to $1.077$ at $10^8$. A true saving $(\log X)^{-\delta}$ would push it down by $(18.42/13.82)^{-\delta}$, for example 7% for $\delta=1/4$. The residual and single-shift sets, for which the model predicts no saving (their asymptotics are also unproved, apart from Hughes's unrefereed Theorem 7 for the residual set), drift upward by 2–6% over the same range. The data therefore fit a sharp $5/2$ exponent with $1/\log X$ secondary terms. This is finite-range evidence, not proof.

**Out-of-sample test: the ten sets of the Theorem 6 table (COMPUTED ONLY; nothing fitted).** Those sets were chosen before this model existed. Their Jacobi-branch counts are the $L_S$ column of that table, and the script recomputes all 40 values ($10^5$–$10^8$) exactly. The constants below were computed a priori.

| $S$ | $\mathfrak S$ | rank | $C_S$ | obs. $10^8$ | obs./1st | obs./SD2 | correlation ratio, observed | model |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $\{2\}$ | 6.38323 | 2 | 0.21396 | 76220 | 0.982 | 1.041 | — | — |
| $\{3\}$ | 6.44812 | 2 | 0.24979 | 87425 | 0.965 | 1.024 | — | — |
| $\{1,2\}$ | 10.69474 | 3 | 0.18695 | 16813 | 0.985 | 1.070 | 1.177 | 1.180 |
| $\{1,3\}$ | 16.34239 | 3 | 0.33017 | 29171 | 0.968 | 1.052 | 1.781 | 1.785 |
| $\{2,3\}$ | 15.94460 | 3 | 0.27493 | 24778 | 0.987 | 1.073 | 1.076 | 1.069 |
| $\{1,2,3\}$ | 49.48893 | 4 | 0.44504 | 10005 | 0.977 | 1.088 | 2.319 | 2.342 |
| $\{1,2,3,5\}$ | 83.55090 | 5 | 0.55852 | 3131 | 0.964 | 1.088 | 2.894 | 3.107 |
| $\{1,2,3,5,11\}$ | 119.42763 | 6 | 0.65308 | 896 | 0.931 | 1.060 | — | — |
| $\{1,5\}$ (above) | 5.96413 | 3 | 0.17412 | 15936 | 1.003 | 1.077 | 1.172 | 1.191 |
| $\{1,5,7\}$ (above) | 9.19249 | 4 | 0.18052 | 4125 | 0.993 | 1.081 | 1.185 | 1.248 |

The "correlation ratio" is the share of residual primes in the Jacobi branch of all of $S$, divided by the product of the single-shift shares. The model column is the same ratio of first-order predictions at $10^8$.

- **Counts.** For every one of the ten sets, obs./SD2 at $10^8$ lies between $1.02$ and $1.09$. That includes the five-shift set, with $\mathfrak S\approx119$.
- **Correlations.** The model reproduces the observed Jacobi-branch correlation ratios to within 1% for $\{1,2\}$, $\{1,3\}$, $\{2,3\}$ and $\{1,2,3\}$. These are not the ratios quoted in the Theorem 6 section, which use all failures $N_S$ ($1.137$, $1.781$, $1.040$, $2.244$ at $10^8$); the two coincide only for $\{1,3\}$, where $N_S=L_S$. Against the all-failure ratios the model is off by $3.8\%$, $0.2\%$, $2.8\%$ and $4.3\%$.
- **Still drifting.** The four- and three-shift sets $\{1,2,3,5\}$ and $\{1,5,7\}$ are still well below their model values. Their observed ratios are rising: $2.49,2.78,2.89$ and $0.94,1.09,1.19$ at $10^6,10^7,10^8$.

In the model these correlations come entirely from joint local densities: shared small primes, and the conductor blocks where two characters share a prime. Finite-range agreement of this kind supports the model but does not prove it.

**Residue classes (search for a hidden global constraint).** Among the 15936 pair primes below $10^8$, every residue class modulo $\ell=5,\dots,31$ that the model allows is occupied, and none is depleted. The deviations from the leading-order local model have the size of the Selberg–Delange second-order term.

- **Divisibility classes.** A number in a half-dimensional multiplicative set is divisible by an allowed prime $\ell$ with relative excess about $\tfrac12\log\ell/\log Y$. So each class $p\equiv-m_t\pmod\ell$ in which $\ell$ may divide $x_t$ should be inflated by $1+\tfrac{\ell}{\ell-1}\cdot\tfrac12\log\ell/\log Y$, with $1/\log Y$ averaged over the count. The ten such classes agree with this to within $|z|\le2.2$. For example, the class $7\mid a$ has ratio $1.055\pm0.017$ to the other classes, against a predicted $1.072$.
- **Remaining classes.** They are consistent with uniform: $\chi^2=118.3$ on 101 degrees of freedom, $p=0.12$.
- **Control.** The same test was run on all 289372 residual primes, where no extra constraint is in question. There the divisibility classes match the prediction to within $1\sigma$; for example, $1.0725\pm0.0049$ against $1.0717$ at $7\mid a$.
- **One unexplained prime.** At $\ell=17$ the remaining classes give $\chi^2=29.1$ on 12 degrees of freedom ($p=0.004$, about $0.035$ allowing for nine primes). Its pattern, an excess in quadratic-nonresidue classes, recurs in both halves of the range (correlation $0.71$). It is not an empty or depleted class. It is recorded as a check to repeat at $10^9$.
- **Uniformity.** The residual primes alone are *more* uniform than independent sampling would give (remaining-class $\chi^2=53$ on 128); the pair primes are not. We have no explanation.

A hidden global constraint, such as a Hilbert-symbol, genus or class-group condition beyond the conductor conditions $\psi_t(x_t)=1$, would show up as an empty or strongly depleted admissible class. None is seen (only classes modulo single primes $\ell\le31$ were tested; a constraint that couples several primes could leave every such class undepleted). Here $h(-23)=3$ is odd, so $\mathbb Q(\sqrt{-23})$ has a single genus, and $h(-3)=h(-7)=1$. The per-class numbers are in the `pair_residue_test` block of the data file. COMPUTED ONLY.

### Conditional asymptotic and what is missing

**Hypothesis FHL$_\Lambda(S,\psi)$** (prime-weighted Frobenian Hardy–Littlewood; formulated here, not a published conjecture):
$$
\sum_{2\le a\le A}\Lambda(4a-3)\prod_{t\in S_0}1_{\mathcal M_{\psi_t}}(a+t)=(1+o(1))\,\mathfrak S^\psi_S\prod_tc_{\psi_t}\int_2^A\prod_{t\in S_0}(\log u)^{-1/2}\,du .
$$

**Proposition (pair sharpness ⇔ FHL$_\Lambda$; the equivalence is PROVED — REVIEWED in [review_sharpness_singular_series.md](review/review_sharpness_singular_series.md); the asymptotic itself is CONDITIONAL on FHL$_\Lambda$).** FHL$_\Lambda(\{1,5\},J)$ implies $N_{\{1,5\}}(X)\sim C_{1,5}X/(\log X)^{5/2}$ with $C_{1,5}=0.17412\ldots$. Conversely, that asymptotic implies FHL$_\Lambda(\{1,5\},J)$.

*Proof.* Prime powers contribute $O(\sqrt X\log^2X)$. Partial summation converts the $\Lambda$-weighted asymptotic into the count of the all-Jacobi branch, and back. The remaining part of $E_{\{1,5\}}$ is the exponent branch, $N_B\ll X/(\log X)^{32/11-\epsilon}$ (reviewed), which is $o(X/(\log X)^{5/2})$. $\square$

So sharpness of the pair exponent, in the asymptotic form, is *equivalent* to a three-shift prime-weighted Frobenian correlation. That correlation is exactly what Hughes (arXiv:2612.15815, Remark 43) states is out of reach of current methods: "three or more correlated factors remain out of reach, because after Cauchy's inequality a further factor depends on $a$." The obstruction is a genuinely higher-order correlation of several multiplicative functions at parallel forms. It is not parity, level of distribution or pretentiousness ([review_sharpness_literature.md](review/review_sharpness_literature.md) §1.3). No standard named conjecture (Bateman–Horn, Dickson, Schinzel H, EH, GEH, Elliott, Chowla) is known to imply FHL$_\Lambda$; the reasons are in §4.2 of that report.

**Lower bounds (OPEN).** No result found gives $N_{\{1,5\}}(X)\gg X/(\log X)^A$ for any $A$, or even infinitude. The closest prime-weighted results with two conditions are Nath–Xie (one support condition and one almost-prime condition, $\gg x/(\log x)^{5/2}$) and Friedlander–Iwaniec's hyperbolic prime number theorem ($r$-weights, under EH). Iwaniec's half-dimensional lower sieve, which would give the case $S=\varnothing$, uses sieving limit $\beta=1$ at dimension $1/2$. For $S=\varnothing$ the bound $R(X)\gg X/(\log X)^{3/2}$ appears to follow directly from Iwaniec 1972, Theorem 1, (1.1), a refereed source, with $(D,A,B)=(-3,-3,4)$ ([review_sharpness_literature.md](review/review_sharpness_literature.md) §2). Iwaniec's constant $\Omega_{A,B,D}$ is positive by FHRSS's tables, but this has not yet been checked against Iwaniec's own tables, so Corollary 3 keeps its FHRSS label until it is. Three simultaneous half-dimensional supports have dimension $3/2$ and would need level of distribution beyond $X$. Parity blocks the remaining configurations. Relaxing primality of $p$ removes one factor but leaves an unweighted three-point Frobenian correlation at parallel forms, which is also open. A two-variable route through norm forms ($x_t=N_t(\alpha_t)$ primitive) counts points on an intersection of two quadrics in six variables, weighted by representation numbers, and converting to indicators again needs a multiplicative correlation.

### The triple and arbitrary $S$

**Triple $\{1,5,7\}$.** Here $m_7=31$ is prime, $(q/31)=(-31/q)$, the field is $\mathbb Q(\sqrt{-31})$ with $h=3$, and $c_{-31}=0.672667$. The four characters $(\cdot/3),(\cdot/7),(\cdot/23),(\cdot/31)$ have rank $4$, and the compositum has degree $16$. The computed exponent is $\kappa=1+4/2=3$ from the local roots (not assumed), and $\mathfrak S_{1,5,7}=9.19249$ is positive by the general argument, so $C_{1,5,7}=0.18052$. The all-Jacobi triple branch has 80, 1500 and 4125 primes below $10^6$, $3\cdot10^7$ and $10^8$; obs./1st is $0.993$ and obs./SD2 is $1.081$ at $10^8$. The full $E_{\{1,5,7\}}$ has 5483 primes below $10^8$. The other 1358 are lower-order branches: 219 through the shift-5 exponent branch, and 1139 non-Jacobi failures at $m=31$, which is not a safe prime (order-5 and order-3 subgroup traps, local dimension at least $5/6$). HEURISTIC + COMPUTED.

**Arbitrary $S$: shared characters, rank and local zeros.** [`erdos_shift_character_law.py`](erdos/erdos_shift_character_law.py) tabulates every shift $t\le50$ (86 s; output [`data/erdos_shift_character_law_1e8.json`](data/erdos_shift_character_law_1e8.json)). The Jacobi character of shift $t$ depends only on the primes with odd exponent in $m_t$, so different shifts can share it. Below $t=50$ the shared characters are:
- $(\cdot/3)$ at $t=0,6,18,36$;
- $(\cdot/7)$ at $t=1,15,43$;
- $(\cdot/11)$ at $t=2,24$;
- $(\cdot/15)$ at $t=3,33$;
- $(\cdot/19)$ at $t=4,42$.

Among the sets $S\subseteq\{1,\dots,20\}$ with $|S|\le3$, 383 have Jacobi characters of $\mathbb F_2$-rank below $|S_0|$. They keep the exponent $\tfrac32+\tfrac{|S|}2$; only the conductor factor changes. For example, $S=\{6\}$ has rank $1$, because $(x_6/3)=(p/3)=1$ is automatic. Its conductor factor is $9/2$, twice the $9/4$ that two independent characters would give.

The script also computes every local factor exactly for each $S\subseteq\{1,\dots,24\}$ with $|S|\le3$ (2324 sets) and each choice of leading branches (6801 choices). No Jacobi-branch choice has a zero factor, as Theorem 7 requires. No set has all its leading branches zero, so the singular series never collapses. Non-Jacobi branches can be locally dead: 16 of the 78 leading branches of single shifts $t\le50$ are. Some die at $2$: for $t=3$ with $\psi=(\cdot/3)$, $t$ is odd, so $x_3=a+3$ is even, but $\psi(2)=-1$. Others die at the conductor prime $3$: residuality forces $a\equiv1\pmod3$, so $3\mid x_t$ whenever $t\equiv2\pmod3$, and a branch with $\psi(3)=-1$ is dead; for example $t=8$ ($m=35$) with $\psi=(\cdot/7)$, since $3\mid x_8$ and $(3/7)=-1$. All 16 dead single-shift branches die at $2$ or at $3$ in this way. Dead branches only remove terms from $C_S$.

**Which shift to add to $\{1,5\}$: the model against the data (HEURISTIC against COMPUTED).** For $t\le50$, $t\ne1,5$, let $\varrho_t=C_{\{1,5,t\}}/C_{\{1,5\}}$, summed over the live leading branches. The data file calls this ratio `kappa`; it is not the sieve dimension $\kappa(S)$. The model predicts that a fraction $\varrho_t(\log X)^{-1/2}$ of the $\{1,5\}$ survivors also fail shift $t$ through a leading branch. Ranked against the exact failure rates among the 16558 survivors below $10^8$:

| rank | smallest $\varrho_t$ (model) | exact rate | smallest exact rate | $\varrho_t$ |
|---|---|---:|---|---:|
| 1 | $t=40$ ($m=163$), $\varrho=1.003$ | $0.926$ | $t=7$ ($m=31$), $0.331$ | $1.037$ |
| 2 | $t=7$ ($m=31$), $1.037$ | $0.331$ | $t=17$ ($m=71$), $0.356$ | $1.106$ |
| 3 | $t=47$ ($m=191$), $1.079$ | $0.448$ | $t=11$ ($m=47$), $0.363$ | $1.210$ |
| 4 | $t=17$ ($m=71$), $1.106$ | $0.356$ | $t=2$ ($m=11$), $0.379$ | $1.351$ |
| 5 | $t=41$ ($m=167$), $1.167$ | $0.484$ | $t=9$ ($m=39$), $0.385$ | $1.281$ |

The model ranks the *leading-branch* counts well. The Spearman correlation between $\varrho_t$ and the observed leading counts is $0.95$. For the 38 shifts with one live leading branch, observed/predicted lies between $1.03$ and $1.15$, the same secondary-term excess as the pair itself.

The model is a poor guide to the *exact* finite failure rates: the Spearman correlation is only $0.58$. The difference is the non-leading failures, which the model treats as lower order:
- They are $8\%$ of the survivors at $m=71$ and $71\%$ at $m=163$.
- The leading-branch share stays between $22\%$ and $35\%$ for every prime $m_t$.

*Heuristic explanation.* A survivor's $x_t$ has about $\log\log X\approx3$ prime factors at this size. So $x_t^2$ has only a few dozen divisors to place in the two target classes modulo $m_t$. These failures decay against the leading branch only by a power of $\log X$ offset by Poisson factors in $\log\log X$. The asymptotic ranking is therefore not visible at $10^8$, and plausibly not at any feasible $X$, and the finite-cover search picks $\{1,5,7\}$, as the exact ranking does.

Among prime $m_t$, the two highest rates occur at the class-number-one moduli $163$ and $67$ ($43$ is fifth). But the class number does not explain the rates in general: over the 21 prime $m_t$, the Spearman correlation between $h(-m_t)$ and the exact rate is $-0.31$. (An earlier version said $-0.12$; the referee could not reproduce it, and neither could we.) By contrast $h(-m_t)/\sqrt{m_t}$, which is proportional to $L(1,\chi_{-m_t})$, has Spearman correlation $-0.64$ with the exact rate over the same moduli. That is COMPUTED ONLY and unexplained.

There is a further caveat for composite $m_t$. For the 10 shifts with two or more live branches ($t=12,18,22,24,28,30,36,42,46,48$), observed/predicted is $0.57$–$0.92$, and the predicted rate for $t=48$ (four branches) even exceeds $1$. Summing branch constants counts twice the primes that lie in two branches at once. Their factor classes lie in an index-4 subgroup, which is lower order by only $(\log X)^{-1/4}\approx0.48$ at $10^8$. Conjecture B's sum over branches is asymptotically right, but at finite $X$ it overcounts.

**Conjecture B (HEURISTIC; refines Conjecture A).** Restrict to residual primes. For every finite set $S$ of shifts,
$$
N_S(X)\sim C_S\frac{X}{(\log X)^{3/2+\lvert S\rvert/2}},\qquad C_S=\sum_\psi C^\psi_S,
$$
summed over all choices of leading branches $\psi_t$ (odd quadratic characters modulo $m_t$, $t\in S$). The non-leading branches (quotient traps of index at least $3$, and bounded-$\Omega$ exponent failures) are $o$ of the main term. $C_S\ge C^J_S>0$ for every $S$, by Theorem 7. The exponent does not depend on the character rank; the constant does, by the factor $2^{\lvert S_0\rvert-r}$ in the conductor term.

### What this means for finite covers

Under Conjecture B every finite shift set leaves about $C_SX/(\log X)^{3/2+\lvert S\rvert/2}$ residual primes uncovered, a proportion $\asymp(\log X)^{-\lvert S\rvert/2}$ of all residual primes. Theorem 7 proves the local half of this unconditionally: no finite $S$ has a congruence (singular-series) obstruction, so no argument that uses only congruence conditions on $p$ can show that a finite $S$ covers every residual prime. A proof that some finite $S$ covers every residual prime would have to use a genuinely global input, and the singular-series data give no hint of one. **The finite-cover search should be retired as a proof strategy**; its data remain useful as tests of the model. Productive directions are:
1. conditional sharpness (the FHL$_\Lambda$ proposition above) and the one-shift asymptotic for $R(X)$;
2. a growing shift range: the model predicts that the minimal shift is unbounded, slowly growing with $p$;
3. methods that are not congruence-local.

## Counterexample: shifts 1 to 7 do not always suffice

The prime $p=118801$ is residual: $p\equiv1\pmod{24}$ and $(p+3)/4=29701=7\cdot4243$, with $7\equiv4243\equiv1\pmod3$. Shifts $s=1,\dots,13$ all fail, and the first successful shift is $s=14$:

$$
\frac4{118801}=\frac1{29715}+\frac1{59875704}+\frac1{84724121160}.
$$

Nine of the thirteen failures are forced by Lemma 2, because every prime factor of $x$ has symbol $+1$:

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

The original divisor search in [`erdos_shift_search.py`](erdos/erdos_shift_search.py) confirms both minimal shifts independently.

**These large shifts are already known.** Write $x(p)$ for the least first denominator in any representation of $4/p$ ([OEIS A257839](https://oeis.org/A257839)). For $p\equiv1\pmod4$, our minimal shift is $s=x(p)-(p+3)/4$, and $m=4x(p)-p$. [OEIS A400619](https://oeis.org/A400619) lists the primes at which $4x(p)-p$ sets a record, and [A400620](https://oeis.org/A400620) lists the record values, from a search of all primes below $4\cdot10^{11}$ (M. Witteveen, October 2026). Their records $73$, $1129$, $1201$, $21169$, $118801$, $8803369$, with values $7$, $11$, $23$, $31$, $59$, $107$, are exactly ours. The next record is $p=119945383009$, with value $111$, that is, $s=27$. We confirmed that this prime is residual and that its minimal shift is $27$; we did not check that it is a record. Bello-Hernández, Benito, and Fernández [2026] also note that $8803369$ needs $k=107$, where their $k$ is our $m$. Our search is therefore an independent check of known data, not a new discovery.

### Search below $10^8$

[`erdos_shift_criterion.py`](erdos/erdos_shift_criterion.py) applies Lemma 1, factoring only $x$. It finds 289372 residual primes below $10^8$. All of them have a solution with $s\le26$. Record minimal shifts occur at

| $p$ | 73 | 1129 | 1201 | 21169 | 118801 | 8803369 |
|---|---:|---:|---:|---:|---:|---:|
| minimal $s$ | 1 | 2 | 5 | 7 | 14 | 26 |
| $m=4s+3$ | 7 | 11 | 23 | 31 | 59 | 107 |

The full distribution is in [`data/erdos_shift_criterion_1e8.json`](data/erdos_shift_criterion_1e8.json). Lemma 2 suggests why records keep appearing. A prime fails shifts $1,\dots,S$ whenever each of $a+1,\dots,a+S$ has only prime factors with symbol $+1$ modulo the corresponding $m$. These are conditions on the factorizations of $S$ different integers, not on $p$ modulo a fixed number, so we do not expect a congruence argument to exclude them. We expect the minimal shift to be unbounded, but this is a heuristic, not a theorem. The records grow slowly: after $s=26$ at $p\approx8.8\cdot10^6$, the next record, $s=27$, appears only at $p\approx1.2\cdot10^{11}$.

### Reproducing the computations

The scripts need Python 3.10 or later and [SymPy](https://www.sympy.org/):

```sh
pip install -r requirements.txt
python3 research/erdos/erdos_shift_search.py                                 # divisor search, p < 100000
python3 research/erdos/erdos_shift_criterion.py --limit 100000000 --smax 60  # criterion search, about 1 minute
python3 research/erdos/erdos_shift_theorems_check.py --limit 100000000       # Theorems 1 and 2, about 1 minute
```

All scripts verify every representation they report with exact rational arithmetic. The criterion script also checks Lemma 2 on every shift it tries and confirms that the counts sum correctly. It tries shifts in order and stops at each prime's first success, so its per-shift failure counts cover only the shifts tried before that point. Below $100000$, the two search scripts agree exactly.

**What the computations do and do not show.**

- **They do show** that the statements are not contradicted for any residual prime in the tested ranges, and that the implementations do not contain an algebra or coding mistake that shows up there.
- **They are not proofs.** Every theorem here is about all residual primes, so no finite check reduces it to a computation. Only the written proofs establish the theorems.
- **They cover a weaker range than the counts suggest.** The checks were written after the theorems, to match them. An error that only appears for large $x$, or for factorizations with many repeated primes, could be missed. Theorem 5, for example, is actually exercised only for $m=7,11,23$.

**How independent the second-opinion programs are.**

- **Not shared.** The referee programs in [review/](review/) import no repository code and do not use SymPy; they factor with their own NumPy sieves. They decide each shift by enumerating every divisor of $D^2$ with $D=px$, without using Lemma 0 or Lemma 1, and verify every solution with exact fractions. They also rebuild the witness divisor named in each case of each proof and check that it gives a solution.
- **Shared:**
  - the definition of residual primes, and the theorem statements being tested;
  - the classical reduction $(my-D)(mz-D)=D^2$, which is elementary but common to both programs;
  - the referee read our proofs before writing its code, so the check was not blind;
  - both programs were written by AI agents of the same model family, so a shared misconception is possible.
- **No divisor theory at all.** The checks that loop directly over $y$ cover only $p<10^4$.
- **No generated data or intermediate tables** were passed between the two sets of programs.

**Reproducibility.** [`erdos/make_manifest.py`](erdos/make_manifest.py) writes [`data/MANIFEST.json`](data/MANIFEST.json). For every saved output it records:

- the SHA-256 and size;
- the exact command, the generating script, and that script's SHA-256;
- the runtime and versions the output reports;
- the git commit and whether the working tree was dirty;
- the Python, SymPy and NumPy versions, and the machine.

Refresh the manifest from the pinned project environment with `.venv/bin/python research/erdos/make_manifest.py` from the repository root. No computation uses random numbers.

**Review status and credit (2026-12-13).**

- **Known before us.** Lemma 1 is Bradford's criterion (also Dahan 2026a, Thm 2.6). Lemma 2, Lemma 3, Theorem 1 and Theorem 4 item 1 are in Dahan's 2026 preprints. Lemma 2 and Lemma 3 also appear in Jiang's withdrawn v1. Corollary 2 is Ionascu–Wilson in congruence form. Credit lines are given at each result. Two separate readings of Dahan's papers, by our forum agent and our literature agent, agree on the theorem numbers. A third reading confirmed the statements of Thm 2.9 and Thm 4.7 from partial text.
- **Not found elsewhere** in the sources listed in [literature_connections.md](extra_info/literature_connections.md), nor in the openai/math manuscript collection (checked at commit `0a7d702`; see [review/review_openai_math_collection.md](review/review_openai_math_collection.md)): Theorem 2 (shift 3), the exact form of Theorem 3 (shift 2), Theorem 4 items 2–3, Theorem 5 and Corollary 3. Not finding them is not proof that they are new.
- **Reviews.** An independent audit (2026-12-12) found Lemmas 0–2 correct. A second review (2026-12-13, [review/review_theorems_1_2.md](review/review_theorems_1_2.md)) checked Theorem 1, Theorem 2 and the first corollary line by line, and with its own program through $5\cdot10^8$. That program shares no code with ours. It found Theorem 1 and the corollary correct, and Theorem 2 correct with one compressed step, now written out.
- **Second referee report (2026-12-13, [review/review_theorem3_lemma3_theorem4.md](review/review_theorem3_lemma3_theorem4.md)).** Two new standalone programs, sharing no code with ours, reproduce every count to $10^8$. They also check Theorem 5 to $10^8$.
  - Correct: Theorem 3, Lemma 3, the Type II reformulation, Theorem 5.
  - Correct with fixes: Corollary 2 and Theorem 4. The fixes are now made: the full proof of Corollary 2, the sieve hypotheses written out, the remark after Lemma 3, and the scope of the Theorem 5 computation.
- **New review (2026-12-13).** An independent referee reconstructed Theorem 6, checked the sieve hypotheses and exceptional cases, and found the proof correct after making the empty-set convention and finite small-$p$ qualification explicit. Theorem 6 is now reviewed.
- **New review (2026-12-13).** The exact general-modulus ratio-set quotient theorem, the two-prime trap, and the Dahan comparison are independently reviewed in [review_ratio_quotient.md](review/review_ratio_quotient.md). A separate referee reviewed the Chebotarev/Dirichlet construction in [review_infinite_obstruction_moduli.md](review/review_infinite_obstruction_moduli.md), limited to factorization-level traps. The comparison confirms (K) is strictly sufficient on Dahan's common domain; priority remains undetermined.
- **Sharpness section reviewed (2026-12-13, [review/review_sharpness_singular_series.md](review/review_sharpness_singular_series.md)).** The referee found every proof correct: Lemma 4, Theorem 7, convergence and positivity of the singular series, the rank law, and the FHL$_\Lambda$ equivalence. It asked for statement fixes (F1, F2, F4, F5) and corrections to the data commentary; all are applied. Its program, which shares no code with ours, reproduces the counts and constants. It could not obtain Iwaniec 1972.
- **Conditional.** Corollary 3 assumes FHRSS Proposition 3.8. Its application and conditional deduction are independently reviewed; the cited proposition's analytic proof has not been independently reconstructed. The residual-prime / quadratic-form equivalence is independently reviewed in [review_residual_form.md](review/review_residual_form.md). The $E_{\{1,5\}}$ necessary-condition proposition and exact $E_{\{1,5,7\}}$ quotient criterion are reviewed; all finite pair/triple profile classifications remain **COMPUTED ONLY**.
- **New multi-shift scope.** Literature search found generic simultaneous fixed-shift upper bounds in unrefereed work (Math Discoveries, Theorem 2; HexagonMath, Theorem 1.1), but no fixed-pair factorization compatibility theorem in the bounded targeted search. The latter is not a priority claim. Full references and scope are in [literature_connections.md](extra_info/literature_connections.md).
- **The ledger.** [worklog/claims_ledger.md](worklog/claims_ledger.md) gives every result separate priority, proof, review and computation statuses, and is authoritative where this prose is ambiguous.

## Next questions

In priority order:

1. **Strengthen the $E_{\{1,5\}}$ structure.** Classify or count the shift-5 nonresidue branch \(\Omega_{23}(x_5)\le10\) under the shift-1 factor restriction. The scan to \(10^8\) only observes \(\Omega=3,4\); it proves no sharpening.
2. **Compress the exact $E_{\{1,5,7\}}$ test.** Identify a small set of arithmetic families behind the quotient conditions and explain the 5,483 failures below \(10^8\).
3. **General pair theorem.** Exploit \(x_b-x_a=b-a\) together with the different quotient groups and target cosets; no general compatibility theorem is proved.
4. **Select a fourth shift structurally.** The finite best four-set is \(\{5,9,11,17\}\), but no proof-level triple families yet support a structural choice.
5. **Extend Theorem 6(b) to every shift.** Failures beyond tame shifts, especially \(m=19,31,43\), remain unbounded.
6. **FHRSS source proof.** Independently reconstruct the cited half-dimensional sieve proof if unconditional validation of the residual-prime lower bound is needed. The Corollary 3 application and conditional deduction are already reviewed.
7. **Recursive elimination and lower bounds.** No theorem currently guarantees that an added shift removes an entire obstruction family or proves a finite shift cover.
8. **Lean formalisation** of definitions → Lemma 0 → Lemma 1 → Lemma 2 → Theorems 2 and 3.
9. **Sharpness of the pair exponent.** Prove Hypothesis FHL$_\Lambda$ for $\{1,5\}$, or any lower bound $N_{\{1,5\}}(X)\gg X/(\log X)^A$; see "Is the 5/2 exponent sharp?". The obstruction is a three-factor prime-weighted correlation (Hughes, Remark 43). Theorem 7 shows that no congruence argument can produce a finite cover.
10. **Iwaniec 1972 as the source for Corollary 3.** Confirm $\Omega_{A,B,D}>0$ for $(D,A,B)=(-3,-3,4)$ in Iwaniec's own tables, then cite his Theorem 1, (1.1) for $R(X)\gg X/(\log X)^{3/2}$.
11. **Residue check at $\ell=17$.** Repeat the pair residue-class test at $10^9$ to see whether the nonresidue excess at $\ell=17$ persists.

## References

- M. Bello-Hernández, M. Benito, and E. Fernández, [“A divisor parametrization for the Erdős–Straus conjecture”](https://arxiv.org/abs/2606.10922), arXiv:2606.10922 (2026).
- T. F. Bloom, [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242), accessed 2026-12-12.
- K. Bradford, [“Elemental patterns from the Erdős Straus conjecture”](https://arxiv.org/abs/2403.16047), arXiv:2403.16047 (2024).
- K. Bradford, [“A solution to the Straus–Erdős conjecture”](https://arxiv.org/abs/2602.11774), arXiv:2602.11774 (2026). A claimed proof; not verified.
- C. Elsholtz and T. Tao, [“Counting the number of solutions to the Erdős–Straus equation on unit fractions”](https://arxiv.org/abs/1107.1010), *Journal of the Australian Mathematical Society* 94 (2013), 50–105. Section and proposition numbers above follow the arXiv version.
- Spiridon Mihnea and Dumitru C. Bogdan (names as listed on arXiv), [“Further verification and empirical evidence for the Erdős–Straus conjecture”](https://arxiv.org/abs/2509.00128), arXiv:2509.00128 (2025). Not peer reviewed.
- B. Dahan, [“Sieve dimension and search depth for the Erdős–Straus conjecture, $n\equiv1\pmod{24}$”](https://arxiv.org/abs/2608.24035), arXiv:2608.24035, v1 25 Aug 2026, v2 5 Nov 2026 (cited as Dahan 2026a; v2 numbering). Not peer reviewed.
- B. Dahan, [“Composite witness sieves, Kneser–Plancherel containers, and the exponent 5/7 for the Erdős–Straus conjecture”](https://arxiv.org/abs/2611.08717), arXiv:2611.08717 (5 Nov 2026; cited as Dahan 2026b). Not peer reviewed.
- E. Fuchs, C. Hsu, J. Rickards, D. Schindler, and K. E. Stange, [“Primes represented by shifted quadratic forms: on primitivity and congruence classes”](https://arxiv.org/abs/2504.20289), arXiv:2504.20289 (2025) (cited as FHRSS 2025).
- E. J. Ionascu and A. Wilson, [“On the Erdős–Straus conjecture”](https://arxiv.org/abs/1001.1100), *Rev. Roumaine Math. Pures Appl.* 56 (2011), 21–30.
- X. Jiang, [“Counting Type I and Type II solutions of the Erdős–Straus equation”](https://arxiv.org/abs/2609.09204v1), arXiv:2609.09204, v1 (5 Sep 2026); withdrawn in v2 (13 Sep 2026).
- L. J. Mordell, *Diophantine Equations*, Academic Press, 1969.
- OEIS Foundation, [A257839](https://oeis.org/A257839), [A400619](https://oeis.org/A400619), and [A400620](https://oeis.org/A400620), accessed 2026-12-12.
- S. E. Salez, [“The Erdős–Straus conjecture: new modular equations and checking up to $N=10^{17}$”](https://arxiv.org/abs/1406.6307), arXiv:1406.6307 (2014).
- H. Halberstam and H.-E. Richert, *Sieve Methods*, Academic Press, 1974.
- C. Pomerance and A. Weingartner, [“Exceptions to the Erdős–Straus–Schinzel conjecture”](https://arxiv.org/abs/2511.16817), arXiv:2511.16817 (2025).
- D. Trybushnyi, [“The exponent 3/4 for the exceptional sets of the equations $K/n=1/x+1/y+1/z$”](https://arxiv.org/abs/2611.14167), arXiv:2611.14167 (2026). Not peer reviewed.
- K. Yamamoto, “On the Diophantine equation $4/n=1/x+1/y+1/z$”, *Mem. Fac. Sci. Kyushu Univ. Ser. A* 19 (1965), 37–47.
- J. Friedlander and H. Iwaniec, *Opera de Cribro*, AMS Colloquium Publications 57, 2010.
- H. Iwaniec, “Primes of the type $\varphi(x,y)+A$ where $\varphi$ is a quadratic form”, *Acta Arithmetica* 21 (1972), 203–234.
- A. Schinzel, on polynomial solutions of $4/n=1/x+1/y+1/z$, *Functiones et Approximatio Commentarii Mathematici* 28 (2000), 187–194, as cited by Elsholtz and Tao and by Salez.
- E. W. Weisstein, [“Erdős–Straus Conjecture”](https://mathworld.wolfram.com/Erdos-StrausConjecture.html), *MathWorld*, for a status summary and further references.
- Hughes, [“Two-point Chowla and multiplicative functions at shifted primes”](https://arxiv.org/abs/2612.15815), arXiv:2612.15815, v1 (2026). Not peer reviewed. Theorems 3, 5, 7, Corollary 8 and Remark 43 are used in “Is the 5/2 exponent sharp?”.
- Nath and Xie, *Acta Arithmetica* 223 (2026), 51–82, [arXiv:2501.16723](https://arxiv.org/abs/2501.16723), Theorem 1.1.
- T. Freiberg, P. Kurlberg and L. Rosenzweig, *Commun. Number Theory Phys.* 11 (2017), 837–877, [arXiv:1701.01157](https://arxiv.org/abs/1701.01157), Conjecture 1.1.
- J. Friedlander and H. Iwaniec, “Hyperbolic prime number theorem”, *Acta Mathematica* 202 (2009), 1–19 (cited via Nath–Xie; not consulted).
- G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., AMS, 2015, Ch. II.5 (the Selberg–Delange method).
