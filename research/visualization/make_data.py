#!/usr/bin/env python3
"""Generate data.js for the residual-prime scatter in index.html.

For every residual prime p < LIMIT (p = 1 mod 24 and every prime factor of
(p+3)/4 is 1 mod 3; see ../erdos_straus.md) this records

  * p                     (stored as gaps / 24, since all p are 1 mod 24)
  * the minimal shift s   (smallest s >= 1 for which Lemma 1 gives y, z)
  * flag bits:
      1  Theorem 1 condition: (p+7)/4 has a prime factor = 3, 5, 6 (mod 7)
      2  Theorem 2 condition: (p+15)/4 has a prime factor q with (q/15) = -1
      4  shift 3 succeeds by the direct criterion (Lemma 1)
      8  p lies in one of Mordell's classes 1,121,169,289,361,529 (mod 840)
     16  shift 2 succeeds by the direct criterion (Lemma 1)
     32  Theorem 3 failure condition: (a) or (b) holds for x = (p+11)/4

p mod 5 and p mod 7 are not stored: the page reads them off p exactly.

The theorem conditions are computed by factoring, independently of the
direct criterion, and the script asserts that they agree with it (Theorem 1:
condition <=> s == 1; Theorem 2: condition <=> shift 3 succeeds; Theorem 3:
(a) or (b) <=> shift 2 fails; Corollary: not Mordell => s <= 3). A mismatch aborts the run. The record primes also
get an explicit representation 4/p = 1/x + 1/y + 1/z from shift_solution,
re-checked here with exact rational arithmetic.

Usage (from the repository root):
    .venv/bin/python research/visualization/make_data.py --limit 10000000
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from sympy import factorint, jacobi_symbol, primerange  # noqa: E402

from research.erdos.erdos_shift_criterion import is_residual_prime, shift_solution  # noqa: E402

MORDELL = {1, 121, 169, 289, 361, 529}
RECORDS = [73, 1129, 1201, 21169, 118801, 8803369]


def theorem1_condition(p: int) -> bool:
    return any(q % 7 in (3, 5, 6) for q in factorint((p + 7) // 4))


def theorem2_condition(p: int) -> bool:
    return any(jacobi_symbol(q, 15) == -1 for q in factorint((p + 15) // 4) if q % 3 and q % 5)


def theorem3_fails(p: int) -> bool:
    """Theorem 3: shift 2 fails iff (a) or (b) holds for x = (p+11)/4."""
    f = factorint((p + 11) // 4)
    if all(q % 11 in (1, 3, 4, 5, 9) for q in f):  # (a)
        return True
    if f.get(3) != 1:  # (b) needs 3 || x
        return False
    rest = {q: v for q, v in f.items() if q != 3}
    if any(q % 11 not in (1, 2, 6) for q in rest):
        return False
    P = sum(v for q, v in rest.items() if q % 11 == 2)
    M = sum(v for q, v in rest.items() if q % 11 == 6)
    return P <= 1 and M <= 1  # (b)


def build(limit: int, smax: int) -> dict:
    a_prev = 1
    gaps, shifts, flags = [], [], []
    counts = Counter()
    records = []
    for p in primerange(5, limit):
        if not is_residual_prime(p):
            continue
        a = (p + 3) // 4
        s0 = None
        for s in range(1, smax + 1):
            if 4 * s + 3 >= p:
                break
            if shift_solution(p, s) is not None:
                s0 = s
                break
        if s0 is None:
            raise SystemExit(f"no shift <= {smax} found for p={p}; raise --smax")
        t1 = theorem1_condition(p)
        t2 = theorem2_condition(p)
        sh3 = shift_solution(p, 3) is not None
        sh2 = shift_solution(p, 2) is not None
        t3f = theorem3_fails(p)
        if t3f == sh2:
            raise AssertionError(("Theorem 3 mismatch", p, t3f, sh2))
        mordell = p % 840 in MORDELL
        if t1 != (s0 == 1):
            raise AssertionError(("Theorem 1 mismatch", p, s0, t1))
        if t2 != sh3:
            raise AssertionError(("Theorem 2 mismatch", p, t2, sh3))
        if not mordell and s0 > 3:
            raise AssertionError(("Corollary mismatch", p, s0))
        f = (1 if t1 else 0) | (2 if t2 else 0) | (4 if sh3 else 0) | (8 if mordell else 0)
        f |= (16 if sh2 else 0) | (32 if t3f else 0)
        if (p - a_prev) % 24:
            raise AssertionError(("not 1 mod 24", p))
        gaps.append((p - a_prev) // 24)
        a_prev = p
        shifts.append(s0)
        flags.append(f)
        counts[s0] += 1
        if p in RECORDS:
            x, y, z = shift_solution(p, s0)
            assert x == a + s0
            assert Fraction(4, p) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
            records.append({"p": p, "s": s0, "m": 4 * s0 + 3, "x": str(x), "y": str(y), "z": str(z)})
    return {
        "limit": limit,
        "smax": smax,
        "count": len(shifts),
        "min_shift_counts": {str(k): v for k, v in sorted(counts.items())},
        "p_gap_over_24": gaps,
        "min_shift": shifts,
        "flags": flags,
        "records": records,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=10_000_000, help="residual primes p < LIMIT")
    parser.add_argument("--smax", type=int, default=60, help="largest shift to try")
    parser.add_argument("--out", type=Path, default=HERE / "data.js")
    args = parser.parse_args()
    start = time.perf_counter()
    data = build(args.limit, args.smax)
    data["generated_by"] = "research/visualization/make_data.py"
    data["runtime_seconds"] = round(time.perf_counter() - start, 1)
    body = json.dumps(data, separators=(",", ":"))
    args.out.write_text(
        "// Generated by research/visualization/make_data.py. Do not edit by hand.\n"
        "// p is stored as cumulative gaps / 24 starting from 1; flags: 1=Thm1 cond, "
        "2=Thm2 cond, 4=shift 3 succeeds, 8=Mordell class, 16=shift 2 succeeds, 32=Thm 3 fail condition.\n"
        f"window.RESIDUAL_DATA = {body};\n",
        encoding="utf-8",
    )
    print(
        f"wrote {args.out} : {data['count']} residual primes below {args.limit}, "
        f"min shift counts {data['min_shift_counts']}, {data['runtime_seconds']} s"
    )


if __name__ == "__main__":
    main()
