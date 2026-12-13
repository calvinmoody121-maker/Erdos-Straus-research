# Research notes on open problems

This repository holds working notes, exact computations, and reproducible scripts for open problems in mathematics. Every note separates proved statements from finite computations and from leads that still need checking.

## Current focus: the Erdős–Straus conjecture

The conjecture states that for every integer $n>2$ there are distinct positive integers $x<y<z$ with

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

It is open. It is enough to prove it for prime $n$, and it has been verified computationally for all $n\le10^{18}$.

What [research/erdos_straus.md](research/erdos_straus.md) establishes. Credit for results others found first is given in the notes and in [research/status.md](research/status.md).

- **Reduction (classical ingredients).** An explicit construction with $x=(p+3)/4$ and a classical identity reduce the conjecture to *residual* primes (our term): $p\equiv1\pmod{24}$ with every prime factor of $(p+3)/4$ congruent to $1\bmod3$. Equivalently, these are the primes $4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$. For these we try $x=(p+3)/4+s$, a *shift* $s$.
- **Known tools.** Bradford's criterion for a fixed shift, the Jacobi and subgroup obstructions (Dahan 2026, Jiang 2026 v1), and the exact condition for shift 1 (Dahan 2026). We derived the last three independently, later.
- **Shift 3 (Theorem 2; reviewed).** Shift 3 works iff $(p+15)/4$ has a prime factor $q$ with $(q/15)=-1$. Not found elsewhere.
- **Shift 2 (Theorem 3; unreviewed).** $x=(p+11)/4$ is always divisible by $3$. Shift 2 fails iff every prime factor of $x$ is a square mod $11$, or $x$ has one of the explicit exceptional shapes $3uw$. The exact condition was not found elsewhere.
- **Safe-prime shifts (Theorem 5; unreviewed).** If $m=4s+3=2r+1$ with $r$ prime, shift $s$ works once $x$ has a nonresidue factor and at least $r$ prime factors $\not\equiv\pm1\pmod m$. Counterexamples at $m=31$ show the safe-prime hypothesis is needed.
- **Density (Theorem 4 and Corollary 3).** Among residual primes up to $X$, shift 1 fails for $\ll X/(\log X)^2$, and shifts 1 and 3 both fail for $\ll X/(\log X)^{5/2}$. Assuming a 2025 theorem of Fuchs, Hsu, Rickards, Schindler and Stange applies, almost all residual primes succeed at shift 1.
- **Computations.** Every theorem is checked against direct computation for all 289372 residual primes below $10^8$, and Theorems 1–2 also by an independent program to $5\cdot10^8$. The minimal-shift records ($p=118801$ needs $s=14$, $p=8803369$ needs $s=26$) reproduce OEIS [A400619](https://oeis.org/A400619).

None of this proves the conjecture.

## Layout

| Path | Contents |
| --- | --- |
| [research/erdos_straus.md](research/erdos_straus.md) | Erdős–Straus: statement, construction, reduction, lemmas, theorems, searches, prior work, and next questions. |
| [research/erdos_shift_search.py](research/erdos_shift_search.py) | Shifted-denominator search over all divisors of $D^2$, for $p<100000$. |
| [research/erdos_shift_criterion.py](research/erdos_shift_criterion.py) | Independent search using the divisor criterion; reaches $10^8$ in about a minute. |
| [research/erdos_shift_theorems_check.py](research/erdos_shift_theorems_check.py) | Checks Theorems 1 and 2 and the Mordell corollary against direct computation. |
| [research/data/](research/data/) | Saved search output. |
| [research/status.md](research/status.md) | What is done (by others and by us) and what is open. |
| [research/worklog.md](research/worklog.md) | Working rules and a numbered log of every step. |
| [research/forum_review.md](research/forum_review.md) | The erdosproblems.com page and forum thread for #242, compared with our notes. |
| [research/literature_connections.md](research/literature_connections.md) | Paper-by-paper map, priority check, and the claimed proofs. |
| [research/researchers.md](research/researchers.md) | Researchers working on this and nearby problems, by institution. |
| [research/review/](research/review/) | Independent reviews, with their own verification code. |
| [research/visualization/index.html](research/visualization/index.html) | 3D proof map and 3D plot of residual primes (open in a browser). |
| [research/erdos_shift2_check.py](research/erdos_shift2_check.py) | Checks Theorem 3 (shift 2), with a brute-force cross-check. |
| [research/erdos_safe_prime_check.py](research/erdos_safe_prime_check.py) | Checks Theorem 5 (safe-prime shifts). |
| [research/erdos_density_counts.py](research/erdos_density_counts.py) | Density counts for Theorem 4 and the failure types of shifts 1–12. |
| [research/erdos_residual_form_check.py](research/erdos_residual_form_check.py) | Checks that residual primes are the primes $4(U^2+UV+V^2)-3$. |
| [research/candidates.md](research/candidates.md) | Shortlist of conjectures considered, with status and sources. |
| [research/exact_small/](research/exact_small/) | Paused work on a min–max sign quadratic form ([MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones)): exact values for $n\le7$ and a coding-theory reformulation. |
| `research/extra_info/` | Local notes on social-media leads. Ignored by Git. |

## Reproducing the computations

The scripts need Python 3.10 or later. The Erdős–Straus scripts also need [SymPy](https://www.sympy.org/), pinned in [requirements.txt](requirements.txt):

```sh
pip install -r requirements.txt
python3 research/erdos_shift_search.py                 # Erdős–Straus shift search, p < 100000
python3 research/erdos_shift_criterion.py --limit 100000000 --smax 60  # criterion search to 10^8
python3 research/erdos_shift_theorems_check.py --limit 100000000       # check Theorems 1 and 2 to 10^8
python3 research/erdos_shift2_check.py --limit 100000000 --brute 1000000  # Theorem 3
python3 research/erdos_safe_prime_check.py --limit 30000000 --smax 30      # Theorem 5
python3 research/erdos_density_counts.py --limit 100000000                 # Theorem 4 table
python3 research/erdos_residual_form_check.py --limit 10000000             # quadratic-form description
python3 research/exact_small/exact_small_orders.py     # min–max values F(2), ..., F(7)
python3 research/exact_small/check_cut_code_radius.py  # independent check via covering radii
```

## Claim discipline

- A finite computation never proves a statement about all integers. Label it as computation.
- Treat social-media threads and unreviewed repositories as leads, not authorities.
- Cite primary sources for status claims, with the date they were checked.
- A failed construction is not a counterexample.
