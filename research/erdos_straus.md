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

**Relation to prior work.** Dahan's Theorem 2.10 applies a Kneser quotient criterion to intersections of blind sets over prime shifts. The present proposition concerns the factorization progressions for one fixed shift. These are related uses of Kneser, but we have not established that the formulations are equivalent or that this single-shift criterion appears in prior work. Priority for this formulation is therefore **undetermined**; see the comparison in [`literature_connections.md`](extra_info/literature_connections.md).

When $m=2r+1$ is a safe prime, $K$ has prime order $r$, so (K') has only the trivial-subgroup check. For a factor $q\not\equiv\pm1\pmod m$, its image in $K$ has order $r$. In (K'), its contribution is at least $\min(e_q,r-1)$, except that the distinguished $q_0$ contributes at least $\min(e_{q_0},r)-1$; if $q_0\equiv-1\pmod m$, it contributes $0$ and is excluded from $\Omega_m$. Thus $\Omega_m(x)\ge r$ forces the sum in (K') to be at least $r-1$, recovering Theorem 5. For non-safe moduli, (K') makes the relevant subgroup orders explicit; it is a sufficient criterion, not a necessary condition for shift success.

**Why $m=31$ fails the $\Omega_m$ threshold.** Here $K$ has order $15$, and $H=\langle2\rangle=\{1,2,4,8,16\}$ has order $5$ because $2$ has order $5$ modulo $31$. For $x=2^{14}q_0$ with $q_0=179$ or $347$, the distinguished factor has exponent one, so $B_{q_0}=\{1\}$; meanwhile $B_2=\{2^j:0\le j\le28\}=H$. Hence $B=H$, and (K) fails at this subgroup: its left side is $0$, while $|K|-|H|=10$. The full divisor residues of $x^2$ modulo $31$ are

$$
\{1,2,3,4,5,6,8,9,10,12,16,17,18,20,24\}.
$$

The Type I target is $23$ in both examples. The Type II target $-x$ is $19$ for $q_0=179$ and $28$ for $q_0=347$. All three targets are absent from the divisor-residue set, proving that both shifts fail despite $\Omega_{31}(x)=15$. The subgroup test identifies the obstruction, while the divisor-residue check—not failure of (K)—establishes failure.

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

> **Provisional — external proof check and independent review pending.** The parameter substitution, local condition, and inclusion of the primes counted by FHRSS Proposition 3.8 among residual primes have been checked. The proposition's half-dimensional sieve proof has not been independently audited, and Corollary 3 itself has not been independently reviewed.

**Corollary 3.** Assume [FHRSS 2025, Proposition 3.8], which appears in an unrefereed preprint. Then $R(X)\asymp X/(\log X)^{3/2}$, and

$$
\frac{N_{\{1\}}(X)}{R(X)}=O\!\left((\log X)^{-1/2}\right),\qquad
\frac{N_{\{1,3\}}(X)}{R(X)}=O\!\left((\log X)^{-1}\right).
$$

In particular, almost all residual primes succeed at shift $1$.

*Proof.* The lower bound above and Theorem 4.1 give $R(X)\asymp X/(\log X)^{3/2}$. Divide Theorem 4.2 and Theorem 4.3 by this lower bound. $\square$

**Status.** The substitution into Proposition 3.8 is $f=u^2+uv+v^2$, $D=-3$, $a=1$, $A=-3$, $B=4$, $\bar m=1$, and $\ell=1$. Thus $\gcd(a,2D)=1$, $\gcd(A,B)=1$, and $2\mid AB$; the congruence hypotheses for $\bar m$ are automatic. FHRSS Lemma 4.1 supplies the required local admissible pair in this case. The paper's proof of Proposition 3.8 has not been independently audited; the proof of Corollary 3 here is also unreviewed. So the corollary remains **provisional, conditional on the FHRSS preprint**. The predicted decay $(\log X)^{-1/2}$ fits the slow fall in the shift-1 failure share, from $21.6\%$ to $18.7\%$.

## A general law for several shifts

Theorems 1–5 treat one shift at a time. This section asks how the set of residual primes that defeat *several* shifts shrinks, as each shift is added.

**Notation.** Write $m_s=4s+3$. For a finite set $S$ of shifts, let

$$
N_S(X)=\#\{p\le X:\ p\text{ residual},\ m_s<p\text{ and shift }s\text{ fails, for every }s\in S\},
$$

