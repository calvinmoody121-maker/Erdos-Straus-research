#!/usr/bin/env python3
"""Independent bit-mask computation of the antipodal cut-code radius."""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path


def radius_at_order(n: int) -> dict[str, int]:
    edges = list(combinations(range(n), 2))
    m = len(edges)
    all_edges = (1 << m) - 1

    # The cut space acts by translation. Normalize each word so its edges
    # incident to vertex 0 are zero, leaving one representative per coset.
    free_positions = [k for k, (i, _) in enumerate(edges) if i != 0]
    words = [
        sum(((mask >> t) & 1) << edge for t, edge in enumerate(free_positions))
        for mask in range(1 << len(free_positions))
    ]

    cuts = []
    for side_mask in range(1 << (n - 1)):
        cut = 0
        for k, (i, j) in enumerate(edges):
            side_i = 0 if i == 0 else (side_mask >> (i - 1)) & 1
            side_j = 0 if j == 0 else (side_mask >> (j - 1)) & 1
            if side_i != side_j:
                cut |= 1 << k
        cuts.append(cut)

    covering_radius = 0
    for word in words:
        nearest = min(
            min((word ^ cut).bit_count(), (word ^ cut ^ all_edges).bit_count())
            for cut in cuts
        )
        covering_radius = max(covering_radius, nearest)

    return {
        "n": n,
        "edges": m,
        "cut_code_cosets": len(words),
        "covering_radius": covering_radius,
        "F": m - 2 * covering_radius,
    }


def main() -> None:
    rows = [radius_at_order(n) for n in range(2, 8)]
    direct = json.loads(Path(__file__).with_name("exact_small_orders.json").read_text())
    direct_by_n = {row["n"]: row["F"] for row in direct}
    for row in rows:
        assert row["F"] == direct_by_n[row["n"]]
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
