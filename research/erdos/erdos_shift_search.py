#!/usr/bin/env python3
"""Shifted-denominator search for residual primes in the Erdős–Straus problem.

A prime p is *residual* when p = 1 (mod 24) and every prime factor of
p(p+3)/4 is 1 (mod 3); these are the primes p = 1 (mod 4) that the exact
construction in erdos_straus.md misses. For each one, try x = a + s with
a = (p+3)/4 and s = 0, 1, 2, .... With m = 4x - p and D = px, the remainder
m/D = 1/y + 1/z is solvable exactly when (my - D)(mz - D) = D^2, so the search
runs over divisors d of D^2. Every reported solution is checked with exact
rational arithmetic, and only solutions with x < y < z are accepted.

Requires SymPy.
"""

from collections import Counter
from fractions import Fraction

from sympy import divisors, factorint, primerange


def is_residual_prime(p):
    """Return True if prime p is missed by the a = (p+3)/4 construction."""
    if p % 24 != 1:
        return False
    a = (p + 3) // 4
    return all(q % 3 == 1 for q in factorint(p * a))


def first_shift(p, smax=30):
    """Return the least s <= smax giving a representation, or None."""
    a = (p + 3) // 4
    for s in range(smax + 1):
        x = a + s
        m = 4 * x - p
        d_value = p * x
        d_squared = d_value * d_value

        for d in divisors(d_squared):
            e = d_squared // d
            if (d_value + d) % m or (d_value + e) % m:
                continue

            y = (d_value + d) // m
            z = (d_value + e) // m
            if x < y < z:
                left = Fraction(4, p)
                right = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
                if left != right:
                    raise AssertionError((p, s, x, y, z))
                return s
    return None


def main(limit=100_000, smax=30):
    residual = [p for p in primerange(5, limit) if is_residual_prime(p)]
    shift_results = [first_shift(p, smax) for p in residual]
    shifts = Counter(s for s in shift_results if s is not None)
    missing = [p for p, s in zip(residual, shift_results) if s is None]

    print(f"residual_primes={len(residual)}")
    print(f"first_shift_counts={sorted(shifts.items())}")
    print(f"missing_within_{smax}={missing}")


if __name__ == "__main__":
    main()
