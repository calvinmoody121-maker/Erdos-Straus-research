#!/usr/bin/env python3
"""Check Theorem 5 of erdos_straus.md (shifts with m = 4s+3 prime).

Theorem 5: if m = 4s+3 and r = (m-1)/2 are both prime, x = (p+3)/4 + s has a
prime factor that is a quadratic nonresidue mod m, and x has at least r prime
factors not congruent to +-1 mod m (counted with multiplicity), then shift s
succeeds.

For every residual prime p in [START, LIMIT) and every s <= SMAX with m prime,
this records failures not forced by Lemma 2 and the largest
Omega_m(x) = sum of v_q(x) over primes q != +-1 (mod m) among them. For safe
primes m it reports any failure with Omega_m(x) >= r (a counterexample to
Theorem 5). For other prime m the same count is reported for information; the
theorem does not claim anything there.

Requires Python 3.10+ and SymPy.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter

from sympy import factorint, isprime, jacobi_symbol, primerange

from research.erdos.erdos_shift_criterion import is_residual_prime, shift_solution


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=10**7)
    parser.add_argument("--smax", type=int, default=20)
    args = parser.parse_args()
    shifts = [s for s in range(1, args.smax + 1) if isprime(4 * s + 3)]
    start = 4 * args.smax + 4  # Lemma 1 needs m < p
    max_omega = Counter()
    exponent_failures = Counter()
    counterexamples = {s: [] for s in shifts}
    residual = 0
    for p in primerange(start, args.limit):
        if not is_residual_prime(p):
            continue
        residual += 1
        a = (p + 3) // 4
        for s in shifts:
            m, x = 4 * s + 3, a + s
            f = factorint(x)
            if all(jacobi_symbol(q, m) == 1 for q in f):
                continue  # forced by Lemma 2
            if shift_solution(p, s, f) is not None:
                continue
            omega = sum(v for q, v in f.items() if q % m not in (1, m - 1))
            exponent_failures[s] += 1
            max_omega[s] = max(max_omega[s], omega)
            if omega >= (m - 1) // 2:
                counterexamples[s].append(p)
    rows = {}
    for s in shifts:
        m = 4 * s + 3
        r = (m - 1) // 2
        rows[str(s)] = {
            "m": m,
            "r": r,
            "safe_prime": isprime(r),
            "failures_not_forced_by_lemma2": exponent_failures[s],
            "max_Omega_m_among_them": max_omega[s],
            "failures_with_Omega_m_at_least_r": counterexamples[s][:20],
        }
    bad = any(rows[str(s)]["failures_with_Omega_m_at_least_r"] for s in shifts if isprime((4 * s + 2) // 2))
    print(json.dumps({"range": [start, args.limit], "residual_primes": residual,
                      "theorem5_counterexamples_found": bad, "by_shift": rows}, indent=2))


if __name__ == "__main__":
    main()
