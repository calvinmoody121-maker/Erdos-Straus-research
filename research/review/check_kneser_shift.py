#!/usr/bin/env python3
"""Independent finite check of the Kneser shift criterion.

Uses only the Python standard library and does not import the research code.
For residual primes p < LIMIT and shifts s <= SMAX, it checks that whenever
the proposed subgroup inequalities pass, the Type I target is a divisor
residue of x^2. It also checks the safe-prime threshold and the two m=31
examples.
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time


def primes_below(limit: int) -> list[int]:
    is_prime = bytearray(b"\x01") * limit
    if limit > 0:
        is_prime[0] = 0
    if limit > 1:
        is_prime[1] = 0
    for q in range(2, math.isqrt(limit - 1) + 1):
        if is_prime[q]:
            is_prime[q * q:limit:q] = b"\x00" * (((limit - 1 - q * q) // q) + 1)
    return [p for p in range(2, limit) if is_prime[p]]


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    q = 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def jacobi(a: int, n: int) -> int:
    result = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def residual(p: int) -> bool:
    return p % 24 == 1 and all(q % 3 == 1 for q in factor((p + 3) // 4))


def divisors_squared_residues(factors: dict[int, int], m: int) -> set[int]:
    residues = {1}
    for q, e in factors.items():
        residues = {
            r * pow(q, j, m) % m
            for r in residues
            for j in range(2 * e + 1)
        }
    return residues


def subgroup_closure(H: frozenset[int], g: int, m: int) -> frozenset[int]:
    powers = {1}
    value = 1
    while True:
        value = value * g % m
        if value in powers:
            break
        powers.add(value)
    return frozenset(h * c % m for h in H for c in powers)


def subgroups(K: set[int], m: int) -> list[frozenset[int]]:
    found = {frozenset({1})}
    while True:
        added = {
            subgroup_closure(H, g, m)
            for H in found
            for g in K
        } - found
        if not added:
            return sorted(found, key=lambda H: (len(H), sorted(H)))
        found.update(added)


def kneser_data(factors: dict[int, int], m: int, q0: int, K: set[int],
                groups: list[frozenset[int]]) -> tuple[bool, set[int], list[dict]]:
    pieces: list[tuple[int, set[int], int, int]] = []
    product = {1}
    for q, e in factors.items():
        chi = jacobi(q, m)
        if q == q0:
            n, g = e, q * q
        elif chi == -1:
            n, g = e + 1, q * q
        elif chi == 1:
            n, g = 2 * e + 1, q
        else:
            raise AssertionError("x is not coprime to m")
        piece = {pow(g, j, m) for j in range(n)}
        if not piece.issubset(K):
            raise AssertionError(("progression left the Jacobi kernel", m, q, piece))
        pieces.append((q, piece, n, g))
        product = {a * b % m for a in product for b in piece}

    inequalities = []
    passed = True
    for H in groups:
        if len(H) == len(K):
            continue
        lhs = sum(
            len({a * h % m for a in piece for h in H}) - len(H)
            for _, piece, _, _ in pieces
        )
        rhs = len(K) - len(H)
        inequalities.append({"subgroup_order": len(H), "lhs": lhs, "rhs": rhs})
        passed &= lhs >= rhs
    if passed and product != {u for u in range(1, m) if jacobi(u, m) == 1}:
        raise AssertionError(("Kneser test passed without full coverage", m, factors, q0))
    return passed, product, inequalities


def inspect_m31_examples() -> list[dict]:
    m = 31
    H = {pow(2, j, m) for j in range(5)}
    K = {u for u in range(1, m) if jacobi(u, m) == 1}
    if len(K) != 15 or len(H) != 5:
        raise AssertionError("unexpected kernel or subgroup size modulo 31")
    results = []
    for p, q0 in ((11730913, 179), (22740961, 347)):
        x = (p + 3) // 4 + 7
        factors = factor(x)
        if factors != {2: 14, q0: 1} or not residual(p):
            raise AssertionError(("unexpected m=31 example", p, x, factors))
        passed, product, inequalities = kneser_data(factors, m, q0, K, subgroups(K, m))
        residues = divisors_squared_residues(factors, m)
        type_ii, type_i = (-x) % m, (-pow(4, -1, m)) % m
        if passed or product != H or type_ii in residues or type_i in residues:
            raise AssertionError(("m=31 example check failed", p, product, residues))
        results.append({
            "p": p,
            "x_factors": {str(q): e for q, e in factors.items()},
            "kernel_order": len(K),
            "obstructing_subgroup": sorted(H),
            "restricted_product_set": sorted(product),
            "divisor_residues": sorted(residues),
            "targets": {"type_ii": type_ii, "type_i": type_i},
            "kneser_inequalities": inequalities,
        })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=100_000)
    parser.add_argument("--smax", type=int, default=20)
    args = parser.parse_args()
    if args.limit < 5 or args.smax < 1:
        parser.error("need --limit >= 5 and --smax >= 1")
    started = time.perf_counter()
    ps = primes_below(args.limit)
    residual_count = 0
    tested_q0 = 0
    covered_q0 = 0
    checked_safe_threshold = 0
    groups_by_m: dict[int, tuple[set[int], list[frozenset[int]]]] = {}
    for p in ps:
        if not residual(p):
            continue
        residual_count += 1
        a = (p + 3) // 4
        for s in range(1, args.smax + 1):
            m = 4 * s + 3
            if m >= p:
                continue
            x = a + s
            factors = factor(x)
            if m not in groups_by_m:
                K = {u for u in range(1, m) if jacobi(u, m) == 1}
                groups_by_m[m] = K, subgroups(K, m)
            K, groups = groups_by_m[m]
            divisor_residues = divisors_squared_residues(factors, m)
            type_i = (-pow(4, -1, m)) % m
            type_ii = (-x) % m
            succeeds = type_i in divisor_residues or type_ii in divisor_residues
            nonresidues = [q for q in factors if jacobi(q, m) == -1]
            for q0 in nonresidues:
                tested_q0 += 1
                passed, product, _ = kneser_data(factors, m, q0, K, groups)
                if passed:
                    covered_q0 += 1
                    if type_i not in divisor_residues or not succeeds:
                        raise AssertionError(("criterion predicted success incorrectly", p, s, q0))
            if (m > 3 and all(m % q for q in range(2, math.isqrt(m) + 1))
                    and all(((m - 1) // 2) % q for q in range(2, math.isqrt((m - 1) // 2) + 1))):
                r = (m - 1) // 2
                omega = sum(e for q, e in factors.items() if q % m not in (1, m - 1))
                if nonresidues and omega >= r:
                    checked_safe_threshold += 1
                    if not succeeds:
                        raise AssertionError(("safe-prime threshold contradicted", p, s, x, m))

    result = {
        "command": f"python3 research/review/check_kneser_shift.py --limit {args.limit} --smax {args.smax}",
        "limit_exclusive": args.limit,
        "smax": args.smax,
        "residual_primes": residual_count,
        "nonresidue_q0_cases_checked": tested_q0,
        "Kneser_test_passes": covered_q0,
        "safe_prime_threshold_cases_checked": checked_safe_threshold,
        "m31_examples": inspect_m31_examples(),
        "runtime_seconds": round(time.perf_counter() - started, 2),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
    }
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
