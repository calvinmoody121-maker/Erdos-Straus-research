#!/usr/bin/env python3
"""Classify residual-prime shift failures by their exact ratio-set quotient.

Standard-library-only independent implementation. This is finite evidence,
not a proof of the quotient theorem or of any asymptotic statement.
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time


def primes_below(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * limit
    if limit > 0:
        sieve[0] = 0
    if limit > 1:
        sieve[1] = 0
    for q in range(2, math.isqrt(limit - 1) + 1):
        if sieve[q]:
            sieve[q * q:limit:q] = b"\x00" * (
                ((limit - 1 - q * q) // q) + 1
            )
    return [n for n in range(2, limit) if sieve[n]]


def factor(n: int) -> dict[int, int]:
    result: dict[int, int] = {}
    q = 2
    while q * q <= n:
        while n % q == 0:
            result[q] = result.get(q, 0) + 1
            n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def is_residual_prime(p: int) -> bool:
    return p % 24 == 1 and all(q % 3 == 1 for q in factor((p + 3) // 4))


def product_set(
    factors: dict[int, int], m: int, symmetric: bool
) -> set[int]:
    result = {1}
    for q, e in factors.items():
        if symmetric:
            powers = {pow(q, j, m) for j in range(-e, e + 1)}
        else:
            powers = {pow(q, j, m) for j in range(2 * e + 1)}
        result = {a * b % m for a in result for b in powers}
    return result


def coset_representative(a: int, subgroup: set[int], m: int) -> int:
    return min(a * h % m for h in subgroup)


def classify(p: int, s: int) -> dict | None:
    m = 4 * s + 3
    if m >= p:
        return None
    x = (p + m) // 4
    factors = factor(x)
    units = {a for a in range(1, m) if math.gcd(a, m) == 1}
    ratio_set = product_set(factors, m, symmetric=True)
    divisor_set = product_set(factors, m, symmetric=False)

    type_ii = -x % m
    type_i = -pow(4, -1, m) % m
    direct_success = type_ii in divisor_set or type_i in divisor_set
    targets = {-1 % m, -p % m, -pow(p, -1, m) % m}
    ratio_success = bool(ratio_set & targets)
    if direct_success != ratio_success:
        raise AssertionError(("ratio/divisor mismatch", p, s, factors))
    if direct_success:
        return None

    stabilizer = {
        h for h in units
        if {h * q % m for q in ratio_set} == ratio_set
    }
    if not stabilizer:
        raise AssertionError(("empty stabilizer", p, s))
    index = len(units) // len(stabilizer)
    target_cosets = {
        coset_representative(t, stabilizer, m) for t in targets
    }
    quotient_product = {
        coset_representative(q, stabilizer, m) for q in ratio_set
    }
    if len(ratio_set) != len(stabilizer) * len(quotient_product):
        raise AssertionError(("quotient orbit count mismatch", p, s))
    if target_cosets & quotient_product:
        raise AssertionError(("target coset present in failure", p, s))
    if len(quotient_product) > index - len(target_cosets):
        raise AssertionError(("Kneser upper bound violated", p, s))

    factor_coset_orders = []
    kneser_sum = 0
    for q, e in sorted(factors.items()):
        order = 1
        while pow(q, order, m) not in stabilizer:
            order += 1
        factor_coset_orders.append({"q": q, "exponent": e, "order": order})
        kneser_sum += min(2 * e, order - 1)
    if 1 + kneser_sum > len(quotient_product):
        raise AssertionError(("Kneser lower bound violated", p, s, factors))
    if kneser_sum > index - len(target_cosets) - 1:
        raise AssertionError(("Kneser deficit violated", p, s, factors))

    return {
        "p": p,
        "s": s,
        "m": m,
        "x": x,
        "factors": {str(q): e for q, e in sorted(factors.items())},
        "unit_group_order": len(units),
        "jacobi_kernel_order": len(units) // 2,
        "stabilizer_order": len(stabilizer),
        "stabilizer": sorted(stabilizer),
        "quotient_index": index,
        "ratio_quotient_size": len(quotient_product),
        "target_coset_count": len(target_cosets),
        "ratio_quotient_representatives": sorted(quotient_product),
        "target_coset_representatives": sorted(target_cosets),
        "factor_coset_orders": factor_coset_orders,
        "kneser_sum": kneser_sum,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=1_000_000)
    parser.add_argument("--smax", type=int, default=20)
    args = parser.parse_args()
    if args.limit < 100 or args.smax < 1:
        parser.error("need --limit >= 100 and --smax >= 1")

    started = time.perf_counter()
    residual_count = 0
    failure_count = 0
    modulus_counts: dict[str, int] = {}
    profiles: dict[str, dict] = {}
    for p in primes_below(args.limit):
        if not is_residual_prime(p):
            continue
        residual_count += 1
        for s in range(1, args.smax + 1):
            record = classify(p, s)
            if record is None:
                continue
            failure_count += 1
            m_key = str(record["m"])
            modulus_counts[m_key] = modulus_counts.get(m_key, 0) + 1
            key = (
                f"m={record['m']};index={record['quotient_index']};"
                f"stabilizer={record['stabilizer_order']};"
                f"target_cosets={record['target_coset_count']};"
                f"ratio_size={record['ratio_quotient_size']};"
                f"prime_factors={len(record['factors'])}"
            )
            if key not in profiles:
                profiles[key] = {
                    "count": 0,
                    "representative": {
                        "p": record["p"],
                        "s": record["s"],
                        "x": record["x"],
                        "factors": record["factors"],
                        "unit_group_order": record["unit_group_order"],
                        "jacobi_kernel_order": record["jacobi_kernel_order"],
                        "stabilizer": record["stabilizer"],
                        "ratio_quotient_representatives":
                            record["ratio_quotient_representatives"],
                        "target_coset_representatives":
                            record["target_coset_representatives"],
                        "factor_coset_orders": record["factor_coset_orders"],
                        "kneser_sum": record["kneser_sum"],
                    },
                }
            profiles[key]["count"] += 1

    result = {
        "command": (
            "python3 research/review/classify_ratio_quotient_failures.py "
            f"--limit {args.limit} --smax {args.smax}"
        ),
        "limit_exclusive": args.limit,
        "smax": args.smax,
        "residual_primes": residual_count,
        "failure_count": failure_count,
        "modulus_failure_counts": dict(sorted(modulus_counts.items(),
                                               key=lambda item: int(item[0]))),
        "structural_profiles": dict(sorted(profiles.items())),
        "runtime_seconds": round(time.perf_counter() - started, 3),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "randomness": "none",
        "status": "COMPUTED ONLY; not a proof",
    }
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