and let $L_S(X)$ count those residual $p\le X$ for which, for every $s\in S$, the failure is forced by Lemma 2. That is, every prime factor $q$ of $(p+m_s)/4$ has $\left(\frac q{m_s}\right)=1$. So $L_S(X)\le N_S(X)$. Call a shift $s$ **tame** if $s=3$ or $m_s$ is a safe prime. The tame shifts begin $s=1,2,3,5,11,14,20,26,41,44$.

**Theorem 6.**

- **(a)** For every finite set $S$ of shifts, $L_S(X)\ll_S X/(\log X)^{3/2+|S|/2}$.
- **(b)** If every shift in $S$ is tame, then $N_S(X)\ll_S X/(\log X)^{3/2+|S|/2}$.

The implied constants depend only on $S$ and are effective.

*Proof.* Let $L=4\max_{s\in S}m_s$, and let $z=X^{\delta}$ with $\delta=\delta(S)>0$ small, fixed below. We sieve by the primes $L<\ell\le z$. For such $\ell$, the residues $0$, $-3$, and $-m_s$ for $s\in S$ are pairwise distinct modulo $\ell$, since their differences $3$, $m_s$, $4s$, and $4(s-t)$ are nonzero and smaller than $\ell$. Write $\chi_s$ for the Jacobi symbol modulo $m_s$. It is a real nonprincipal character, because $m_s\equiv3\pmod4$ is not a square, so $\chi_s(\ell)=-1$ for exactly half of the reduced classes modulo $m_s$.

Fix a residual prime $p>z$, and suppose every shift in $S$ fails. By Lemma 2 and Theorem 2, and for safe primes by Theorem 5, each $s\in S$ satisfies at least one of the following, with $x_s=(p+m_s)/4$:

- **(A)** every prime factor $q$ of $x_s$ has $\chi_s(q)=1$. This is always the case for $s=3$, by Theorem 2, and is the definition of the set counted by $L_S$.
- **(B)** $m_s$ is a safe prime, $m_s=2r_s+1$, and $\Omega_{m_s}(x_s)<r_s$. That is, $x_s$ has fewer than $r_s$ prime factors $\not\equiv\pm1\pmod{m_s}$, counted with multiplicity.

So $N_S(X)\le z+\sum_\tau N_\tau(X)$, where $\tau$ runs over the choices of (A) or (B) for each $s$, with (A) forced for $s=3$. For (a), take only the all-(A) choice.

Fix $\tau$, and let $B_\tau$ be the set of shifts assigned (B). For a prime $\ell$, define $\Omega_\tau(\ell)$ to contain:

- $0$;
- $-3$ if $\ell\equiv2\pmod3$;
- $-m_s$ if $s\notin B_\tau$ and $\chi_s(\ell)=-1$;
- $-m_s$ if $s\in B_\tau$ and $\ell\not\equiv\pm1\pmod{m_s}$.

Exactly as in Theorem 4, $p$ avoids $\Omega_\tau(\ell)$ modulo every $\ell\in(L,z]$, with one exception. For $s\in B_\tau$, the set $E_s$ of primes $\ell\in(L,z]$ with $\ell\not\equiv\pm1\pmod{m_s}$ and $\ell\mid x_s$ may be nonempty, but has fewer than $r_s$ elements. Since $\ell$ is odd and greater than $L$, a prime cannot divide two different $p+m_s$, so the sets $E_s$ are disjoint.

Fix such sets $E=(E_s)$ and put $d_E=\prod_s\prod_{\ell\in E_s}\ell\le z^{K}$, where $K=\sum_s r_s$. Then $p\equiv-m_s\pmod\ell$ for $\ell\in E_s$, so $p$ lies in one class $c_E$ modulo $d_E$, and $p$ avoids $\Omega_\tau(\ell)$ for every $\ell\in(L,z]$ not dividing $d_E$.

Apply the upper-bound sieve (Theorem 4) to $\mathcal A_E=\{n\le X:\ n\equiv c_E\pmod{d_E}\}$, with the primes $L<\ell\le z$ that do not divide $d_E$. For squarefree $e$ made of such primes, the count in the relevant classes is $X\omega(e)/(d_Ee)+O(\omega(e))$. The remainder terms total $\ll z^2(\log z)^{O(1)}$, and the main term is at least $X/z^{K}$. So with $\delta(K+3)\le1/2$, the remainders are negligible, and the sieve gives

