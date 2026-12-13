#!/usr/bin/env python3
"""Independent check of Theorem 6 (joint failures of several shifts) in
research/erdos_straus.md, section "A general law for several shifts".

Written from scratch for the review of 2026-12-13.  Standalone: it imports
nothing from the repository (not even the reviewer's earlier scripts) and does
not use SymPy.  Primality and factorisation come from NumPy sieves.  The only
repository file it touches is the *data* file data/erdos_joint_failures_1e8.json,
which it reads (as JSON, never as code) in order to compare counts.

Parts
-----
A. Static number theory used by the proof.
   * the list of tame shifts (s = 3, or m_s = 4s+3 a safe prime);
   * for every s <= 300, the Jacobi symbol mod m_s is a nonprincipal real
     character: it is -1 on exactly half of the reduced classes mod m_s;
   * for safe m_s, the classes != +-1 are a fraction 1 - 2/(m_s - 1);
   * for each tested S and every prime L < l < 10^5 (L = 4 max m_s): the
     residues 0, -3, -m_s (s in S) are pairwise distinct mod l, and
     2 + |S| < l/2;
   * empirical mean of |Omega_tau(l)| over primes L < l < 10^7 for every
     assignment tau of a tested tame S, against the formula for kappa_tau;
   * s = 0: the residues -3 and -m_0 coincide, and R(X)/(X/(log X)^2) grows,
     so part (a) must assume s >= 1;
   * L_S <= N_S needs m_s < p: the example S = {18}, p = 73.

B. Counts.  For every residual prime p < LIMIT and s in {1,2,3,5,11}:
   * FAIL_s: decided by enumerating every divisor d of D^2 (D = p x_s) and
     testing D + d = 0 and D + D^2/d = 0 (mod m_s); every solution found is
     verified with Fraction.  No Lemma 0/1 is used.
   * LEM2_s: every prime factor q of x_s has Jacobi symbol (q/m_s) = +1.
   N_S and L_S are counted at 10^5, 10^6, 10^7, 10^8 (those <= LIMIT) for the
   ten sets of the note and compared exactly with the repository's JSON.
   Normalised ratios, fitted exponents 10^6 -> 10^8, and the share/product
   correlation ratios are recomputed.

C. Mechanism of the proof of 6(b), on actual data (p < MECH_LIMIT):
   * dichotomy: for every tame s in {1,2,3,5,11,14,20,26} with m_s < p and
     every failing shift, (A) or (B) holds;
   * for every p counted in N_S (S one of the ten sets), with tau chosen as
     (A) when (A) holds and (B) otherwise: p avoids Omega_tau(l) for every
     prime L < l <= min(p-1, ELL_MAX) except l in E_s (s in B_tau); each
     |E_s| < r_s; the E_s are pairwise disjoint.
"""
import argparse
import json
import math
import os
import sys
import time
from fractions import Fraction
from itertools import product

import numpy as np

SETS = [(1,), (2,), (3,), (5,), (1, 2), (1, 3), (2, 3), (1, 2, 3), (1, 2, 3, 5), (1, 2, 3, 5, 11)]
SHIFTS = (1, 2, 3, 5, 11)
# Part (a) holds for every S of shifts s >= 1, tame or not: L_S needs no direct search.
LSETS_NONTAME = [(4,), (6,), (7,), (10,), (1, 4, 7), (4, 6, 7, 10)]
LSHIFTS = sorted({s for S in LSETS_NONTAME for s in S})


# ---------------------------------------------------------------- sieves ----
def prime_table(n):
    is_p = np.ones(n + 1, dtype=bool)
    is_p[:2] = False
    for i in range(2, math.isqrt(n) + 1):
        if is_p[i]:
            is_p[i * i :: i] = False
    return is_p


def spf_table(n):
    spf = np.zeros(n + 1, dtype=np.int32)
    for i in range(2, math.isqrt(n) + 1):
        if spf[i] == 0:
            seg = spf[i * i :: i]
            seg[seg == 0] = i
    idx = np.nonzero(spf == 0)[0]
    spf[idx] = idx.astype(np.int32)
    return spf


def factor(n, spf):
    out = {}
    while n > 1:
        q = int(spf[n])
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        out[q] = e
    return out


def divisors_from(fac):
    divs = [1]
    for q, e in fac.items():
        divs = [d * q ** k for k in range(e + 1) for d in divs]
    return divs


def is_prime_small(n):
    return n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))


def jacobi(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


# ------------------------------------------------------- direct decision ----
def verify(p, x, y, z):
    if not (x < y < z and Fraction(4, p) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)):
        raise AssertionError(f"bad representation p={p}: {x},{y},{z}")


