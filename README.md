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
- **A finite search.** Shifting to $x=a+s$ works for all 606 residual primes below $100000$, always with $s\le7$. This is evidence only.

The next question is which congruence or factorization conditions make a given shift $s$ succeed, starting with $s=1$.

## Layout

| Path | Contents |
| --- | --- |
| [research/erdos_straus.md](research/erdos_straus.md) | Erdős–Straus: statement, construction, reduction, search results, and next question. |
| [research/erdos_shift_search.py](research/erdos_shift_search.py) | Exact shifted-denominator search for residual primes. |
| [research/candidates.md](research/candidates.md) | Shortlist of conjectures considered, with status and sources. |
| [research/exact_small/](research/exact_small/) | Paused work on a min–max sign quadratic form ([MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones)): exact values for $n\le7$ and a coding-theory reformulation. |
| `research/extra_info/` | Local notes on social-media leads. Ignored by Git. |

## Reproducing the computations

The scripts need Python 3. The Erdős–Straus search also needs [SymPy](https://www.sympy.org/):

```sh
pip install sympy
python3 research/erdos_shift_search.py                 # Erdős–Straus shift search, p < 100000
python3 research/exact_small/exact_small_orders.py     # min–max values F(2), ..., F(7)
python3 research/exact_small/check_cut_code_radius.py  # independent check via covering radii
```

## Claim discipline

- A finite computation never proves a statement about all integers. Label it as computation.
- Treat social-media threads and unreviewed repositories as leads, not authorities.
- Cite primary sources for status claims, with the date they were checked.
- A failed construction is not a counterexample.
