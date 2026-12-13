#!/usr/bin/env python3
"""Check Theorem 3 (shift 2) of erdos_straus.md against the direct criterion.

For a residual prime p, shift 2 means x = (p+11)/4 and m = 11. Theorem 3 says:

  x is odd and divisible by 3, and shift 2 FAILS if and only if
  (a) every prime factor q of x is a quadratic residue mod 11
      (q = 1, 3, 4, 5, 9 mod 11), or
  (b) 3 || x, every prime factor of x other than 3 is 1, 2 or 6 (mod 11),
      and x has at most one prime factor = 2 (mod 11) and at most one
      prime factor = 6 (mod 11), counted with multiplicity, and at least
      one of the two.

  Corollary: shift 2 succeeds whenever p = 7, 8, 10 (mod 11).

The actual outcome comes from shift_solution in erdos_shift_criterion.py
(Lemma 1, Bradford's criterion), which verifies every representation it
returns with exact rational arithmetic. With --brute, primes below that bound
are also checked by enumerating every divisor of D^2, independently of Lemma 1.

Exits with status 1 on any mismatch. Requires Python 3.10+ and SymPy.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from fractions import Fraction

from sympy import divisors, factorint, primerange

from research.erdos.erdos_shift_criterion import is_residual_prime, shift_solution

QR11 = {1, 3, 4, 5, 9}


def theorem3_fails(factors: dict[int, int]) -> str | None:
    """Return 'a' or 'b' if Theorem 3 predicts failure, else None."""
    if all(q % 11 in QR11 for q in factors):
        return "a"
    if factors.get(3) != 1:
        return None
    if any(q != 3 and q % 11 not in (1, 2, 6) for q in factors):
        return None
    n2 = sum(v for q, v in factors.items() if q % 11 == 2)
    n6 = sum(v for q, v in factors.items() if q % 11 == 6)
    if n2 <= 1 and n6 <= 1:  # n2 + n6 >= 1, since case (a) did not apply
        return "b"
    return None


def brute_shift2(p: int) -> bool:
    """Shift 2 by enumerating every divisor d of D^2 (no use of Lemma 1)."""
    x, m = (p + 11) // 4, 11
    D = p * x
    for d in divisors(D * D):
        e = D * D // d
        if d >= e:
            break
        if (D + d) % m == 0 and (D + e) % m == 0:
            y, z = (D + d) // m, (D + e) // m
            if x < y < z and Fraction(4, p) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z):
                return True
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=10_000_000, help="check primes p < LIMIT")
    parser.add_argument("--brute", type=int, default=200_000, help="also brute-force primes p < BRUTE")
    args = parser.parse_args()

    start = time.perf_counter()
    residual = 0
    outcome = Counter()
    by_p_mod_11 = Counter()
    first_b_example = {}
    mismatches = {"theorem_3": [], "structure": [], "corollary": [], "brute_force": []}
    for p in primerange(73, args.limit):
        if not is_residual_prime(p):
            continue
        residual += 1
        x = (p + 11) // 4
        f = factorint(x)
        if x % 2 == 0 or x % 3 != 0:
            mismatches["structure"].append(p)
        predicted = theorem3_fails(f)
        actual_ok = shift_solution(p, 2, f) is not None
        if (predicted is None) != actual_ok:
            mismatches["theorem_3"].append(p)
        if p < args.brute and brute_shift2(p) != actual_ok:
            mismatches["brute_force"].append(p)
        if p % 11 in (7, 8, 10) and not actual_ok:
            mismatches["corollary"].append(p)
        key = predicted or "succeeds"
        outcome[key] += 1
        by_p_mod_11[(p % 11, key)] += 1
        if predicted == "b":
            first_b_example.setdefault(p % 11, {"p": p, "x": x, "factors": {str(q): v for q, v in f.items()}})

    result = {
        "limit": args.limit,
        "brute_force_below": args.brute,
        "residual_primes": residual,
        "shift_2_outcomes": dict(outcome),
        "shift_2_failures": outcome["a"] + outcome["b"],
        "outcome_by_p_mod_11": {f"{r}:{k}": v for (r, k), v in sorted(by_p_mod_11.items())},
        "first_case_b_example_by_p_mod_11": {str(k): v for k, v in sorted(first_b_example.items())},
        "mismatches": mismatches,
        "runtime_seconds": round(time.perf_counter() - start, 2),
    }
    print(json.dumps(result, indent=2))
    if any(mismatches.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