$$
\#\{p\in\mathcal A_E\text{ surviving}\}\ll_S\frac X{d_E}\prod_{L<\ell\le z}\Bigl(1-\frac{|\Omega_\tau(\ell)|}{\ell}\Bigr)\prod_{\ell\mid d_E}\Bigl(1-\frac{|\Omega_\tau(\ell)|}{\ell}\Bigr)^{-1}.
$$

The last product is at most $2^{K}$, because $|\Omega_\tau(\ell)|\le2+|S|<\ell/2$. By the prime number theorem in progressions modulo $3\prod_sm_s$, the average of $|\Omega_\tau(\ell)|$ over primes is

$$
\kappa_\tau=1+\tfrac12+\sum_{s\notin B_\tau}\tfrac12+\sum_{s\in B_\tau}\Bigl(1-\tfrac2{m_s-1}\Bigr).
$$

So the first product is $\asymp_S(\log X)^{-\kappa_\tau}$. Summing over $E$ gives a factor $\sum_E1/d_E\le\prod_{s\in B_\tau}\bigl(\sum_{k<r_s}(\sum_{\ell\le z}1/\ell)^k\bigr)\ll_S(\log\log X)^{K}$. Hence $N_\tau(X)\ll_SX(\log\log X)^{K}(\log X)^{-\kappa_\tau}$.

If $B_\tau$ is empty, then $K$ can be taken to be $0$ and $\kappa_\tau=\tfrac32+\tfrac{|S|}2$. Otherwise each $s\in B_\tau$ has $m_s\ge7$, so it contributes $1-\tfrac2{m_s-1}\ge\tfrac23=\tfrac12+\tfrac16$. Then $\kappa_\tau\ge\tfrac32+\tfrac{|S|}2+\tfrac16$, and the factor $(\log\log X)^{K}$ is absorbed. $\square$

**Prior work.** Part (a) uses the same mechanism as Dahan 2026a, Thm 4.3: each independent quadratic-character condition adds $\tfrac12$ to the sieve dimension. His Thm 4.3 bounds primes $p\equiv1\pmod{24}$ without our residual condition, which is why his exponent is $1+|P|/2$ and ours is $\tfrac32+|S|/2$. We count (a) as **rediscovered in substance**. Part (b) counts *actual* failures, including exponent failures, for tame shifts, using Theorems 2 and 5. We did not find it stated; it is **apparently original** and **not yet reviewed**.

**Answer to "what does one more shift buy?"** Each tame shift added to $S$ lowers the upper bound by a factor $(\log X)^{-1/2}$. Theorem 4 is the case $S=\{1\}$ or $\{1,3\}$. Shift 2 now fits too: $N_{\{1,2,3\}}(X)\ll X/(\log X)^3$, a bound Theorem 4 could not give because of case (b) of Theorem 3. Theorem 5 is what removes that obstacle.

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

**The shifts are correlated, but only by a constant.** The share of residual primes failing all of $S$, divided by the product of the single-shift shares, is close to $1$ for $\{2,3\}$ ($1.04$ at $10^8$). It is $1.78$ for $\{1,3\}$, and $2.24$ for $\{1,2,3\}$. These ratios hardly move between $10^7$ and $10^8$, so the dependence sits in the constant, not in the exponent.

It comes from small primes, which the sieve dimension ignores. For example, if $7\mid x_3$, then $a\equiv4\pmod7$, so $x_1=a+1\equiv5$, a nonresidue modulo $7$, and shift 1 succeeds by Theorem 1. Also $\left(\frac7{15}\right)=-1$, so shift 3 succeeds by Theorem 2. One small-prime event makes both shifts succeed together, so their failures are positively correlated. The prediction is a singular-series constant $C_S$ that is not multiplicative over shifts. We have not computed it.

**Pairwise scan.** A separate run counts all 45 pairs among shifts $1$–$10$ for the 289372 residual primes below $10^8$. At that endpoint, the joint-failure share divided by the product of the two single-failure shares ranges from $0.893$ for $\{1,7\}$ to $1.781$ for $\{1,3\}$. This is a finite-range diagnostic, not evidence that the pairs are asymptotically independent. The all-pairs output is [`data/erdos_pair_failures_1e8.json`](data/erdos_pair_failures_1e8.json). A focused computation gives $N_{\{1,2,3\}}(10^8)=11250$ and a corresponding three-way ratio of $2.244$; see [`data/erdos_triple_failures_123_1e8.json`](data/erdos_triple_failures_123_1e8.json). These calculations do not establish the sieve exponent or a limiting correlation constant.

