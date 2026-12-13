#!/usr/bin/env python3
"""Record exact quotient profiles for residual primes failing shifts 1 and 5."""

from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time

from classify_ratio_quotient_failures import (
    classify,
    is_residual_prime,
    primes_below,
)


def quadratic_character(q: int, m: int) -> int:
    value = pow(q % m, (m - 1) // 2, m)
    if value == 1:
        return 1
    if value == m - 1:
        return -1
    raise AssertionError(("factor is not a unit modulo shift modulus", q, m))


def valuation(n: int, q: int) -> int:
    exponent = 0
    while n % q == 0:
        n //= q
        exponent += 1
    return exponent


def enrich(record: dict) -> dict:
    m = record["m"]
    factors = {int(q): e for q, e in record["factors"].items()}
    characters = {
        str(q): quadratic_character(q, m) for q in sorted(factors)
    }
    omega = sum(
        e for q, e in factors.items() if q % m not in (1, m - 1)
    )
    return {
        **record,
        "quadratic_characters": characters,
        "omega_mod_m": omega,
        "all_factors_quadratic_residues": all(
            sign == 1 for sign in characters.values()
        ),
    }


def classify_pair(p: int) -> dict | None:
    shift1 = classify(p, 1)
    shift5 = classify(p, 5)
    if shift1 is None or shift5 is None:
        return None

    x1 = shift1["x"]
    x5 = shift5["x"]
    if x5 - x1 != 4:
        raise AssertionError(("shifted quantities are not separated by 4", p))
    if x1 % 6 != 2 or x5 % 6 != 0:
        raise AssertionError(("residual-prime local conditions failed", p))
    if "2" not in shift1["factors"] or "2" not in shift5["factors"] or "3" not in shift5["factors"]:
        raise AssertionError(("forced small factors missing", p))

    shift1 = enrich(shift1)
    shift5 = enrich(shift5)
    if not shift1["all_factors_quadratic_residues"]:
        raise AssertionError(("shift 1 failure violates Theorem 1", p))
    if (
        shift1["stabilizer_order"] != 3
        or shift1["quotient_index"] != 2
        or shift1["ratio_quotient_size"] != 1
    ):
        raise AssertionError(("shift 1 failure has unexpected quotient", p))
    if quadratic_character(p, 7) != 1:
        raise AssertionError(("shift 1 failure does not force p to be a residue", p))
    if shift5["all_factors_quadratic_residues"]:
        shift5_type = "jacobi-forced"
        if quadratic_character(p, 23) != 1:
            raise AssertionError(("forced shift 5 failure does not force p to be a residue", p))
    else:
        shift5_type = "safe-prime-exponent"
        if shift5["omega_mod_m"] >= 11:
            raise AssertionError(("shift 5 failure violates Theorem 5", p))

    factors1 = {int(q) for q in shift1["factors"]}
    factors5 = {int(q) for q in shift5["factors"]}
    shared = sorted(factors1 & factors5)
    if any(q != 2 for q in shared):
        raise AssertionError(("adjacent shifts share an odd prime factor", p))
    common_divisor = math.gcd(x1, x5)
    if common_divisor not in (2, 4):
        raise AssertionError(("gcd of shifted quantities is not 2 or 4", p))
    e1, e5 = valuation(x1, 2), valuation(x5, 2)
    if (
        (e1 == 1 and e5 != 1)
        or (e1 == 2 and e5 < 3)
        or (e1 >= 3 and e5 != 2)
    ):
        raise AssertionError(("2-adic shift relation failed", p, e1, e5))

    return {
        "p": p,
        "p_mod_7": p % 7,
        "p_mod_23": p % 23,
        "p_mod_16": p % 16,
        "p_mod_161": p % 161,
        "p_mod_368": p % 368,
        "x1": x1,
        "x5": x5,
        "gcd_x1_x5": common_divisor,
        "v2_x1": e1,
        "v2_x5": e5,
        "shared_prime_factors": shared,
        "shift5_failure_type": shift5_type,
        "shift1": shift1,
        "shift5": shift5,
    }


def profile_key(row: dict) -> str:
    parts = []
    for name in ("shift1", "shift5"):
        shift = row[name]
        factor_orders = tuple(
            item["order"] for item in shift["factor_coset_orders"]
        )
        character_signature = tuple(
            shift["quadratic_characters"][str(item["q"])]
            for item in shift["factor_coset_orders"]
        )
        parts.append(
            (
                shift["stabilizer_order"],
                shift["quotient_index"],
                shift["ratio_quotient_size"],
                shift["target_coset_count"],
                factor_orders,
                character_signature,
            )
        )
    return json.dumps(
        {"shift1": parts[0], "shift5": parts[1], "shift5_type": row["shift5_failure_type"]},
        separators=(",", ":"),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    if args.limit < 100:
        parser.error("--limit must be at least 100")

    started = time.perf_counter()
    residual_count = 0
    rows = []
    for p in primes_below(args.limit):
        if not is_residual_prime(p):
            continue
        residual_count += 1
        row = classify_pair(p)
        if row is not None:
            rows.append(row)

    profiles: dict[str, dict] = {}
    for row in rows:
        key = profile_key(row)
        if key not in profiles:
            profiles[key] = {"count": 0, "example_p": row["p"]}
        profiles[key]["count"] += 1

    type_counts = {}
    for row in rows:
        kind = row["shift5_failure_type"]
        type_counts[kind] = type_counts.get(kind, 0) + 1

    result = {
        "command": (
            "python3 research/review/classify_pair_obstructions_15.py "
            f"--limit {args.limit}"
        ),
        "limit_exclusive": args.limit,
        "shifts": [1, 5],
        "residual_primes": residual_count,
        "joint_failures": len(rows),
        "shift5_failure_types": dict(sorted(type_counts.items())),
        "profile_count": len(profiles),
        "profiles": dict(sorted(profiles.items())),
        "survivors": rows,
        "runtime_seconds": round(time.perf_counter() - started, 3),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "randomness": "none",
        "status": "COMPUTED ONLY; not a proof",
    }
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
