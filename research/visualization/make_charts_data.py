#!/usr/bin/env python3
"""Generate charts_data.js for the "Charts" tab of index.html.

It only reads saved outputs; it computes nothing new. Sources:

  research/data/erdos_singular_series_1e8.json     model constants, predictions and counts
  research/data/erdos_joint_failures_1e8.json      N_S(X) for the Theorem 6 sets
  research/data/erdos_shift_criterion_1e8.json     minimal-shift counts below 10^8
  research/data/erdos_shift_character_law_1e8.json next-shift ranking after {1,5}
  research/visualization/data.js                   residual primes below 10^7 with minimal shifts

Status of what is plotted: counts are COMPUTED (finite); predictions come from the
HEURISTIC singular-series model. The page labels each chart accordingly.

Usage (from the repository root):
    .venv/bin/python research/visualization/make_charts_data.py
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = {
    "singular_series": "research/data/erdos_singular_series_1e8.json",
    "joint_failures": "research/data/erdos_joint_failures_1e8.json",
    "shift_criterion": "research/data/erdos_shift_criterion_1e8.json",
    "character_law": "research/data/erdos_shift_character_law_1e8.json",
    "scatter_data": "research/visualization/data.js",
}
OUT = ROOT / "research/visualization/charts_data.js"


def load_json(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text())


def load_data_js(rel: str) -> dict:
    s = (ROOT / rel).read_text()
    return json.loads(s[s.index("{"): s.rindex("}") + 1])


def sha12(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:12]


def main() -> None:
    ss = load_json(SRC["singular_series"])
    jf = load_json(SRC["joint_failures"])
    sc = load_json(SRC["shift_criterion"])
    cl = load_json(SRC["character_law"])
    rd = load_data_js(SRC["scatter_data"])
    sets = ss["jacobi_branch_sets"]
    ckey = "asymptotic_constant_C_S (N ~ C_S X/(log X)^alpha)"

    def model_rows(name):
        return [{"X": r["X"], "observed": r["observed"], "first": r["pred_first_order_integral"],
                 "sd2": r["pred_selberg_delange_2term"], "pure": r["pred_pure_asymptotic"]}
                for r in sets[name]["rows"]]

    residual = {"alpha": 1.5, "C": round(sets["{}"][ckey], 5), "rows": model_rows("{}")}

    model_sets = ["{}", "{1}", "{1,3}", "{1,5}", "{1,2,3,5}"]
    model = {"sets": [{"name": n, "alpha": sets[n]["alpha"], "C": round(sets[n][ckey], 5),
                       "singular_series": round(sets[n]["singular_series"]["singular_series"], 5),
                       "rows": model_rows(n)} for n in model_sets]}

    joint_sets = ["{1}", "{1,3}", "{1,2,3}", "{1,2,3,5}", "{1,2,3,5,11}"]
    joint = {"sets": [{"name": n, "alpha": jf["rows"][0]["sets"][n]["alpha_predicted"],
                       "rows": [{"X": r["X"], "N": r["sets"][n]["N_S"], "L": r["sets"][n]["lemma2_only_L_S"],
                                 "normalized": r["sets"][n]["N_S / (X/(log X)^alpha)"]} for r in jf["rows"]]}
                      for n in joint_sets]}

    min_shift = {"limit": sc["limit"], "total": sc["residual_primes"],
                 "counts": {int(k): v for k, v in sc["min_shift_counts"].items()}}

    rk = cl["next_shift_ranking_relative_to_{1,5}"]
    survivors = rk["pair_all_survivors"]
    ranking = {"survivors": survivors, "spearman_exact": rk["spearman(kappa, exact_rate)"],
               "spearman_leading": rk["spearman(kappa, observed_leading)"],
               "points": [{"t": r["t"], "m": r["m"], "rho": r["kappa=C_{1,5,t}/C_{1,5}"],
                           "exact": r["exact_conditional_failure_rate"],
                           "leading": round(r["observed_leading_count"] / survivors, 5),
                           "branches": len(r["live_leading_branches"])} for r in rk["rows"]],
               "model_slope": round(rk["rows"][0]["predicted_conditional_rate_asymptotic_at_X"]
                                    / rk["rows"][0]["kappa=C_{1,5,t}/C_{1,5}"], 5)}

    # residual primes below 10^7 by (p mod 5, p mod 7) and minimal-shift bin
    p, groups = 1, Counter()
    for gap, s in zip(rd["p_gap_over_24"], rd["min_shift"]):
        p += 24 * gap
        b = "1" if s == 1 else "2" if s == 2 else "3" if s == 3 else "4-7" if s <= 7 else "8+"
        groups[(p % 5, p % 7, b)] += 1
    lanes = []
    for key, m5s, m7s in (("A", (1, 4), (1, 2, 4)), ("C", (2, 3), (1, 2, 4)),
                          ("B", (1, 4), (3, 5, 6)), ("D", (2, 3), (3, 5, 6))):
        for a in m5s:
            for b in m7s:
                lanes.append({"group": key, "m5": a, "m7": b,
                              "bins": {k: groups[(a, b, k)] for k in ("1", "2", "3", "4-7", "8+")}})
    assert sum(sum(l["bins"].values()) for l in lanes) == rd["count"]
    by_residue = {"limit": rd["limit"], "total": rd["count"], "lanes": lanes}

    data = {"generated_by": "research/visualization/make_charts_data.py",
            "sources": {k: {"path": v, "sha256_12": sha12(v)} for k, v in SRC.items()},
            "residual": residual, "model": model, "joint": joint, "min_shift": min_shift,
            "ranking": ranking, "by_residue": by_residue}
    body = json.dumps(data, separators=(",", ":"))
    OUT.write_text("// Generated by research/visualization/make_charts_data.py from saved outputs. Do not edit by hand.\n"
                   "window.CHARTS_DATA = " + body + ";\n")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(body)} bytes)")


if __name__ == "__main__":
    main()
