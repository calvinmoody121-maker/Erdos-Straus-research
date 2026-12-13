#!/usr/bin/env python3
"""Character classes, local-zero search and a theoretical next-shift ranking for residual primes.

HEURISTIC model (see erdos_singular_series.py), COMPUTED tests only.

Parts
  1. Shift table t <= T: m_t, its odd quadratic characters (leading branches), the Jacobi branch,
     character-equivalence classes, and which branches are killed by a local (congruence) condition.
  2. F2-rank of the Jacobi characters of small sets S0 = {0} u S, with examples of dependent sets,
     and the conductor factor 2^(|S0| - rank) predicted by the rank law.
  3. Local-zero search: every S in {1..Tz} with |S| <= 3 and every choice of leading branches.
  4. Next-shift ranking relative to S = {1,5}: predicted constant ratio, predicted vs observed
     leading-branch counts below the limit, and the exact empirical failure rate of shift t among
     the saved {1,5} failures (Bradford criterion via erdos_shift_criterion.shift_solution).

Usage:
  python3 research/erdos/erdos_shift_character_law.py --limit 100000000 \
      --pair-data research/review/data/pair_obstructions_15_1e8.json \
      --out research/data/erdos_shift_character_law_1e8.json
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
import sys
import time
from pathlib import Path

import numpy as np
import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from erdos_singular_series import (Branch, char_rank, jacobi_set, odd_branches,  # noqa: E402
                                   prime_sieve, sd_constants, singular_series)
from erdos_shift_criterion import shift_solution  # noqa: E402


def spf_sieve(n: int) -> np.ndarray:
    spf = np.zeros(n + 1, dtype=np.int32)
    for q in range(2, int(n ** 0.5) + 1):
        if spf[q] == 0:
            sl = spf[q * q :: q]
            sl[sl == 0] = q
    idx = np.flatnonzero(spf == 0)
    spf[idx] = idx
    return spf


def factor(n: int, spf: np.ndarray) -> dict[int, int]:
    out: dict[int, int] = {}
    while n > 1:
        q = int(spf[n])
        while n % q == 0:
            n //= q
            out[q] = out.get(q, 0) + 1
    return out


def in_branch(fac: dict[int, int], br: Branch) -> bool:
    return all(br.m % q != 0 and br.table[q % br.qprod] == 1 for q in fac)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10 ** 8)
    ap.add_argument("--max-shift", type=int, default=50)
    ap.add_argument("--zero-search-max", type=int, default=24)
    ap.add_argument("--euler-cutoff", type=int, default=10 ** 6)
    ap.add_argument("--pair-data", default="research/review/data/pair_obstructions_15_1e8.json")
    ap.add_argument("--out", default="research/data/erdos_shift_character_law_1e8.json")
    args = ap.parse_args()
    t0 = time.time()
    T = args.max_shift
    primes = np.flatnonzero(prime_sieve(args.euler_cutoff))
    small = primes[primes <= 400]
    res = {"command": "python3 research/erdos/erdos_shift_character_law.py " + " ".join(sys.argv[1:]),
           "status": "HEURISTIC model; COMPUTED tests only; not a proof"}

    # ------------------------------------------------------------------ 1. shift table
    J = {t: Branch(t, jacobi_set(4 * t + 3)) for t in range(T + 1)}
    table = []
    for t in range(1, T + 1):
        m = 4 * t + 3
        rows = []
        for Q in odd_branches(m):
            br = Branch(t, Q)
            ss = singular_series([J[0], br], small)
            rows.append({"Q": list(Q), "jacobi": br.jacobi, "psi(2)": int(br.table[2 % br.qprod]),
                         "locally_dead": ss["zero_at"]})
        table.append({"t": t, "m": m, "factorization": {str(q): e for q, e in sympy.factorint(m).items()},
                      "jacobi_Q": list(J[t].Q), "leading_branches": rows})
    classes: dict[str, list[int]] = {}
    for t in range(0, T + 1):
        classes.setdefault("*".join(map(str, J[t].Q)), []).append(t)
    res["shift_table"] = table
    res["jacobi_character_classes"] = {k: v for k, v in classes.items() if len(v) > 1}

    # ------------------------------------------------------------------ 2. ranks
    dep = []
    for size in (2, 3, 4):
        for S in itertools.combinations(range(1, 21), size - 1):
            S0 = (0,) + S
            r = char_rank([J[t].Q for t in S0])
            if r < len(S0):
                ss = singular_series([J[t] for t in S0], small)
                dep.append({"S0": list(S0), "rank": r, "conductor_ratio": ss["conductor_ratio"],
                            "2^(|S0|-rank)": 2 ** (len(S0) - r)})
    res["dependent_sets_t_le_20"] = dep[:60]
    res["dependent_sets_count"] = len(dep)

    # ------------------------------------------------------------------ 3. local-zero search
    zs = {"sets_tested": 0, "branch_choices_tested": 0, "jacobi_branch_zero": [], "zero_branch_examples": [],
          "sets_with_all_leading_branches_zero": []}
    Z = args.zero_search_max
    for size in (1, 2, 3):
        for S in itertools.combinations(range(1, Z + 1), size):
            zs["sets_tested"] += 1
            choices = [odd_branches(4 * t + 3) for t in S]
            alive = 0
            for ch in itertools.product(*choices):
                brs = [J[0]] + [Branch(t, Q) for t, Q in zip(S, ch)]
                zs["branch_choices_tested"] += 1
                ss = singular_series(brs, small)
                isj = all(b.jacobi for b in brs[1:])
                if ss["zero_at"] is None:
                    alive += 1
                else:
                    if isj:
                        zs["jacobi_branch_zero"].append({"S": list(S), "zero_at": ss["zero_at"]})
                    if len(zs["zero_branch_examples"]) < 25:
                        zs["zero_branch_examples"].append({"S": list(S), "Q": [list(q) for q in ch], "zero_at": ss["zero_at"]})
            if alive == 0:
                zs["sets_with_all_leading_branches_zero"].append(list(S))
    res["local_zero_search"] = zs
    print("zero search:", zs["sets_tested"], "sets,", zs["branch_choices_tested"], "branch choices; Jacobi zeros:",
          len(zs["jacobi_branch_zero"]), "; sets with every leading branch zero:", len(zs["sets_with_all_leading_branches_zero"]), flush=True)

    # ------------------------------------------------------------------ 4. next-shift ranking vs data
    pair = json.load(open(args.pair_data))
    surv = pair["survivors"]
    P = args.limit
    A = (P + 3) // 4
    spf = spf_sieve(A + T + 2)
    pj = [s["p"] for s in surv if s["shift5_failure_type"] == "jacobi-forced"]
    pall = [s["p"] for s in surv]
    aa = np.arange(2, A + 1, dtype=float)
    inv_log_p = 1.0 / np.log(4 * aa - 3)
    sd_cache: dict[tuple, dict] = {}

    def sd(br):
        key = (br.t, br.Q)
        if key not in sd_cache:
            sd_cache[key] = sd_constants(br, primes)
        return sd_cache[key]

    def density(br, y):
        c = sd(br)
        L = np.log(np.maximum(y, 3.0))
        F = c["lambda0_c"] + c["lambda1"] / L
        return L ** -0.5 * F - 0.5 * L ** -1.5 * F - c["lambda1"] * L ** -2.5

    base_brs = [J[0], J[1], J[5]]
    base_prod = inv_log_p * np.prod([density(b, aa + b.t) for b in base_brs], axis=0)
    ss_pair = singular_series(base_brs, primes)["singular_series"]
    pred_pair = ss_pair * float(base_prod.sum())
    C_pair = ss_pair * math.prod(sd(b)["lambda0_c"] for b in base_brs)
    L_X = math.log(P)
    rank_rows = []
    for t in range(2, T + 1):
        if t in (1, 5):
            continue
        brs_t = [Branch(t, Q) for Q in odd_branches(4 * t + 3)]
        pred, Cnum = 0.0, 0.0
        live = []
        for br in brs_t:
            ss = singular_series(base_brs + [br], primes)
            if ss["zero_at"]:
                continue
            live.append(br)
            pred += ss["singular_series"] * float((base_prod * density(br, aa + t)).sum())
            Cnum += ss["singular_series"] * math.prod(sd(b)["lambda0_c"] for b in base_brs) * sd(br)["lambda0_c"]
        kappa = Cnum / C_pair                                    # C_{1,5,t} / C_{1,5}
        # observed: leading-branch membership of x_t among the Jacobi-branch pair survivors
        obs_lead = 0
        obs_jac = 0
        for p in pj:
            fac = factor((p + 3) // 4 + t, spf)
            if any(in_branch(fac, br) for br in live):
                obs_lead += 1
            if in_branch(fac, J[t]):
                obs_jac += 1
        # exact empirical: shift t fails (Bradford criterion) among all saved pair failures
        fails = 0
        for p in pall:
            x = (p + 3) // 4 + t
            if shift_solution(p, t, factor(x, spf)) is None:
                fails += 1
        rank_rows.append({"t": t, "m": 4 * t + 3, "live_leading_branches": [list(b.Q) for b in live],
                          "kappa=C_{1,5,t}/C_{1,5}": round(kappa, 5),
                          "predicted_conditional_rate_asymptotic_at_X": round(kappa / math.sqrt(L_X), 5),
                          "predicted_leading_count": round(pred, 1), "observed_leading_count": obs_lead,
                          "observed_jacobi_count": obs_jac,
                          "obs/pred_leading": round(obs_lead / pred, 4) if pred else None,
                          "exact_failure_count_among_pair": fails,
                          "exact_conditional_failure_rate": round(fails / len(pall), 5)})
        print(t, rank_rows[-1]["kappa=C_{1,5,t}/C_{1,5}"], obs_lead, round(pred, 1), fails, flush=True)

    def ranks(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        r = [0] * len(vals)
        for k, i in enumerate(order):
            r[i] = k
        return r
    kap = [r["kappa=C_{1,5,t}/C_{1,5}"] for r in rank_rows]
    exa = [r["exact_conditional_failure_rate"] for r in rank_rows]
    lead = [r["observed_leading_count"] for r in rank_rows]
    def spearman(x, y):
        rx, ry = ranks(x), ranks(y)
        n = len(x)
        return 1 - 6 * sum((a - b) ** 2 for a, b in zip(rx, ry)) / (n * (n * n - 1))
    res["next_shift_ranking_relative_to_{1,5}"] = {
        "pair_jacobi_survivors": len(pj), "pair_all_survivors": len(pall),
        "pair_predicted_leading_count_SD2": round(pred_pair, 1),
        "rows": rank_rows,
        "spearman(kappa, exact_rate)": round(spearman(kap, exa), 4),
        "spearman(kappa, observed_leading)": round(spearman(kap, lead), 4),
        "best_by_kappa": sorted(rank_rows, key=lambda r: r["kappa=C_{1,5,t}/C_{1,5}"])[:8],
        "best_by_exact_rate": sorted(rank_rows, key=lambda r: r["exact_conditional_failure_rate"])[:8]}
    res["runtime_seconds"] = round(time.time() - t0, 1)
    res.update(python=platform.python_version(), numpy=np.__version__, sympy=sympy.__version__,
               platform=platform.platform(), randomness="none")
    with open(args.out, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", args.out, "in", res["runtime_seconds"], "s")


if __name__ == "__main__":
    main()