**Conjecture A (heuristic).** For every finite set $S$ of shifts, $N_S(X)\asymp_SX/(\log X)^{3/2+|S|/2}$.

Conjecture A would imply that no finite set of shifts covers every residual prime, so the minimal shift is unbounded, as the records suggest. It would also imply that the share of residual primes failing all of $S$ tends to $0$, like $(\log X)^{-|S|/2}$. A proof of the lower bound would need a lower-bound sieve for primes with several half-dimensional conditions at once. FHRSS Proposition 3.8 supplies the case $S=\varnothing$, conditional on its proof (Corollary 3). We do not know a method for $|S|\ge1$.

**Not covered by Theorem 6(b).** Shifts that are not tame, such as $s=4$ ($m=19$), $s=7$ ($m=31$), and $s=10$ ($m=43$), still lack an exponent-failure bound. The $m=31$ counterexamples show that the count $\Omega_m$ alone is not enough there. The Kneser criterion above supplies a subgroup-sensitive sufficient condition, but bounding the exceptional factorizations that fail it is still open; the criterion alone does not extend Theorem 6(b) to every shift.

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
- **Not found elsewhere** in the sources listed in [literature_connections.md](extra_info/literature_connections.md): Theorem 2 (shift 3), the exact form of Theorem 3 (shift 2), Theorem 4 items 2–3, Theorem 5 and Corollary 3. Not finding them is not proof that they are new.
- **Reviews.** An independent audit (2026-12-12) found Lemmas 0–2 correct. A second review (2026-12-13, [review/review_theorems_1_2.md](review/review_theorems_1_2.md)) checked Theorem 1, Theorem 2 and the first corollary line by line, and with its own program through $5\cdot10^8$. That program shares no code with ours. It found Theorem 1 and the corollary correct, and Theorem 2 correct with one compressed step, now written out.
- **Second referee report (2026-12-13, [review/review_theorem3_lemma3_theorem4.md](review/review_theorem3_lemma3_theorem4.md)).** Two new standalone programs, sharing no code with ours, reproduce every count to $10^8$. They also check Theorem 5 to $10^8$.
  - Correct: Theorem 3, Lemma 3, the Type II reformulation, Theorem 5.
  - Correct with fixes: Corollary 2 and Theorem 4. The fixes are now made: the full proof of Corollary 2, the sieve hypotheses written out, the remark after Lemma 3, and the scope of the Theorem 5 computation.
- **Still unreviewed.** Theorem 6 (sent to the referee 2026-12-13), Corollary 3 (provisional: relies on the FHRSS preprint), and the residual-prime / quadratic-form equivalence (elementary; checked to $10^7$).
- **The ledger.** [worklog/claims_ledger.md](worklog/claims_ledger.md) gives every result separate priority, proof, review and computation statuses, and is authoritative where this prose is ambiguous.

## Next questions

In priority order:

1. **Corollary 3.** Independently audit the proof of FHRSS Proposition 3.8 and review the deduction.
2. **Review Theorem 6.**
3. **Extend Theorem 6(b) to every shift.** The Kneser criterion above reduces success to subgroup-sensitive factorization data, but it remains to bound the number of residual primes whose factorizations fail the test, especially for $m=19,31,43$.
4. **Explain the correlations.** Compute the singular-series constants $C_S$ from local densities at small primes. The ratios to compare against are $1.78$ for $\{1,3\}$, $1.04$ for $\{2,3\}$, and $2.24$ for $\{1,2,3\}$.
5. **Exact exceptional shapes for general shifts.** The Kneser criterion is sufficient, not exact. Determine whether the exact Lemma 1 divisor test can be simplified to a bounded list of factorization shapes for each $s$, and whether shifts 1–3 arise from a parameterized theorem about forced small factors.
6. **Lower bounds** in Conjecture A. These would prove that the minimal shift is unbounded.
7. **Lean formalisation** of the chain definitions → Lemma 0 → Lemma 1 → Lemma 2 → Theorems 2 and 3, as verification rather than presentation.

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
