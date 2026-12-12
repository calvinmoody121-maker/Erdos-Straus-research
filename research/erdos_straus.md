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

### Search results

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

This is a finite computational observation. It is neither a proof nor evidence for a universal bound on $s$.

The required shift is not uniform. For $p=1129$, the shift $s=1$ gives $x=284$, $m=7$, and $D=320636$, and checking every divisor finds no admissible factor pair. At $s=2$, however, $x=285$, $m=11$, and $D=321765$, and the factors $d=95$ and $e=1089818055$ give

$$
\frac4{1129}=\frac1{285}+\frac1{29260}+\frac1{99103620}.
$$

### Reproducing the search

The script needs Python 3 and [SymPy](https://www.sympy.org/):

```sh
pip install sympy
python3 research/erdos_shift_search.py
```

It verifies every representation it reports with exact rational arithmetic and prints the residual count, the first-shift distribution, and any primes without a solution for $s\le30$. A rerun on 2026-12-12 reproduced the counts above exactly.

## Next question

Classify which congruence classes or factorization patterns make each small shift $s$ succeed, and compare that criterion with the exact search data. Since $m=4s+3$, the shift $s$ succeeds exactly when $D^2=p^2(a+s)^2$ has a divisor pair meeting the two congruences modulo $4s+3$; a useful first target is a sufficient condition for $s=1$ (where $m=7$), which already covers 475 of the 606 residual primes below $100000$.

## References

- T. F. Bloom, [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242), accessed 2026-12-12.
- C. Elsholtz and T. Tao, [“Counting the number of solutions to the Erdős–Straus equation on unit fractions”](https://arxiv.org/abs/1107.1010), *Journal of the Australian Mathematical Society* 94 (2013), 50–105.
- E. W. Weisstein, [“Erdős–Straus Conjecture”](https://mathworld.wolfram.com/Erdos-StrausConjecture.html), *MathWorld*, for a status summary and further references.
