# Research notes on open problems

This repository holds working notes, exact computations, and reproducible scripts for open problems in mathematics. Every note separates proved statements from finite computations and from leads that still need checking.

## Current focus: the Erdős–Straus conjecture

The conjecture states that for every integer $n>2$ there are distinct positive integers $x<y<z$ with

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

It is open. It is enough to prove it for prime $n$, and it has been verified computationally for all $n\le10^{18}$.

What [research/erdos_straus.md](research/erdos_straus.md) contains. The status of every result is in the [claims ledger](research/worklog/claims_ledger.md), which keeps priority, proof, review and computation as separate columns. If this summary and the ledger disagree, the ledger is right.

- **Reduction (classical ingredients).** An explicit construction with $x=(p+3)/4$ and a classical identity reduce the conjecture to *residual* primes (our term). These are primes $p\equiv1\pmod{24}$ such that every prime factor of $(p+3)/4$ is $\equiv1\pmod3$; equivalently, the primes $4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$. For a residual prime we try $x=(p+3)/4+s$, a *shift* $s$. **All results below are about residual primes only.**
- **Known tools, some rediscovered here.** Bradford's criterion for a fixed shift is known. The Jacobi and subgroup obstructions and the exact condition for shift 1 are also known (Dahan 2026; Jiang 2026 v1, withdrawn). We derived these three independently, later.
- **Shift 3 (Theorem 2).** For residual $p$, shift 3 works if and only if $(p+15)/4$ has a prime factor $q$ with $(q/15)=-1$. Reviewed. Not found in our literature search.
- **Shift 2 (Theorem 3).** For residual $p$, $x=(p+11)/4$ is divisible by $3$. Shift 2 fails if and only if every prime factor of $x$ is a square mod $11$, or $x$ has one explicit exceptional shape $3uw$. Reviewed. The exact condition was not found in our literature search.
- **Safe-prime shifts (Theorem 5).** If $m=4s+3=2r+1$ with $r$ prime, shift $s$ works once $x$ has a nonresidue factor mod $m$ and at least $r$ prime factors $\not\equiv\pm1\pmod m$. Reviewed. Counterexamples at $m=31$ show the safe-prime hypothesis is needed.
- **How fast failures thin out (Theorems 4 and 6).** Let $N_S(X)$ count the residual primes $p\le X$ at which every shift in a set $S$ fails.
  - Theorem 4 (reviewed): $N_{\{1\}}(X)=O(X/(\log X)^2)$ and $N_{\{1,3\}}(X)=O(X/(\log X)^{5/2})$, with effective constants.
  - Theorem 6 (**unreviewed**): $N_S(X)=O_S(X/(\log X)^{3/2+|S|/2})$ for every finite set of *tame* shifts ($s=3$, or $4s+3$ a safe prime). Each such shift adds $\tfrac12$ to the exponent. Exponents fitted to data below $10^8$ agree to within about $0.3$.
