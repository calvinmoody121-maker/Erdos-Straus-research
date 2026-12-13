#!/usr/bin/env python3
"""Joint failure counts N_S(X) for sets S of shifts (Theorem 6 of erdos_straus.md).

For each set S of shifts and each checkpoint X, count residual primes p < X for
which EVERY shift in S fails (N_S), and those for which every shift in S fails
by Lemma 2 (L_S). Compare N_S with the order X/(log X)^{3/2+|S|/2} predicted by
Theorem 6, and compare N_S/R (R = number of residual primes) with the product of
the single-shift failure shares, as a test of independence between shifts.

Every shift is tested for every prime (not only up to the minimal shift). Shift
outcomes come from shift_solution (Lemma 1), which verifies each representation
with exact rational arithmetic. Primes p <= 4*max(S)+3 are skipped (Lemma 1
needs m < p). With the default sets, max m = 47 is below the smallest residual
prime 73, so nothing is skipped.

Requires Python 3.10+ and SymPy.
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time
from itertools import combinations

import sympy
from sympy import factorint, jacobi_symbol, primerange

from erdos_shift_criterion import is_residual_prime, shift_solution

DEFAULT_SETS = [(1,), (2,), (3,), (5,), (1, 2), (1, 3), (2, 3), (1, 2, 3),
                (1, 2, 3, 5), (1, 2, 3, 5, 11)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=10**8)
    parser.add_argument("--shifts", help="comma-separated shifts; count all subsets up to --max-set-size")
    parser.add_argument("--max-set-size", type=int, default=2,
                        help="largest subset size when --shifts is given (default: 2)")
    args = parser.parse_args()
    if args.shifts is not None:
        try:
            requested_shifts = [int(value) for value in args.shifts.split(",")]
        except ValueError:
            parser.error("--shifts must be a comma-separated list of positive integers")
        if not requested_shifts or any(s < 1 for s in requested_shifts):
            parser.error("--shifts must contain positive integers")
        if len(set(requested_shifts)) != len(requested_shifts):
            parser.error("--shifts must not contain duplicates")
        if args.max_set_size < 1:
            parser.error("--max-set-size must be at least 1")
        shifts_requested = sorted(requested_shifts)
        sets = [combo for size in range(1, min(args.max_set_size, len(shifts_requested)) + 1)
                for combo in combinations(shifts_requested, size)]
    else:
        sets = DEFAULT_SETS
    shifts = sorted({s for S in sets for s in S})
    start = 4 * max(shifts) + 4
    checkpoints = [10**k for k in range(5, 20) if 10**k < args.limit] + [args.limit]
    t0 = time.perf_counter()

    residual = 0
    N = {S: 0 for S in sets}
    L = {S: 0 for S in sets}
    rows = []
    ci = 0
    for p in primerange(start, args.limit):
        while p >= checkpoints[ci]:
            rows.append((checkpoints[ci], residual, dict(N), dict(L)))
            ci += 1
        if not is_residual_prime(p):
            continue
        residual += 1
        a = (p + 3) // 4
        fails, lemma2 = set(), set()
        for s in shifts:
            m, x = 4 * s + 3, a + s
            f = factorint(x)
            if shift_solution(p, s, f) is None:
                fails.add(s)
                if all(jacobi_symbol(q, m) == 1 for q in f):
                    lemma2.add(s)
        for S in sets:
            if fails.issuperset(S):
                N[S] += 1
            if lemma2.issuperset(S):
                L[S] += 1
    rows.append((checkpoints[-1], residual, dict(N), dict(L)))

    out = []
    for X, R, n, l in rows:
        logX = math.log(X)
        share = {S: n[S] / R for S in sets}
        entry = {"X": X, "residual": R, "sets": {}}
        for S in sets:
            alpha = 1.5 + len(S) / 2
            indep = math.prod(share[(s,)] if (s,) in share else float("nan") for s in S)
            entry["sets"]["{" + ",".join(map(str, S)) + "}"] = {
                "N_S": n[S],
                "lemma2_only_L_S": l[S],
                "alpha_predicted": alpha,
                "N_S / (X/(log X)^alpha)": round(n[S] / (X / logX**alpha), 4),
                "share N_S/R": round(share[S], 5),
                "product of single-shift shares": round(indep, 5) if indep == indep else None,
                "share / product": round(share[S] / indep, 3) if indep and indep == indep else None,
            }
        out.append(entry)

    command = "python3 research/erdos/erdos_joint_failures.py --limit %d" % args.limit
    if args.shifts is not None:
        command += " --shifts %s --max-set-size %d" % (args.shifts, args.max_set_size)
    print(json.dumps({
        "command": command,
        "shifts": shifts,
        "max_set_size": max(map(len, sets)),
        "primes_from": start,
        "rows": out,
        "runtime_seconds": round(time.perf_counter() - t0, 1),
        "python": sys.version.split()[0],
        "sympy": sympy.__version__,
        "platform": platform.platform(),
    }, indent=1))


if __name__ == "__main__":
    main()
