#!/usr/bin/env python3
"""Shift criterion for residual primes in the Erdős–Straus problem.

This is a second, independent implementation of the search in
erdos_shift_search.py. That script runs over all divisors of D^2 = (px)^2.
This one uses Lemma 1 of erdos_straus.md, which is Bradford's criterion
(arXiv:2403.16047) in our notation: for a prime p, x = a + s with
a = (p+3)/4, and m = 4s+3 < p, the remainder 4/p - 1/x = 1/y + 1/z has a
solution with x < y < z if and only if x^2 has a divisor t with

    t = -x      (mod m)   giving d = p*t,     or
    t = -1/4    (mod m)   giving d = p^2*t.

It factors only x, which is small, so it can go much further. Every solution
it reports is rebuilt as explicit y, z and checked with exact rational
arithmetic. It also asserts the Jacobi-symbol obstruction (Lemma 2) on every
case it tries: a shift can succeed only if x has a prime factor q with Jacobi
symbol (q/m) = -1.

Requires Python 3.10+ and SymPy.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from fractions import Fraction

import sympy
from sympy import factorint, jacobi_symbol, primerange


def is_residual_prime(p: int) -> bool:
    """p = 1 (mod 24) and every prime factor of (p+3)/4 is 1 (mod 3).

    For p = 1 (mod 24), every prime factor of p*(p+3)/4 is then 1 (mod 3),
    because p itself is 1 (mod 3).
    """
    if p % 24 != 1:
        return False
    return all(q % 3 == 1 for q in factorint((p + 3) // 4))


def divisor_residues(factors: dict[int, int], m: int) -> dict[int, int]:
    """Map each residue mod m of a divisor of x^2 to one such divisor."""
    reps = {1 % m: 1}
    for q, v in factors.items():
        new = dict(reps)
        for r, t in reps.items():
            power = 1
            for _ in range(2 * v):
                power *= q
                new.setdefault(r * power % m, t * power)
        reps = new
    return reps


def shift_solution(p: int, s: int, factors: dict[int, int] | None = None):
    """Return (x, y, z) for shift s, or None if the shift fails."""
    x = (p + 3) // 4 + s
    m = 4 * s + 3
    if m >= p:
        raise ValueError("the criterion needs 4s+3 < p")
    if factors is None:
        factors = factorint(x)
    reps = divisor_residues(factors, m)
    inv4 = s + 1  # 4(s+1) = m + 1
    D = p * x
    for target, scale in ((-x % m, p), (-inv4 % m, p * p)):
        t = reps.get(target)
        if t is None:
            continue
        d = scale * t
        e = D * D // d
        y, z = sorted(((D + d) // m, (D + e) // m))
        if not (x < y < z) or (D + d) % m or (D + e) % m:
            raise AssertionError(("criterion produced an invalid pair", p, s, t))
        if Fraction(4, p) != Fraction(1, x) + Fraction(1, y) + Fraction(1, z):
            raise AssertionError(("identity failed", p, s, x, y, z))
        return x, y, z
    return None


def jacobi_forces_failure(s: int, factors: dict[int, int]) -> bool:
    """Lemma 2: if (q/m) = 1 for every prime q | x, shift s fails."""
    m = 4 * s + 3
    return all(jacobi_symbol(q, m) == 1 for q in factors)


def analyse(limit: int, smax: int) -> dict:
    min_shift = Counter()
    first_with_min = {}
    examples = {}
    jacobi_hits = Counter()
    fail_counts = Counter()
    residual = 0
    for p in primerange(5, limit):
        if not is_residual_prime(p):
            continue
        residual += 1
        a = (p + 3) // 4
        found = None
        for s in range(1, smax + 1):
            factors = factorint(a + s)
            solution = shift_solution(p, s, factors)
            forced = jacobi_forces_failure(s, factors)
            if forced:
                jacobi_hits[s] += 1
                if solution is not None:
                    raise AssertionError(("Lemma 2 contradicted", p, s))
            if solution is None:
                fail_counts[s] += 1
            elif found is None:
                found = (s, solution)
                break
        s0 = found[0] if found else None
        min_shift[s0] += 1
        first_with_min.setdefault(s0, p)
        if found and s0 not in examples:
            examples[s0] = {"p": p, "x": found[1][0], "y": found[1][1], "z": found[1][2]}
    if sum(min_shift.values()) != residual:
        raise AssertionError("counts do not sum to the number of residual primes")
    return {
        "limit": limit,
        "smax": smax,
        "residual_primes": residual,
        "min_shift_counts": {str(k): v for k, v in sorted(min_shift.items(), key=lambda kv: (kv[0] is None, kv[0] or 0))},
        "first_prime_with_min_shift": {str(k): v for k, v in sorted(first_with_min.items(), key=lambda kv: (kv[0] is None, kv[0] or 0))},
        "example_per_min_shift": {str(k): v for k, v in sorted(examples.items())},
        # Shifts are tried in order and the loop stops at the first success, so
        # these two counts cover only shifts tried before each prime's minimum.
        "failures_before_first_success_by_shift": {str(k): v for k, v in sorted(fail_counts.items())},
        "lemma2_forced_among_those_failures": {str(k): v for k, v in sorted(jacobi_hits.items())},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=100_000, help="search primes p < LIMIT")
    parser.add_argument("--smax", type=int, default=30, help="largest shift to try")
    args = parser.parse_args()
    if args.limit < 5 or args.smax < 1:
        parser.error("need --limit >= 5 and --smax >= 1")
    start = time.perf_counter()
    result = analyse(args.limit, args.smax)
    result["runtime_seconds"] = round(time.perf_counter() - start, 2)
    result["python"] = sys.version.split()[0]
    result["sympy"] = sympy.__version__
    result["platform"] = platform.platform()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
