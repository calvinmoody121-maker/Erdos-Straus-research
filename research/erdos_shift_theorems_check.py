#!/usr/bin/env python3
"""Check Theorems 1 and 2 and the Mordell corollary of erdos_straus.md.

For every residual prime p below the limit, compare each theorem's prediction
with the direct divisor criterion (Lemma 1, via shift_solution):

  Theorem 1 (shift 1): succeeds iff p = 3, 5, 6 (mod 7) or (p+7)/4 has a
      prime factor q = 3, 5, 6 (mod 7).
  Theorem 2 (shift 3): succeeds iff p = 2, 3 (mod 5) or (p+15)/4 has a prime
      factor q with Jacobi symbol (q/15) = -1, i.e. q = 7, 11, 13, 14 (mod 15).
  Corollary: if p is not 1, 121, 169, 289, 361, 529 (mod 840), some shift
      s <= 3 succeeds.

Exits with status 1 on any mismatch. Requires Python 3.10+ and SymPy.
"""

from __future__ import annotations

import argparse
import json
import sys

from sympy import factorint, primerange

from erdos_shift_criterion import is_residual_prime, shift_solution

MORDELL_CLASSES = {1, 121, 169, 289, 361, 529}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=10_000_000, help="check primes p < LIMIT")
    args = parser.parse_args()

    residual = fail1 = fail3 = 0
    mismatches = {"theorem_1": [], "theorem_2": [], "corollary": []}
    for p in primerange(73, args.limit):
        if not is_residual_prime(p):
            continue
        residual += 1

        f1 = factorint((p + 7) // 4)
        predicted1 = p % 7 in (3, 5, 6) or any(q % 7 in (3, 5, 6) for q in f1)
        actual1 = shift_solution(p, 1, f1) is not None
        fail1 += not actual1
        if predicted1 != actual1:
            mismatches["theorem_1"].append(p)

        f3 = factorint((p + 15) // 4)
        predicted3 = p % 5 in (2, 3) or any(q % 15 in (7, 11, 13, 14) for q in f3)
        actual3 = shift_solution(p, 3, f3) is not None
        fail3 += not actual3
        if predicted3 != actual3:
            mismatches["theorem_2"].append(p)

        if p % 840 not in MORDELL_CLASSES and not (
            actual1 or actual3 or shift_solution(p, 2) is not None
        ):
            mismatches["corollary"].append(p)

    print(json.dumps({
        "limit": args.limit,
        "residual_primes": residual,
        "shift_1_failures": fail1,
        "shift_3_failures": fail3,
        "mismatches": mismatches,
    }, indent=2))
    if any(mismatches.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