- **Corollary 3 (provisional).** Fuchs, Hsu, Rickards, Schindler and Stange's 2025 preprint, Proposition 3.8, yields the needed lower bound for residual primes after checking its parameters and local condition. Its proof has not been independently audited, and the corollary is unreviewed.
- **Computations.**
  - Every theorem is checked against direct computation for all 289372 residual primes below $10^8$. Theorems 1–2 were also checked by an independent program to $5\cdot10^8$.
  - These checks are evidence against mistakes, not proofs.
  - [research/data/MANIFEST.json](research/data/MANIFEST.json) records hashes, commands and environments.
  - The minimal-shift records ($p=118801$ needs $s=14$, $p=8803369$ needs $s=26$) reproduce OEIS [A400619](https://oeis.org/A400619).

None of this proves the conjecture.

## Layout

| Path | Contents |
| --- | --- |
| [research/erdos_straus.md](research/erdos_straus.md) | Erdős–Straus: statement, construction, reduction, lemmas, theorems, searches, prior work, and next questions. |
| [research/erdos/erdos_shift_search.py](research/erdos/erdos_shift_search.py) | Shifted-denominator search over all divisors of $D^2$, for $p<100000$. |
| [research/erdos/erdos_shift_criterion.py](research/erdos/erdos_shift_criterion.py) | Independent search using the divisor criterion; reaches $10^8$ in about a minute. |
| [research/erdos/erdos_shift_theorems_check.py](research/erdos/erdos_shift_theorems_check.py) | Checks Theorems 1 and 2 and the Mordell corollary against direct computation. |
| [research/data/](research/data/) | Saved search output. |
| [research/worklog/status.md](research/worklog/status.md) | What is done (by others and by us) and what is open. |
| [research/worklog/worklog.md](research/worklog/worklog.md) | Working rules and a numbered log of every step. |
| [research/extra_info/forum_review.md](research/extra_info/forum_review.md) | The erdosproblems.com page and forum thread for #242, compared with our notes. |
| [research/extra_info/literature_connections.md](research/extra_info/literature_connections.md) | Paper-by-paper map, priority check, and the claimed proofs. |
| [research/extra_info/researchers.md](research/extra_info/researchers.md) | Researchers working on this and nearby problems, by institution. |
| [research/review/](research/review/) | Independent reviews, with their own verification code. |
| [research/visualization/index.html](research/visualization/index.html) | 3D proof map and 3D plot of residual primes (open in a browser). |
| [research/erdos/erdos_shift2_check.py](research/erdos/erdos_shift2_check.py) | Checks Theorem 3 (shift 2), with a brute-force cross-check. |
| [research/erdos/erdos_safe_prime_check.py](research/erdos/erdos_safe_prime_check.py) | Checks Theorem 5 (safe-prime shifts). |
| [research/erdos/erdos_density_counts.py](research/erdos/erdos_density_counts.py) | Density counts for Theorem 4 and the failure types of shifts 1–12. |
| [research/erdos/erdos_joint_failures.py](research/erdos/erdos_joint_failures.py) | Joint failure counts $N_S(X)$ for Theorem 6 and Conjecture A. |
| [research/erdos/make_manifest.py](research/erdos/make_manifest.py) | Writes the provenance manifest `research/data/MANIFEST.json`. |
| [research/worklog/claims_ledger.md](research/worklog/claims_ledger.md) | Status of every claim: priority, proof, review, computation. |
| [research/erdos/erdos_residual_form_check.py](research/erdos/erdos_residual_form_check.py) | Checks that residual primes are the primes $4(U^2+UV+V^2)-3$. |
| [research/extra_info/candidates.md](research/extra_info/candidates.md) | Shortlist of conjectures considered, with status and sources. |
| [research/exact_small/](research/exact_small/) | Paused work on a min–max sign quadratic form ([MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones)): exact values for $n\le7$ and a coding-theory reformulation. |
| `research/extra_info/` | Forum review, literature map and priority check, researcher survey, candidate list, social-media leads. **Ignored by Git**, so these files are local only. |

## Reproducing the computations

The scripts need Python 3.10 or later. The Erdős–Straus scripts also need [SymPy](https://www.sympy.org/), and the independent review scripts in `research/review/` need [NumPy](https://numpy.org/). Both are pinned in [requirements.txt](requirements.txt):

```sh
pip install -r requirements.txt
python3 research/erdos/erdos_shift_search.py                 # Erdős–Straus shift search, p < 100000
python3 research/erdos/erdos_shift_criterion.py --limit 100000000 --smax 60  # criterion search to 10^8
python3 research/erdos/erdos_shift_theorems_check.py --limit 100000000       # check Theorems 1 and 2 to 10^8
python3 research/erdos/erdos_shift2_check.py --limit 100000000 --brute 1000000  # Theorem 3
python3 research/erdos/erdos_safe_prime_check.py --limit 30000000 --smax 30      # Theorem 5
python3 research/erdos/erdos_density_counts.py --limit 100000000                 # Theorem 4 table
python3 research/erdos/erdos_joint_failures.py --limit 100000000            # Theorem 6 table
python3 research/erdos/make_manifest.py                                      # provenance manifest
python3 research/erdos/erdos_residual_form_check.py --limit 10000000             # quadratic-form description
python3 research/exact_small/exact_small_orders.py     # min–max values F(2), ..., F(7)
python3 research/exact_small/check_cut_code_radius.py  # independent check via covering radii
```

## Claim discipline

- A finite computation never proves a statement about all integers. Label it as computation.
- Treat social-media threads and unreviewed repositories as leads, not authorities.
- Cite primary sources for status claims, with the date they were checked.
- A failed construction is not a counterexample.
