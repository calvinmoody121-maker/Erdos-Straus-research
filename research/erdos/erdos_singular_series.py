#!/usr/bin/env python3
"""Singular-series model for simultaneous shift failures among residual primes.

HEURISTIC model, COMPUTED tests. Nothing here proves an asymptotic.

Notation (see erdos_straus.md, "Is the 5/2 exponent sharp?"):
  p = 4a - 3 prime, residual iff every prime factor of a is 1 mod 3 (and a odd).
  shift t >= 1: m_t = 4t + 3, x_t = a + t, so 4 x_t = p + m_t.  t = 0 is residuality itself (m_0 = 3).
  A *leading branch* of shift t is an odd quadratic character psi of (Z/m_t)^*:
      psi(n) = prod_{q in Q} (n/q)  (Legendre), Q a set of primes dividing m_t, psi(-1) = -1.
  Branch condition: every prime factor of x_t lies in ker psi (primes dividing m_t forbidden).
  The Jacobi branch is Q = {primes with odd exponent in m_t}; for prime m_t it is the only one.
  Lemma 2 / Lemma 3: every leading branch forces shift t to fail.

Model: for a branch choice (psi_t)_{t in S0}, S0 = {0} u S,
  #{p <= P} ~ SS * prod_t c_t * sum_{a <= (P+3)/4} 1/log(4a-3) * prod_t (log(a+t))^(-1/2),
  SS = prod over places of (joint local density) / (product of marginal local densities),
  c_t = Selberg-Delange constant of M_psi_t = {n : every prime factor q has psi_t(q) = 1}.
Places: each prime l not dividing any m_t separately; all primes dividing some m_t jointly
(the conditions psi_t(x_t) = 1 couple them), via the expansion 1[psi = 1] = (1 + psi)/2.

Usage:
  python3 research/erdos/erdos_singular_series.py --limit 100000000 \
      --out research/data/erdos_singular_series_1e8.json
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
import sys
import time

import mpmath
import numpy as np
import sympy

EULER_GAMMA = 0.5772156649015329


# ----------------------------------------------------------------------------- primes
def prime_sieve(n: int) -> np.ndarray:
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if s[i]:
            s[i * i :: 2 * i] = False
    return s


def legendre(n: int, q: int) -> int:
    r = pow(n % q, (q - 1) // 2, q)
    return -1 if r == q - 1 else r


def odd_part_primes(m: int) -> list[int]:
    return sorted(sympy.factorint(m))


def jacobi_set(m: int) -> tuple[int, ...]:
    """Primes with odd exponent in m: the Jacobi symbol (./m) = prod over these."""
    return tuple(sorted(q for q, e in sympy.factorint(m).items() if e % 2))


def odd_branches(m: int) -> list[tuple[int, ...]]:
    """All odd quadratic characters of (Z/m)^*, as sets Q of primes dividing m."""
    ps = odd_part_primes(m)
    out = []
    for r in range(1, len(ps) + 1):
        for Q in itertools.combinations(ps, r):
            if math.prod(legendre(-1, q) for q in Q) == -1:
                out.append(Q)
    return out


def psi(n: int, Q: tuple[int, ...]) -> int:
    return math.prod(legendre(n, q) for q in Q)


# ----------------------------------------------------------------------------- class numbers / L(1)
def class_number(D: int) -> int:
    """h(D) for a negative discriminant D, by counting reduced forms."""
    h, a = 0, 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a:
                continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1:
                continue
            if b < 0 and (a == c):
                continue
            h += 1
        a += 1
    return h


def kronecker(D: int, n: int) -> int:
    """chi_D(n) for a discriminant D = 1 mod 4: equals the Jacobi symbol (n/|D|) (0 if gcd > 1)."""
    return int(sympy.jacobi_symbol(n % -D, -D)) if math.gcd(n, D) == 1 else 0


class Branch:
    """One shift t with one odd quadratic character psi_t = prod_{q in Q} (./q) mod m_t."""

    def __init__(self, t: int, Q: tuple[int, ...]):
        self.t, self.m, self.Q = t, 4 * t + 3, Q
        self.qprod = math.prod(Q)
        self.D = -self.qprod                      # psi is odd => qprod = 3 mod 4 => D = -qprod = 1 mod 4
        self.mprimes = odd_part_primes(self.m)
        self.jacobi = Q == jacobi_set(self.m)
        # lookup table of psi on residues mod qprod (psi depends only on n mod qprod)
        self.table = np.array([psi(r, Q) if r % self.qprod else 0 for r in range(self.qprod)], dtype=np.int8)

    def value(self, n: int) -> int:
        """psi_t(n), with primes dividing m_t forbidden (returns -1 for them as 'forbidden')."""
        if self.m % n == 0 and n > 1 and sympy.isprime(n):
            return -1
        return int(self.table[n % self.qprod])

    def forbidden(self, ell: int) -> bool:
        return self.m % ell == 0 or self.table[ell % self.qprod] == -1

    def name(self) -> str:
        return f"t={self.t},m={self.m},psi=({ '*'.join(map(str, self.Q)) })" + (" [Jacobi]" if self.jacobi else "")


def sd_constants(br: Branch, primes: np.ndarray) -> dict:
    """Selberg-Delange: #{n<=y : n in M_psi} = y (log y)^(-1/2) (lam0 + lam1/log y + ...)."""
    D = br.D
    w = 6 if D == -3 else 2
    h = class_number(D)
    L1_prim = 2 * math.pi * h / (w * math.sqrt(-D))
    # psi as a character mod m_t is chi_D times the trivial character on primes of m_t not in Q
    extra = [q for q in br.mprimes if q not in br.Q]
    L1 = L1_prim * math.prod(1 - kronecker(D, q) / q for q in extra)
    # psi(q) = -1 primes (q not dividing m): prod (1 - q^-2)
    pr = primes[primes > 1]
    vals = br.table[pr % br.qprod]
    inert = pr[(vals == -1) & (br.m % pr != 0)]
    inert = inert[br.m % inert != 0]
    log_prod_inert = float(np.sum(np.log1p(-1.0 / inert.astype(float) ** 2)))
    G1_sq = L1 * math.exp(log_prod_inert) * math.prod(1 - 1 / q for q in br.mprimes)
    G1 = math.sqrt(G1_sq)
    lam0 = G1 / math.sqrt(math.pi)
    # (log G)'(1) = 1/2 [ L'/L(1, psi mod m) + sum_inert 2 log q/(q^2-1) + sum_{q | m} log q/(q-1) ]
    # L(s, chi_D) = q^-s sum_a chi(a) zeta(s, a/q); expand zeta(s, x) = 1/(s-1) + gamma_0(x) - gamma_1(x)(s-1) + ...
    # with generalized Stieltjes constants (the pole cancels since sum chi = 0).
    q = -D
    chi = [kronecker(D, n) for n in range(q)]
    F1 = sum(chi[r] * mpmath.stieltjes(0, mpmath.mpf(r) / q) for r in range(1, q) if chi[r])
    Fp = -sum(chi[r] * mpmath.stieltjes(1, mpmath.mpf(r) / q) for r in range(1, q) if chi[r])
    L0 = F1 / q
    Lp = -math.log(q) * F1 / q + Fp / q
    llp = float(Lp / L0)
    llp += sum(kronecker(D, q) * math.log(q) / q / (1 - kronecker(D, q) / q) for q in extra)
    s_inert = float(np.sum(2 * np.log(inert) / (inert.astype(float) ** 2 - 1)))
    s_m = sum(math.log(q) / (q - 1) for q in br.mprimes)
    dlogG = 0.5 * (llp + s_inert + s_m)
    gamma1 = 0.5 * EULER_GAMMA - 1.0
    lam1 = G1 * (dlogG + gamma1) / (-2 * math.sqrt(math.pi))     # Gamma(-1/2) = -2 sqrt(pi)
    return {"D": D, "class_number": h, "L1": L1, "lambda0_c": lam0, "lambda1": lam1, "check_L1_numeric": float(L0) * (math.prod(1 - kronecker(D, q) / q for q in extra))}


