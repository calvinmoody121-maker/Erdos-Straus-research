# Research notes on open problems

This repository holds working notes, exact computations, and reproducible scripts for open problems in mathematics. Every note separates proved statements from finite computations and from leads that still need checking.

## Current focus: the Erdős–Straus conjecture

The conjecture states that for every integer $n>2$ there are distinct positive integers $x<y<z$ with

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

It is open. It is enough to prove it for prime $n$, and it has been verified computationally for all $n\le10^{18}$.

What [research/erdos_straus.md](research/erdos_straus.md) establishes so far:

- **An exact construction.** For a prime $p\equiv1\pmod4$, put $a=(p+3)/4$. If $p(p+3)/4$ has a prime factor $q\equiv2\pmod3$, there is an explicit representation with $x=a$. This covers every $p\equiv5\pmod8$ and every $p\equiv17\pmod{24}$.
- **A reduction.** A classical identity handles $p\equiv3\pmod4$. So the conjecture follows from the case of *residual* primes: those with $p\equiv1\pmod{24}$ for which every prime factor of $(p+3)/4$ is $1$ modulo $3$.
- **A proof that the unshifted case fails.** No residual prime has a representation with $x=a$.
- **An exact criterion for each shift.** With $x=a+s$ and $m=4s+3$, shift $s$ works if and only if $x^2$ has a divisor congruent to $-x$ or $-1/4$ modulo $m$. A Jacobi-symbol argument gives a simple sufficient condition for failure.
- **A theorem for $s=1$.** Shift $1$ fails exactly when $p\equiv1,2,4\pmod7$ and every prime factor of $(p+7)/4$ is $1$, $2$, or $4$ modulo $7$.
- **A counterexample to "small shifts suffice."** Every residual prime below $100000$ succeeds with $s\le7$, but $p=118801$ needs $s=14$, and $p=8803369$ needs $s=26$. Every residual prime below $10^8$ succeeds with some $s\le26$. This is a finite search, not a proof.

The next question is the exact failure condition for $s=2$, where the argument for $s=1$ breaks down.

## Layout

| Path | Contents |
| --- | --- |
| [research/erdos_straus.md](research/erdos_straus.md) | Erdős–Straus: statement, construction, reduction, search results, and next question. |
| [research/erdos_shift_search.py](research/erdos_shift_search.py) | Shifted-denominator search over all divisors of $D^2$, for $p<100000$. |
| [research/erdos_shift_criterion.py](research/erdos_shift_criterion.py) | Independent search using the divisor criterion; reaches $10^8$ in about a minute. |
| [research/data/](research/data/) | Saved search output. |
| [research/candidates.md](research/candidates.md) | Shortlist of conjectures considered, with status and sources. |
| [research/exact_small/](research/exact_small/) | Paused work on a min–max sign quadratic form ([MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones)): exact values for $n\le7$ and a coding-theory reformulation. |
| `research/extra_info/` | Local notes on social-media leads. Ignored by Git. |

## Reproducing the computations

The scripts need Python 3.10 or later. The Erdős–Straus scripts also need [SymPy](https://www.sympy.org/), pinned in [requirements.txt](requirements.txt):

```sh
pip install -r requirements.txt
python3 research/erdos_shift_search.py                 # Erdős–Straus shift search, p < 100000
python3 research/erdos_shift_criterion.py --limit 100000000 --smax 60  # criterion search to 10^8
python3 research/exact_small/exact_small_orders.py     # min–max values F(2), ..., F(7)
python3 research/exact_small/check_cut_code_radius.py  # independent check via covering radii
```

## Claim discipline

- A finite computation never proves a statement about all integers. Label it as computation.
- Treat social-media threads and unreviewed repositories as leads, not authorities.
- Cite primary sources for status claims, with the date they were checked.
- A failed construction is not a counterexample.
