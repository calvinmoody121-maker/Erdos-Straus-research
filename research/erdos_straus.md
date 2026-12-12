# Erdős–Straus conjecture: first investigation

**Status checked:** 2026-12-12  
**Scope:** exact identity for a family of inputs; no claim of a full solution.

## Statement and status

The conjecture says that for every integer $n>2$, there are distinct positive integers $x<y<z$ such that

\[
\frac4n=\frac1x+\frac1y+\frac1z.
\]

Thomas Bloom's [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242) currently marks it open. The page says it is enough to prove the claim for prime $n$, and reports computational verification through $10^{18}$. That finite check does not establish the universal statement. Elsholtz and Tao's [paper on counting solutions](https://arxiv.org/abs/1107.1010) also states the conjecture and studies the number of representations.

## An exact construction

Let $p>3$ be prime with $p\equiv1\pmod4$, and set

\[
a=\frac{p+3}{4},\qquad A=pa=\frac{p(p+3)}4.
\]

Since $p\not\equiv0\pmod3$ and $p\equiv1\pmod4$, we have $a\equiv p\pmod3$, so $A\equiv p^2\equiv1\pmod3$.

If $A$ has a prime divisor $q\equiv2\pmod3$, define

\[
x=a,\qquad y=\frac{A+q}{3},\qquad z=\frac{A+A^2/q}{3}.
\]

These are positive integers. Indeed, $A\equiv1\pmod3$, $q\equiv2\pmod3$, and $A^2/q\equiv2\pmod3$, so both numerators are divisible by 3. Also $q<A$, because $A=pa$ and $a\ge2$, hence $y<z$. Finally $x<y$, since $A=pa$ and $p>3$.

The identity follows directly:

\[
\frac1y+\frac1z
=\frac3{A+q}+\frac{3q}{A(A+q)}
=\frac3A,
\qquad
\frac4p-\frac1a=\frac{12}{p(p+3)}=\frac3A.
\]

Thus every prime $p\equiv1\pmod4$ for which $p(p+3)/4$ has a prime factor congruent to 2 modulo 3 has an explicit three-term representation.

### Consequences and limits

- If $p\equiv5\pmod8$, then $A$ is even, so $q=2$ works.
- If $p\equiv17\pmod{24}$, then $p\equiv2\pmod3$, so $q=p$ works.
- For this construction to leave a prime untreated, one must have $p\equiv1\pmod{24}$ and every prime factor of $(p+3)/4$ congruent to 1 modulo 3. This is only the residual set for this particular formula, not a reduction of the full conjecture.
- Example: $p=73\equiv1\pmod{24}$, and $A=73\cdot19$ has no prime factor congruent to 2 modulo 3, so the first construction does not apply. A shift by one works: take $x=20$, so $m=4x-p=7$ and $D=px=1460$. The factorization $(my-D)(mz-D)=D^2$ uses factors $10$ and $213160$, giving $y=210$ and $z=30660$. Thus
  \[
  \frac4{73}=\frac1{20}+\frac1{210}+\frac1{30660}.
  \]
  A failed construction is not a counterexample.

## Next question

For a prime $p\equiv1\pmod{24}$ missed by the $a=(p+3)/4$ construction, try $x=a+s$ for small $s\ge0$. The remainder is

\[
\frac4p-\frac1x=\frac{4x-p}{px}.
\]

For $m=4x-p$ and $D=px$, a two-unit-fraction split requires positive integers $y,z$ satisfying

\[
\frac mD=\frac1y+\frac1z,
\qquad (my-D)(mz-D)=D^2.
\]

The latter identity turns a search at fixed $x$ into a divisor and congruence problem.

An exact search for this factorization was run for every prime $p<100000$ satisfying $p\equiv1\pmod{24}$ and missed by the $a=(p+3)/4$ construction. It found 606 residual primes, and every one had a solution for $1\le s\le7$. The distribution of the first successful shift was:

| First successful $s$ | Number of primes |
|---:|---:|
| 1 | 475 |
| 2 | 83 |
| 3 | 11 |
| 4 | 16 |
| 5 | 15 |
| 6 | 1 |
| 7 | 5 |

This is a finite computational observation, not a proof or a suggested universal bound on $s$. A useful next step is to classify which congruence classes or factorization patterns make each small shift work, and to compare that criterion with exact examples. The search used divisors of $D^2$ and required

\[
(D+d)\equiv0\pmod m,\qquad (D+D^2/d)\equiv0\pmod m,
\]

with $d+D^2/d$ represented as $my+mz$ and $x<y<z$.

For residual primes at $s=0$, the fixed construction's factorization reason cannot work: every divisor of $D^2=a^2p^2$ is $1\pmod3$, while the congruence requires a factor to be $-D\equiv2\pmod3$.

The shift is not uniform. For $p=1129$, $s=1$ has $x=284$, $m=7$, and $D=320636$; exhaustive divisor checking found no admissible factor pair. At $s=2$, however, $x=285$, $m=11$, $D=321765$, and the factors $u=95$ and $v=1089818055$ give

\[
\frac4{1129}=\frac1{285}+\frac1{29260}+\frac1{99103620}.
\]

## References

- T. F. Bloom, [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242), accessed 2026-12-12.
- C. Elsholtz and T. Tao, [“Counting the number of solutions to the Erdős–Straus equation on unit fractions”](https://arxiv.org/abs/1107.1010), *Journal of the Australian Mathematical Society* 94 (2013), 50–105.
- E. W. Weisstein, [“Erdős-Straus Conjecture,” MathWorld](https://mathworld.wolfram.com/Erdos-StrausConjecture.html), for a status summary and references.
