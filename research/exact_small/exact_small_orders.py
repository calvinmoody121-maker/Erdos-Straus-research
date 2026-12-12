#!/usr/bin/env python3
"""Exact exhaustive values for the min-max sign quadratic form, at small n.

The search fixes a gauge by making every edge incident to vertex 0 positive.
Switching a signing by vertex signs preserves its maximum, so this visits one
representative of every switching class. Global spin flip lets us also fix
x_0=+1.
"""

from __future__ import annotations

import argparse
import json
from itertools import combinations


def solve_order(n: int) -> dict[str, object]:
    if n < 2:
        return {"n": n, "edges": 0, "representatives": 1, "F": 0, "signs": []}

    edges = list(combinations(range(n), 2))
    fixed_edges = [edge for edge in edges if edge[0] == 0]
    free_edges = [edge for edge in edges if edge[0] != 0]
    spins = [
        [1] + [1 if (mask >> (i - 1)) & 1 else -1 for i in range(1, n)]
        for mask in range(1 << (n - 1))
    ]

    best_value: int | None = None
    best_signs: list[int] | None = None
    representatives = 1 << len(free_edges)

    for mask in range(representatives):
        signs = [1] * len(fixed_edges)
        signs.extend(1 if (mask >> k) & 1 else -1 for k in range(len(free_edges)))

        maximum = 0
        for x in spins:
            value = abs(sum(a * x[i] * x[j] for a, (i, j) in zip(signs, edges)))
            maximum = max(maximum, value)
            if best_value is not None and maximum >= best_value:
                break

        if best_value is None or maximum < best_value:
            best_value = maximum
            best_signs = signs

    assert best_value is not None and best_signs is not None
    matrix = [[0] * n for _ in range(n)]
    for sign, (i, j) in zip(best_signs, edges):
        matrix[i][j] = matrix[j][i] = sign

    return {
        "n": n,
        "edges": len(edges),
        "representatives": representatives,
        "F": best_value,
        "antipodal_cut_covering_radius": (len(edges) - best_value) // 2,
        "witness_sign_matrix": matrix,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, default=7)
    args = parser.parse_args()
    if args.max_order < 2:
        parser.error("--max-order must be at least 2")
    print(json.dumps([solve_order(n) for n in range(2, args.max_order + 1)], indent=2))


if __name__ == "__main__":
    main()