# ----------------------------------------------------------------------------- singular series
def local_noncond(ell: int, branches: list[Branch]) -> tuple[float, float, int]:
    """Joint density, product of marginals, and number of excluded classes at a prime ell dividing no m_t."""
    excl = set()
    if ell != 2:
        excl.add((3 * pow(4, -1, ell)) % ell)                # ell | 4a - 3
    nforb = 0
    for br in branches:
        if br.forbidden(ell):
            nforb += 1
            excl.add((-br.t) % ell)                          # ell | a + t
    joint = (ell - len(excl)) / ell
    marg = (1 / 2 if ell == 2 else 1 - 1 / ell) * (1 - 1 / ell) ** nforb
    return joint, marg, len(excl)


def cond_block(cond_primes: list[int], branches: list[Branch]) -> tuple[float, float, dict]:
    """Joint density / marginals over all primes dividing some m_t, coupled through psi_t(x_t) = 1."""
    k = len(branches)
    # per prime: list of residues r (a mod ell) that pass the support/prime conditions, and psi components
    loc = {}
    for ell in cond_primes:
        adm = []
        for r in range(ell):
            if (4 * r - 3) % ell == 0:
                continue
            ok = True
            for br in branches:
                if br.forbidden(ell) and (r + br.t) % ell == 0:
                    ok = False
                    break
            if ok:
                adm.append(r)
        # component of psi_t at ell (only if ell in Q_t): Legendre((r + t)/ell)
        comps = []
        for r in adm:
            comps.append([legendre(r + br.t, ell) if ell in br.Q else 1 for br in branches])
        loc[ell] = (adm, np.array(comps, dtype=np.int64).reshape(len(adm), k))
    total = 0.0
    for U in range(1 << k):
        mask = np.array([(U >> i) & 1 for i in range(k)], dtype=bool)
        prod = 1.0
        for ell in cond_primes:
            adm, comps = loc[ell]
            if not adm:
                prod = 0.0
                break
            vals = np.prod(np.where(mask, comps, 1), axis=1) if k else np.ones(len(adm))
            prod *= vals.sum() / ell
        total += prod
    joint = total / (1 << k)
    marg = 1.0
    for ell in cond_primes:
        marg *= 1 - 1 / ell
        for br in branches:
            if br.forbidden(ell):
                marg *= 1 - 1 / ell
    marg *= 0.5 ** k
    detail = {str(ell): {"admissible_residues_a": len(loc[ell][0])} for ell in cond_primes}
    return joint, marg, detail