def direct_fails(p, s, fac_x):
    """True iff no divisor d < D^2/d of D^2 has D+d = D+D^2/d = 0 (mod m)."""
    x = (p + 3) // 4 + s
    m = 4 * s + 3
    D = p * x
    N2 = D * D
    fac2 = {q: 2 * e for q, e in fac_x.items()}
    fac2[p] = fac2.get(p, 0) + 2
    for d in divisors_from(fac2):
        if (D + d) % m:
            continue
        e = N2 // d
        if d >= e or (D + e) % m:
            continue
        verify(p, x, (D + d) // m, (D + e) // m)
        return False
    return True


def tame(s):
    m = 4 * s + 3
    return s == 3 or (is_prime_small(m) and is_prime_small((m - 1) // 2))


def omega_m(fx, m):
    return sum(e for q, e in fx.items() if q % m not in (1, m - 1))


def label(S):
    return "{" + ",".join(map(str, S)) + "}"


# ------------------------------------------------------------------- main ---
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10**8)
    ap.add_argument("--mech-limit", type=int, default=10**7)
    ap.add_argument("--ell-max", type=int, default=1000)
    ap.add_argument("--repo-json", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                         "..", "data", "erdos_joint_failures_1e8.json"))
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    L = args.limit
    t0 = time.time()
    out = {}

    # ------------------------------------------------------------- A ----
    tame_list = [s for s in range(0, 60) if tame(s)]
    out["tame_shifts_below_60"] = tame_list
    half_bad = []
    for s in range(1, 301):
        m = 4 * s + 3
        units = [k for k in range(1, m) if math.gcd(k, m) == 1]
        neg = sum(1 for k in units if jacobi(k, m) == -1)
        if 2 * neg != len(units):
            half_bad.append(s)
    out["jacobi_half_classes_failures_s_le_300"] = half_bad
    is_p_small = prime_table(10**7)
    small_primes = np.nonzero(is_p_small)[0].tolist()
    distinct_bad, half_ell_bad = [], []
    kappa_check = {}
    for S in SETS:
        mmax = max(4 * s + 3 for s in S)
        Lc = 4 * mmax
        for l in small_primes:
            if l <= Lc:
                continue
            if l > 10**5:
                break
            res = [0, (-3) % l] + [(-(4 * s + 3)) % l for s in S]
            if len(set(res)) != len(res):
                distinct_bad.append((label(S), l))
            if not 2 + len(S) < l / 2:
                half_ell_bad.append((label(S), l))
        # kappa_tau: every assignment (s = 3 forced to A; B only for safe m_s).
        # Character values depend only on l mod m, so use lookup tables.
        choices = [("A",) if s == 3 else ("A", "B") for s in S]
        ells = np.array([l for l in small_primes if l > Lc], dtype=np.int64)
        base = 1 + (ells % 3 == 2).astype(np.int64)
        colA, colB = {}, {}
        for s in S:
            m = 4 * s + 3
            tabA = np.array([jacobi(r, m) == -1 for r in range(m)], dtype=np.int64)
            tabB = np.array([math.gcd(r, m) == 1 and r not in (1, m - 1) for r in range(m)], dtype=np.int64)
            colA[s] = tabA[ells % m]
            colB[s] = tabB[ells % m]
        for tau in product(*choices):
            B = [s for s, c in zip(S, tau) if c == "B"]
            kappa = 1.5 + sum(0.5 for s, c in zip(S, tau) if c == "A") + \
                sum(1 - 2 / (4 * s + 3 - 1) for s in B)
            tot = base.copy()
            for s, c in zip(S, tau):
                tot += colA[s] if c == "A" else colB[s]
            kappa_check[label(S) + " tau=" + "".join(tau)] = dict(
                kappa_formula=round(kappa, 5), empirical_mean=round(float(tot.mean()), 5),
                extra_over_A=round(kappa - (1.5 + len(S) / 2), 5))
    out["distinctness_failures"] = distinct_bad
    out["two_plus_S_lt_half_ell_failures"] = half_ell_bad
    out["kappa_tau_check_primes_L_to_1e7"] = kappa_check
    # 32/11 specialisation (shift 1 type A, shift 5 type B, m = 23)
    out["kappa_{1A,5B}"] = str(Fraction(1) + Fraction(1, 2) + Fraction(1, 2) + Fraction(1) - Fraction(2, 22))
    out["kappa_generic_lower_{1A,5B}"] = str(Fraction(3, 2) + Fraction(2, 2) + Fraction(1, 6))
    # s = 0: residues -3 and -m_0 coincide
    out["s0_residue_collision"] = (-3) == -(4 * 0 + 3)

    # ------------------------------------------------------------- B ----
    is_p = prime_table(L)
    spf = spf_table(L // 4 + 4 * 30 + 16)
    t_sieve = time.time() - t0
    marks = [X for X in (10**5, 10**6, 10**7, 10**8, 10**9) if X <= L]
    cum_R = 0
    cnt = {label(S): dict(N=0, L=0) for S in SETS}
    cntL = {label(S): 0 for S in LSETS_NONTAME}
    single = {s: 0 for s in SHIFTS}
    rows = []
    lem2_implies_fail_viol = []
    # mechanism bookkeeping
    mech = dict(dichotomy_checked=0, dichotomy_viol=[], avoid_checked=0, avoid_viol=[],
                E_size_viol=[], E_overlap_viol=[], max_E_size={}, B_used={})
    mech_shifts = (1, 2, 3, 5, 11, 14, 20, 26)
    mech_ells = [l for l in small_primes if l <= args.ell_max]
    # s = 0 illustration and L_S <= N_S example
    s18 = None
    ps = np.nonzero(is_p)[0]
    ps = ps[(ps % 24) == 1].tolist()
    mi = 0
    for p in ps:
        while mi < len(marks) and p >= marks[mi]:
            rows.append(dict(X=marks[mi], residual=cum_R,
                             **{k: dict(v) for k, v in cnt.items()},
                             single_fail={str(s): single[s] for s in SHIFTS},
                             L_nontame=dict(cntL)))
            mi += 1
        a = (p + 3) // 4
        if any(q % 3 != 1 for q in factor(a, spf)):
            continue
        cum_R += 1
        if s18 is None:                   # first residual prime: p = 73
            x18 = a + 18
            f18 = factor(x18, spf)
            s18 = dict(p=p, m=75, x=x18, x_factors=f18,
                       all_jacobi_plus=all(jacobi(q, 75) == 1 for q in f18),
                       m_lt_p=75 < p)
        fx = {s: factor(a + s, spf) for s in SHIFTS}
        fail = {s: direct_fails(p, s, fx[s]) for s in SHIFTS}
        lem2 = {s: all(jacobi(q, 4 * s + 3) == 1 for q in fx[s]) for s in SHIFTS}
        for s in SHIFTS:
            single[s] += fail[s]
            if lem2[s] and not fail[s]:
                lem2_implies_fail_viol.append((p, s))
        for S in SETS:
            if all(fail[s] for s in S):
                cnt[label(S)]["N"] += 1
            if all(lem2[s] for s in S):
                cnt[label(S)]["L"] += 1
        lemx = {}
        for t in LSHIFTS:
            lemx[t] = all(jacobi(q, 4 * t + 3) == 1 for q in factor(a + t, spf))
        for S in LSETS_NONTAME:
            if all(lemx[t] for t in S):
                cntL[label(S)] += 1
        # ---------------------------------------------------- C ----
        if p < args.mech_limit:
            fxm = dict(fx)
            failm = dict(fail)
            for s in mech_shifts:
                m = 4 * s + 3
                if m >= p:
                    continue
                if s not in fxm:
                    fxm[s] = factor(a + s, spf)
                    failm[s] = direct_fails(p, s, fxm[s])
                if failm[s]:
                    mech["dichotomy_checked"] += 1
                    A_ok = all(jacobi(q, m) == 1 for q in fxm[s])
                    B_ok = s != 3 and omega_m(fxm[s], m) < (m - 1) // 2
                    if not (A_ok or B_ok):
                        mech["dichotomy_viol"].append((p, s))
            for S in SETS:
                if not all(fail[s] for s in S):
                    continue
                Lc = 4 * max(4 * s + 3 for s in S)
                tau = {}
                for s in S:
                    m = 4 * s + 3
                    tau[s] = "A" if all(jacobi(q, m) == 1 for q in fx[s]) else "B"
                Bs = [s for s in S if tau[s] == "B"]
                for s in Bs:
                    key = label(S) + f" s={s}"
                    mech["B_used"][key] = mech["B_used"].get(key, 0) + 1
                E = {s: [] for s in Bs}
                for l in mech_ells:
                    if l <= Lc:
                        continue
                    if l >= p:
                        break
                    r = p % l
                    forb = {0: "prime"}
                    if l % 3 == 2:
                        forb[(-3) % l] = "residual"
                    for s in S:
                        m = 4 * s + 3
                        if tau[s] == "A" and jacobi(l, m) == -1:
                            forb[(-m) % l] = f"A{s}"
                        if tau[s] == "B" and l % m not in (1, m - 1):
                            forb[(-m) % l] = f"B{s}"
                    mech["avoid_checked"] += 1
                    if r in forb:
                        why = forb[r]
                        if why.startswith("B"):
                            E[int(why[1:])].append(l)
                        else:
                            mech["avoid_viol"].append((p, label(S), l, why))
                for s in Bs:
                    r_s = (4 * s + 3 - 1) // 2
                    k = label(S) + f" s={s}"
                    mech["max_E_size"][k] = max(mech["max_E_size"].get(k, 0), len(E[s]))
                    if len(E[s]) >= r_s:
                        mech["E_size_viol"].append((p, label(S), s, E[s]))
                allE = [l for s in Bs for l in E[s]]
                if len(allE) != len(set(allE)):
                    mech["E_overlap_viol"].append((p, label(S), E))
    while mi < len(marks):
        rows.append(dict(X=marks[mi], residual=cum_R, **{k: dict(v) for k, v in cnt.items()},
                         single_fail={str(s): single[s] for s in SHIFTS}, L_nontame=dict(cntL)))
        mi += 1
    t_count = time.time() - t0 - t_sieve

    # derived quantities
    for row in rows:
        X = row["X"]
        lx = math.log(X)
        R = row["residual"]
        row["R_over_X_div_logX^2 (s=0 illustration)"] = round(R / (X / lx ** 2), 4)
        for S in SETS:
            k = label(S)
            alpha = 1.5 + len(S) / 2
            row[k]["ratio"] = round(row[k]["N"] / (X / lx ** alpha), 4)
            share = row[k]["N"] / R
            prod = 1.0
            for s in S:
                prod *= row["single_fail"][str(s)] / R
            row[k]["share_over_product"] = round(share / prod, 4)
        row["L_nontame_ratio"] = {label(S): round(row["L_nontame"][label(S)] / (X / lx ** (1.5 + len(S) / 2)), 4)
                                  for S in LSETS_NONTAME}
    fitted = {}
    r6 = next((r for r in rows if r["X"] == 10**6), None)
    r8 = next((r for r in rows if r["X"] == 10**8), None)
    if r6 and r8:
        for S in SETS:
            k = label(S)
            fitted[k] = round((math.log(100) - math.log(r8[k]["N"] / r6[k]["N"])) / math.log(8 / 6), 3)

    # compare with the repository's data file
    compare = dict(file=os.path.normpath(args.repo_json), mismatches=[], compared=0)
    try:
        with open(args.repo_json) as fh:
            repo = json.load(fh)
        for rrow in repo["rows"]:
            mine = next((r for r in rows if r["X"] == rrow["X"]), None)
            if mine is None:
                continue
            compare["compared"] += 1
            if mine["residual"] != rrow["residual"]:
                compare["mismatches"].append((rrow["X"], "residual", mine["residual"], rrow["residual"]))
            for S in SETS:
                k = label(S)
                theirs = rrow["sets"][k]
                if mine[k]["N"] != theirs["N_S"]:
                    compare["mismatches"].append((rrow["X"], k, "N", mine[k]["N"], theirs["N_S"]))
                if mine[k]["L"] != theirs["lemma2_only_L_S"]:
                    compare["mismatches"].append((rrow["X"], k, "L", mine[k]["L"], theirs["lemma2_only_L_S"]))
    except FileNotFoundError:
        compare["error"] = "repository JSON not found"

    t_total = time.time() - t0
    out.update(limit=L, mech_limit=args.mech_limit, ell_max=args.ell_max,
               sieve_seconds=round(t_sieve, 1), count_seconds=round(t_count, 1),
               total_seconds=round(t_total, 1), rows=rows, fitted_exponent_1e6_to_1e8=fitted,
               lemma2_implies_failure_violations=lem2_implies_fail_viol,
               L_S_le_N_S_needs_m_lt_p_example=s18, mechanism=mech, comparison_with_repo=compare)
    text = json.dumps(out, indent=1, default=str)
    print(text)
    if args.json:
        with open(args.json, "w") as fh:
            fh.write(text + "\n")
    bad = (half_bad or distinct_bad or half_ell_bad or lem2_implies_fail_viol or compare["mismatches"]
           or mech["dichotomy_viol"] or mech["avoid_viol"] or mech["E_size_viol"] or mech["E_overlap_viol"]
           or tame_list[:11] != [1, 2, 3, 5, 11, 14, 20, 26, 41, 44, 56])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
