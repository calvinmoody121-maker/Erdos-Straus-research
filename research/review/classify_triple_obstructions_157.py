#!/usr/bin/env python3
"""Apply the exact shift-7 quotient test to the saved E_{1,5} survivors.

This starts from the pair-profile output rather than independently scanning a
third prime list. All results are finite computation, not a theorem.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from pathlib import Path

from classify_pair_obstructions_15 import profile_key
from classify_ratio_quotient_failures import classify


def character(q: int, m: int) -> int:
    value = pow(q % m, (m - 1) // 2, m)
    if value == 1:
        return 1
    if value == m - 1:
        return -1
    raise AssertionError((q, m, value))


def shift7_key(record: dict) -> str:
    return json.dumps(
        {
            "stabilizer_order": record["stabilizer_order"],
            "quotient_index": record["quotient_index"],
            "ratio_quotient_size": record["ratio_quotient_size"],
            "target_coset_count": record["target_coset_count"],
            "factor_orders": [
                [item["order"], character(item["q"], 31)]
                for item in record["factor_coset_orders"]
            ],
        },
        separators=(",", ":"),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("research/review/data/pair_obstructions_15_1e7.json"),
    )
    args = parser.parse_args()
    started = time.perf_counter()
    pair_data = json.loads(args.input.read_text())

    transitions: dict[str, dict] = {}
    shift5_outcomes: dict[str, Counter] = {}
    shift7_failure_profiles: dict[str, dict] = {}
    triple_rows: list[dict] = []
    shift7_success = Counter()
    shift7_failure = Counter()

    for pair in pair_data["survivors"]:
        p = pair["p"]
        pair_profile = profile_key(pair)
        pair_type = pair["shift5_failure_type"]
        profile = transitions.setdefault(
            pair_profile,
            {"count": 0, "shift5_type": pair_type, "example_p": p,
             "shift7_success": 0, "shift7_failure": 0},
        )
        profile["count"] += 1

        shift7 = classify(p, 7)
        if shift7 is None:
            profile["shift7_success"] += 1
            shift7_success[pair_type] += 1
            continue

        profile["shift7_failure"] += 1
        shift7_failure[pair_type] += 1
        key = shift7_key(shift7)
        family = shift7_failure_profiles.setdefault(
            key, {"count": 0, "example_p": p, "shift5_type": pair_type}
        )
        family["count"] += 1
        triple_rows.append(
            {
                "p": p,
                "shift5_type": pair_type,
                "pair_profile": pair_profile,
                "shift7": shift7,
            }
        )

    result = {
        "command": (
            "python3 research/review/classify_triple_obstructions_157.py "
            f"--input {args.input.as_posix()}"
        ),
        "input": args.input.as_posix(),
        "input_sha256": __import__("hashlib").sha256(args.input.read_bytes()).hexdigest(),
        "limit_exclusive": pair_data["limit_exclusive"],
        "pair_failures": len(pair_data["survivors"]),
        "triple_failures": len(triple_rows),
        "eliminated_by_shift7": len(pair_data["survivors"]) - len(triple_rows),
        "shift7_success_by_shift5_type": dict(sorted(shift7_success.items())),
        "shift7_failure_by_shift5_type": dict(sorted(shift7_failure.items())),
        "pair_to_triple_profiles": dict(sorted(transitions.items())),
        "shift7_failure_profiles": dict(sorted(shift7_failure_profiles.items())),
        "triple_survivors": triple_rows,
        "runtime_seconds": round(time.perf_counter() - started, 3),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "randomness": "none",
        "status": "COMPUTED ONLY; exact finite quotient classification",
    }
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