def singular_series(branches: list[Branch], primes: np.ndarray) -> dict:
    cond_primes = sorted({q for br in branches for q in br.mprimes})
    joint_c, marg_c, detail = cond_block(cond_primes, branches)
    ratio_cond = joint_c / marg_c
    maxt = max(br.t for br in branches)
    log_rest = 0.0
    min_local = (ratio_cond, "conductor block")
    small_factors = {}
    zero_at = None
    if joint_c == 0:
        zero_at = "conductor block " + str(cond_primes)
    # explicit small primes
    pr_small = [int(q) for q in primes[primes <= max(200, 2 * maxt + 50)] if q not in cond_primes]
    for ell in pr_small:
        j, m, e = local_noncond(ell, branches)
        if j == 0 and zero_at is None:
            zero_at = f"prime {ell}"
        small_factors[str(ell)] = round(j / m, 10)
        if j > 0:
            log_rest += math.log(j / m)
        if j / m < min_local[0]:
            min_local = (j / m, f"prime {ell}")
    # vectorised tail: roots distinct, a = 1 + #forbidden
    big = primes[primes > max(200, 2 * maxt + 50)].astype(np.int64)
    big = big[np.all([big % q != 0 for q in cond_primes] or [np.ones(len(big), bool)], axis=0)]
    a = np.ones(len(big))
    for br in branches:
        forb = br.table[big % br.qprod] == -1
        a += forb
    bf = big.astype(float)
    tail_terms = np.log1p(-a / bf) - a * np.log1p(-1 / bf)
    log_rest += float(tail_terms.sum())
    pmax = float(primes[-1])
    kmax = len(branches) + 1
    tail_bound = kmax * (kmax - 1) / 2 * 1.3 / (pmax * math.log(pmax))     # sum_{l > pmax} C(a,2)/l^2, generous
    SS = 0.0 if zero_at else ratio_cond * math.exp(log_rest)
    return {"singular_series": SS, "conductor_primes": cond_primes, "conductor_ratio": ratio_cond,
            "conductor_joint": joint_c, "zero_at": zero_at, "min_local_factor": min_local,
            "small_prime_factors": small_factors, "euler_product_cutoff": int(pmax),
            "relative_truncation_error_bound": tail_bound, "conductor_detail": detail}


