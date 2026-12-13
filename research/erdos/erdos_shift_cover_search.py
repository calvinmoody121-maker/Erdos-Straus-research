#!/usr/bin/env python3
"""Find small shift sets minimizing simultaneous failures below LIMIT."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from itertools import combinations

import numpy
import sympy
from sympy import factorint, primerange

from erdos_shift_criterion import is_residual_prime, shift_solution


def analyse(limit: int, max_shift: int, max_set_size: int) -> dict:
    shifts = tuple(range(1, max_shift + 1))
    full_modulus = 4 * max_shift + 3
    frequencies = numpy.zeros(1 << max_shift, dtype=numpy.int64)
    low_records: list[tuple[int, int]] = []
    residual = 0

    for p in primerange(5, limit):
        if not is_residual_prime(p):
            continue
        residual += 1
        a = (p + 3) // 4
        failures = 0
        if p > full_modulus:
            for s in shifts:
                factors = factorint(a + s)
                if shift_solution(p, s, factors) is None:
                    failures |= 1 << (s - 1)
            frequencies[failures] += 1
        else:
            for s in shifts:
                if 4 * s + 3 >= p:
                    break
                factors = factorint(a + s)
                if shift_solution(p, s, factors) is None:
                    failures |= 1 << (s - 1)
            low_records.append((p, failures))

    superset_counts = frequencies.copy()
    for bit in range(max_shift):
        block = 1 << bit
        view = superset_counts.reshape(-1, 2, block)
        view[:, 0, :] += view[:, 1, :]

    def count_failures(subset: tuple[int, ...]) -> int:
        mask = sum(1 << (s - 1) for s in subset)
        largest_modulus = 4 * subset[-1] + 3
        low_count = sum(
            1 for p, failures in low_records
            if p > largest_modulus and failures & mask == mask
        )
        return int(superset_counts[mask]) + low_count

    results = {}
    first_zero_size = None
    zero_sets = []
    for size in range(1, min(max_set_size, max_shift) + 1):
        best_count = None
        best_sets = []
        for subset in combinations(shifts, size):
            count = count_failures(subset)
            if best_count is None or count < best_count:
                best_count = count
                best_sets = [subset]
            elif count == best_count:
                best_sets.append(subset)
        results[str(size)] = {
            "minimum_N_S": best_count,
            "best_sets": [list(subset) for subset in best_sets],
        }
        if best_count == 0:
            zero_sets = [list(subset) for subset in best_sets]
            if first_zero_size is None:
                first_zero_size = size

    return {
        "limit_exclusive": limit,
        "shifts": list(shifts),
        "max_set_size": max_set_size,
        "residual_primes_tested": residual,
        "domain": "For each S, count residual p < limit with 4*max(S)+3 < p.",
        "method": "Exact fixed-shift criterion via shift_solution; superset zeta transform.",
        "best_by_cardinality": results,
        "smallest_zero_failure_size": first_zero_size,
        "zero_failure_sets_at_smallest_size": zero_sets,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=10**8)
    parser.add_argument("--max-shift", type=int, default=20)
    parser.add_argument("--max-set-size", type=int, default=4)
    args = parser.parse_args()
    if args.limit < 5 or args.max_shift < 1:
        parser.error("need --limit >= 5 and --max-shift >= 1")
    if not 1 <= args.max_set_size <= args.max_shift:
        parser.error("--max-set-size must be between 1 and --max-shift")

    started = time.perf_counter()
    result = analyse(args.limit, args.max_shift, args.max_set_size)
    result.update({
        "command": (
            "python3 research/erdos/erdos_shift_cover_search.py "
            f"--limit {args.limit} --max-shift {args.max_shift} "
            f"--max-set-size {args.max_set_size}"
        ),
        "runtime_seconds": round(time.perf_counter() - started, 1),
        "python": sys.version.split()[0],
        "sympy": sympy.__version__,
        "numpy": numpy.__version__,
        "platform": platform.platform(),
        "randomness": "none",
    })
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