def truncations(branches, primes, cutoffs):
    out = {}
    for c in cutoffs:
        out[str(c)] = singular_series(branches, primes[primes <= c])["singular_series"]
    return out


# ----------------------------------------------------------------------------- data
def support_array(br: Branch, N: int, primes: np.ndarray) -> np.ndarray:
    ok = np.ones(N + 1, dtype=bool)
    ok[0] = False
    pr = primes[primes <= N]
    forb = pr[(br.table[pr % br.qprod] == -1) | (br.m % pr == 0)]
    for q in forb.tolist():
        ok[q::q] = False
    return ok


def char_rank(Qs: list[tuple[int, ...]]) -> int:
    """F2-rank of the characters prod_{q in Q} (./q) (vectors indexed by primes)."""
    allp = sorted({q for Q in Qs for q in Q})
    rows = [sum(1 << allp.index(q) for q in Q) for Q in Qs]
    rank = 0
    rows = [r for r in rows]
    for bit in range(len(allp)):
        piv = next((i for i in range(rank, len(rows)) if rows[i] >> bit & 1), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] >> bit & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10 ** 8)
    ap.add_argument("--euler-cutoff", type=int, default=10 ** 7)
    ap.add_argument("--out", default="research/data/erdos_singular_series_1e8.json")
    args = ap.parse_args()
    t0 = time.time()
    P = args.limit
    sieve = prime_sieve(max(P, args.euler_cutoff) + 10)
    primes_all = np.flatnonzero(sieve)
    primes_e = primes_all[primes_all <= args.euler_cutoff]
    res = {"command": "python3 research/erdos/erdos_singular_series.py " + " ".join(sys.argv[1:]),
           "status": "HEURISTIC model; COMPUTED tests only; nothing here is a proof"}

    # ---------------- constants per (t, Jacobi psi)
    shifts = [0, 1, 2, 3, 5, 7, 11]
    B = {t: Branch(t, jacobi_set(4 * t + 3)) for t in shifts}
    consts = {t: sd_constants(B[t], primes_e) for t in shifts}
    res["selberg_delange"] = {str(t): consts[t] for t in shifts}

    # ---------------- data: M arrays up to A + 7
    A = (P + 3) // 4
    N = A + max(shifts) + 1
    M = {t: support_array(B[t], N, primes_all) for t in shifts}
    a = np.arange(N + 1)
    pr_ok = np.zeros(N + 1, dtype=bool)
    idx = a[1 : A + 1]
    pv = 4 * idx - 3
    pr_ok[1 : A + 1] = sieve[pv]
    def shifted(t):
        out = np.zeros(N + 1, dtype=bool)
        out[: N + 1 - t] = M[t][t:]
        return out
    base = pr_ok & M[0]
    base[:2] = False                                   # a = 1 gives p = 1
    sets = {"{}": [0], "{1}": [0, 1], "{5}": [0, 5], "{7}": [0, 7], "{1,5}": [0, 1, 5], "{1,5,7}": [0, 1, 5, 7]}
    # Out-of-sample sets: the ten sets of the Theorem 6 table (fixed before this model existed). Their
    # Jacobi-branch counts are the L_S column of data/erdos_joint_failures_1e8.json, checked below.
    for S in ([2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3], [1, 2, 3, 5], [1, 2, 3, 5, 11]):
        sets["{" + ",".join(map(str, S)) + "}"] = [0] + S
    grid = [10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8]
    grid = [g for g in grid if g <= P]
    gidx = [(g + 3) // 4 for g in grid]

    # empirical marginal densities of M_t (window average), used for one prediction variant
    cumM = {t: np.concatenate([[0], np.cumsum(M[t], dtype=np.int32)]) for t in shifts}

    def emp_density(t, y):
        h = np.maximum(200, y // 40)
        lo = np.clip(y - h, 0, N); hi = np.clip(y + h, 0, N)
        return (cumM[t][hi + 1] - cumM[t][lo]) / (hi - lo + 1)

    def sd_density(t, y):
        L = np.log(np.maximum(y, 3.0))
        l0, l1 = consts[t]["lambda0_c"], consts[t]["lambda1"]
        F = l0 + l1 / L
        return L ** -0.5 * F - 0.5 * L ** -1.5 * F - l1 * L ** -2.5

    CH = 1_000_000
    out_sets = {}
    for name, S0 in sets.items():
        brs = [B[t] for t in S0]
        ss = singular_series(brs, primes_e)
        SSv = ss["singular_series"]
        cprod = math.prod(consts[t]["lambda0_c"] for t in S0)
        alpha = 1 + len(S0) / 2
        ind = base.copy()
        for t in S0[1:]:
            ind[: N + 1 - t] &= M[t][t:]
            ind[N + 1 - t :] = False
        # predictions: running sums over a = 2..A, streamed in chunks (sum over a <= g_idx)
        preds = {g: [0.0, 0.0, 0.0] for g in grid}
        run = np.zeros(3)
        for lo_a in range(2, A + 1, CH):
            hi_a = min(A, lo_a + CH - 1)
            ai = np.arange(lo_a, hi_a + 1)
            aa = ai.astype(float)
            ilp = 1.0 / np.log(4 * aa - 3)
            f1 = ilp * np.prod([np.log(aa + t) ** -0.5 for t in S0], axis=0) * cprod
            f2 = ilp * np.prod([sd_density(t, aa + t) for t in S0], axis=0)
            f3 = ilp * np.prod([emp_density(t, ai + t) for t in S0], axis=0)
            cs = [np.cumsum(f) for f in (f1, f2, f3)]
            for g, gi in zip(grid, gidx):
                if lo_a <= gi <= hi_a:
                    preds[g] = [(run[j] + cs[j][gi - lo_a]) * SSv for j in range(3)]
            run += [c[-1] for c in cs]
        C_asym = SSv * cprod / 4
        rows = []
        for g, gi in zip(grid, gidx):
            n_obs = int(np.count_nonzero(ind[: gi + 1]))
            p1, p2, p3 = preds[g]
            rows.append({"X": g, "observed": n_obs,
                         "pred_first_order_integral": round(p1, 1),
                         "pred_selberg_delange_2term": round(p2, 1),
                         "pred_empirical_marginals": round(p3, 1),
                         "pred_pure_asymptotic": round(C_asym * g / math.log(g) ** alpha, 1),
                         "ratio_obs_to_SD2": round(n_obs / p2, 4),
                         "ratio_obs_to_empirical_marginals": round(n_obs / p3, 4),
                         "R(X)=N*(logX)^alpha/X": round(n_obs * math.log(g) ** alpha / g, 5)})
        out_sets[name] = {"shifts_with_residual_t0": S0, "alpha": alpha,
                          "characters": [B[t].name() for t in S0],
                          "character_rank": char_rank([B[t].Q for t in S0]),
                          "singular_series": ss, "prod_c_t": cprod,
                          "asymptotic_constant_C_S (N ~ C_S X/(log X)^alpha)": C_asym,
                          "truncations": truncations(brs, primes_e, [10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7]),
                          "rows": rows}
        print(name, "SS=%.6f" % ss["singular_series"], "C=%.5f" % C_asym,
              [(r["X"], r["observed"], r["ratio_obs_to_SD2"], r["ratio_obs_to_empirical_marginals"]) for r in rows], flush=True)
    res["jacobi_branch_sets"] = out_sets

    # ---------------- cross-check against the L_S counts of the joint-failure scan, and correlation ratios
    # Model correlation ratio for S: (pred_S / pred_{}) / prod_{s in S} (pred_{s} / pred_{}), first-order
    # predictions at the same X; observed: the same with Jacobi-branch counts (= L_S).
    jf_path = "research/data/erdos_joint_failures_1e8.json"
    cross = {"source": jf_path, "matches": [], "mismatches": []}
    try:
        jf = {r["X"]: r for r in json.load(open(jf_path))["rows"]}
    except OSError:
        jf = {}
    for name, v in out_sets.items():
        for r in v["rows"]:
            if r["X"] in jf and name in jf[r["X"]]["sets"]:
                ref = jf[r["X"]]["sets"][name]["lemma2_only_L_S"]
                (cross["matches"] if ref == r["observed"] else cross["mismatches"]).append([name, r["X"], r["observed"], ref])
    cross["n_matches"], cross["n_mismatches"] = len(cross["matches"]), len(cross["mismatches"])
    del cross["matches"]
    res["cross_check_L_S"] = cross
    corr = {}
    for name, v in out_sets.items():
        S = v["shifts_with_residual_t0"][1:]
        if len(S) < 2 or any("{%d}" % s not in out_sets for s in S):
            continue
        rows = []
        for i, r in enumerate(v["rows"]):
            r0 = out_sets["{}"]["rows"][i]
            singles = [out_sets["{%d}" % s]["rows"][i] for s in S]
            obs = (r["observed"] / r0["observed"]) / math.prod(x["observed"] / r0["observed"] for x in singles)
            mod = (r["pred_first_order_integral"] / r0["pred_first_order_integral"]) / math.prod(
                x["pred_first_order_integral"] / r0["pred_first_order_integral"] for x in singles)
            rows.append({"X": r["X"], "observed_ratio": round(obs, 4), "model_ratio": round(mod, 4)})
        corr[name] = rows
    res["correlation_ratios_jacobi_branch"] = corr

    # ---------------- residue-class test for missing global constraints
    # The model predicts p uniform over the admissible residues mod ell (up to O(1/log X) secondary-term biases
    # in the M-sets). A hidden global constraint would show as an empty or strongly depleted admissible class.
    # Control: the same statistic for residual primes alone (S empty), where no extra constraint is in question.
    def residue_test(ind_arr, brs, X=P):
        pvals = 4 * np.flatnonzero(ind_arr) - 3
        kappa = 1 + len(brs) / 2
        inv_log_y = mean_inverse_log_y(X, kappa)
        out = {}
        for ell in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
            obs = np.bincount(pvals % ell, minlength=ell)
            w = np.zeros(ell)
            for r in range(1, ell):               # r = p mod ell
                ok = True
                for br in brs:
                    if ell in br.Q and legendre(r, ell) != 1:
                        ok = False
                    if br.forbidden(ell) and ell not in br.mprimes and (r + br.m) % ell == 0:
                        ok = False
                w[r] = ok
            exp = w / w.sum() * obs.sum()
            mask = exp > 0
            chi2 = float(((obs[mask] - exp[mask]) ** 2 / exp[mask]).sum())
            dev = (obs[mask] - exp[mask]) / exp[mask]
            # Second-order check. A number in a multiplicative set of dimension 1/2 is divisible by an allowed
            # prime ell with relative excess delta = (1/2) log(ell) / log Y over the leading share 1/ell
            # (Selberg-Delange second term, Y = size of the number). So the classes p = -m_t (mod ell) with ell
            # allowed in x_t should be inflated by (1 + ell/(ell-1) delta) per such t, and the remaining
            # ("plain") admissible classes should be uniform. 1/log Y is averaged over the count density.
            div = {}
            for br in brs:
                r = (-br.m) % ell
                if br.m % ell and not br.forbidden(ell) and w[r]:
                    div.setdefault(r, []).append(br.t)
            plain = [r for r in np.flatnonzero(w).tolist() if r not in div]
            delta = 0.5 * math.log(ell) * inv_log_y
            def plain_stats(o):
                mean = o[plain].mean()
                return mean, float(((o[plain] - mean) ** 2 / mean).sum())
            mean, pchi2 = plain_stats(obs)
            halves = [np.bincount(pvals[pvals <= X // 2] % ell, minlength=ell),
                      np.bincount(pvals[pvals > X // 2] % ell, minlength=ell)]
            dclasses = []
            for r, ts in sorted(div.items()):
                se = math.sqrt(1 / obs[r] + 1 / (mean * len(plain)))
                pred = (1 + ell / (ell - 1) * delta) ** len(ts)
                dclasses.append({"p_residue": r, "x_t_divisible_for_t": ts, "observed_ratio_to_plain_mean": round(obs[r] / mean, 4),
                                 "std_error": round(se, 4), "second_order_prediction": round(pred, 4),
                                 "z": round((obs[r] / mean - pred) / se, 2)})
            out[str(ell)] = {"observed": obs.tolist(), "admissible_p_residues": [int(r) for r in np.flatnonzero(w)],
                             "chi2": round(chi2, 2), "dof": int(mask.sum() - 1),
                             "max_rel_deviation": round(float(np.abs(dev).max()), 4),
                             "observed_in_inadmissible": int(obs[~mask].sum()),
                             "plain_classes_chi2": round(pchi2, 2), "plain_classes_dof": len(plain) - 1,
                             "plain_classes_chi2_p_le_X_over_2": round(plain_stats(halves[0])[1], 2),
                             "plain_classes_chi2_p_gt_X_over_2": round(plain_stats(halves[1])[1], 2),
                             "divisibility_classes": dclasses}
        return {"n": int(ind_arr.sum()), "kappa": kappa, "mean_inverse_log_Y": round(inv_log_y, 5), "by_prime": out}

    def mean_inverse_log_y(X, kappa):
        """Average of 1/log(y/4) over y <= X weighted by the count density (log y)^(-kappa)."""
        f = lambda u: mpmath.exp(u) * u ** (-kappa)
        lo, hi = math.log(1e3), math.log(X)
        return float(mpmath.quad(lambda u: f(u) / (u - math.log(4)), [lo, hi]) / mpmath.quad(f, [lo, hi]))
    pair_ind = base & shifted(1) & shifted(5)
    rt = {"pair_jacobi_branch": residue_test(pair_ind, [B[0], B[1], B[5]]),
          "control_residual_primes": residue_test(base, [B[0]])}
    # equal-size control: residual primes below the X at which their count matches the pair count
    k = int(pair_ind.sum())
    cut = int(np.flatnonzero(base)[k - 1])
    small_base = base.copy(); small_base[cut + 1:] = False
    rt["control_residual_primes_same_n"] = residue_test(small_base, [B[0]], X=4 * cut - 3)
    rt["control_residual_primes_same_n"]["X"] = int(4 * cut - 3)
    res["pair_residue_test"] = rt
    res["runtime_seconds"] = round(time.time() - t0, 1)
    res.update(python=platform.python_version(), numpy=np.__version__, sympy=sympy.__version__,
               mpmath=mpmath.__version__, platform=platform.platform(), randomness="none")
    with open(args.out, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", args.out, "in", res["runtime_seconds"], "s")


if __name__ == "__main__":
    main()
