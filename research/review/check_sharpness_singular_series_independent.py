#!/usr/bin/env python3
"""Independent referee check of the section
"Is the 5/2 exponent sharp? Singular series for simultaneous failures"
in research/erdos_straus.md.

Written from scratch for research/review/review_sharpness_singular_series.md (2026-12-13).
It imports nothing from the repository. The repository's data JSONs are read only at the
end, to compare numbers (agreement between computations is not a review; the report
re-derives the mathematics by hand and uses this program as a check of that derivation).

Parts
  A  exact local algebra with Fractions / integers:
       Lemma 4, Theorem 7 (and the square-class remark), local factors at 2, at odd
       primes outside the conductor block, and the conductor block (brute force over
       a mod prod(C) AND the character expansion), the rank law, the zero search over
       all S in {1..24}, |S|<=3, and all leading-branch choices.
  B  constants: class numbers by reduced forms; L(1,chi) by the digamma formula and by
       2*pi*h/(w*sqrt d); c_psi; Euler products to 1e7; C_S; lambda_1 from L'(1,chi)
       obtained by a central difference of mpmath's Hurwitz-zeta L-function.
  C  data below 1e8: Jacobi-branch counts for 14 sets; first-order and two-term
       (Selberg-Delange) predictions; correlation ratios; residue-class test; exact shift
       tests (residue-set form of Bradford's criterion, cross-checked against divisor
       enumeration with an explicit Fraction identity); next-shift ranking for t<=50.

Run:  python3 -B research/review/check_sharpness_singular_series_independent.py --limit 100000000
"""
import argparse
import itertools
import json
import math
import platform
import sys
import time
from fractions import Fraction

import numpy as np
import mpmath as mp

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


# ----------------------------------------------------------------------------------
# basic number theory
# ----------------------------------------------------------------------------------
def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if s[i]:
            s[i * i::2 * i] = False
    return np.nonzero(s)[0].astype(np.int64)


def spf_table(n, small_primes):
    spf = np.zeros(n + 1, dtype=np.int32)
    for p in small_primes:
        p = int(p)
        if p * p > n:
            break
        seg = spf[p * p::p]
        seg[seg == 0] = p
    idx = np.nonzero(spf == 0)[0]
    spf[idx] = idx
    return spf


def factor_small(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def legendre(a, q):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    res = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def leg_table(q):
    tab = np.zeros(q, dtype=np.int8)
    for r in range(1, q):
        tab[r] = legendre(r, q)
    return tab


_LEGTAB = {}


def legtab(q):
    if q not in _LEGTAB:
        _LEGTAB[q] = leg_table(q)
    return _LEGTAB[q]


def class_number(D):
    """h(D) for a negative discriminant D, counting primitive reduced forms."""
    assert D < 0 and D % 4 in (0, 1)
    h = 0
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a or (c == a and b < 0):
                continue
            if math.gcd(math.gcd(a, abs(b)), c) == 1:
                h += 1
        a += 1
    return h


def m_of(t):
    return 4 * t + 3


def jacobi_Q(t):
    return tuple(sorted(q for q, e in factor_small(m_of(t)).items() if e % 2 == 1))


def odd_branches(t):
    """All odd quadratic characters mod m_t, as tuples Q of primes dividing m_t."""
    ps = sorted(factor_small(m_of(t)))
    out = []
    for r in range(1, len(ps) + 1):
        for Q in itertools.combinations(ps, r):
            if math.prod(-1 if q % 4 == 3 else 1 for q in Q) == -1:
                out.append(tuple(Q))
    return out


def psi_val(n, Q):
    v = 1
    for q in Q:
        v *= legendre(n, q)
    return v


def forbidden(ell, t, Q):
    if m_of(t) % ell == 0:
        return True
    return psi_val(ell, Q) == -1


# ----------------------------------------------------------------------------------
# Part A: local algebra
# ----------------------------------------------------------------------------------
def local_2(S0, Qs):
    forb = [t for t, Q in zip(S0, Qs) if forbidden(2, t, Q)]
    cnt = sum(1 for a in (0, 1) if all((a + t) % 2 == 1 for t in forb))
    return Fraction(cnt, 2), Fraction(1, 2 ** (1 + len(forb))), len(forb)


def local_odd(ell, S0, Qs):
    """ell odd, not dividing any m_t."""
    inv4 = pow(4, -1, ell)
    roots = {(3 * inv4) % ell}
    f = 0
    for t, Q in zip(S0, Qs):
        if forbidden(ell, t, Q):
            f += 1
            roots.add((-t) % ell)
    rho = Fraction(ell - len(roots), ell)
    mu = (1 - Fraction(1, ell)) ** (1 + f)
    return rho, mu, f


def conductor_primes(S0):
    C = set()
    for t in S0:
        C |= set(factor_small(m_of(t)))
    return sorted(C)


def block_admissible(ell, S0, Qs):
    """admissible a mod ell (ell in C): ell does not divide 4a-3, nor a+t for forbidden t."""
    forb = [t for t, Q in zip(S0, Qs) if forbidden(ell, t, Q)]
    return [a for a in range(ell)
            if (4 * a - 3) % ell != 0 and all((a + t) % ell != 0 for t in forb)], len(forb)


def block_expansion(S0, Qs):
    """rho_C * 2^|S0| * prod(C) as an exact integer, via 1[psi=1]=(1+psi)/2 and CRT.
    Also returns A_ell(U)*ell for every ell, U."""
    C = conductor_primes(S0)
    k = len(S0)
    adm = {}
    fdict = {}
    for ell in C:
        adm[ell], fdict[ell] = block_admissible(ell, S0, Qs)
    Aint = {}
    for ell in C:
        leg = legtab(ell).tolist()
        negmasks = []
        for a in adm[ell]:
            nm = 0
            for i in range(k):
                if ell in Qs[i]:
                    v = leg[(a + S0[i]) % ell]
                    assert v != 0  # admissibility excludes ell | a+t when ell | m_t
                    if v == -1:
                        nm |= 1 << i
            negmasks.append(nm)
        for U in range(1 << k):
            Aint[(ell, U)] = sum(-1 if (U & nm).bit_count() & 1 else 1 for nm in negmasks)
    total = 0
    for U in range(1 << k):
        pr = 1
        for ell in C:
            pr *= Aint[(ell, U)]
            if pr == 0:
                break
        total += pr
    return total, Aint, adm, fdict, C


def block_rho(S0, Qs):
    total, Aint, adm, fdict, C = block_expansion(S0, Qs)
    P = math.prod(C)
    rho = Fraction(total, (1 << len(S0)) * P)
    mu = Fraction(1, 1 << len(S0))
    for ell in C:
        mu *= (1 - Fraction(1, ell)) ** (1 + fdict[ell])
    return rho, mu, C, fdict, Aint, adm


def block_rho_bruteforce(S0, Qs, maxP=4_000_000):
    C = conductor_primes(S0)
    P = math.prod(C)
    if P > maxP:
        return None
    a = np.arange(P, dtype=np.int64)
    mask = np.ones(P, dtype=bool)
    for ell in C:
        mask &= (4 * a - 3) % ell != 0
        for t, Q in zip(S0, Qs):
            if forbidden(ell, t, Q):
                mask &= (a + t) % ell != 0
    for t, Q in zip(S0, Qs):
        v = np.ones(P, dtype=np.int8)
        for q in Q:
            v *= legtab(q)[(a + t) % q]
        mask &= v == 1
    return Fraction(int(mask.sum()), P)


def f2_rank(vectors):
    basis = []
    for v in vectors:
        x = v
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis)


PRIME_INDEX = {}


def char_vector(Q):
    v = 0
    for q in Q:
        if q not in PRIME_INDEX:
            PRIME_INDEX[q] = len(PRIME_INDEX)
        v |= 1 << PRIME_INDEX[q]
    return v


def zero_check(S0, Qs):
    """Return None if every local factor is positive, else where it vanishes."""
    rho2, _, _ = local_2(S0, Qs)
    if rho2 == 0:
        return "prime 2"
    C = conductor_primes(S0)
    mx = max(m_of(t) for t in S0)
    for ell in range(3, mx + 1):
        if ell in C or any(ell % d == 0 for d in range(2, int(ell ** 0.5) + 1)):
            continue
        rho, _, _ = local_odd(ell, S0, Qs)
        if rho == 0:
            return f"prime {ell}"
    total, Aint, adm, fdict, C = block_expansion(S0, Qs)
    if total == 0:
        dead = [ell for ell in C if not adm[ell]]
        if dead:
            return f"conductor prime {dead[0]} (no admissible class)"
        return f"conductor block {C}"
    return None


# ----------------------------------------------------------------------------------
# Part B: constants
# ----------------------------------------------------------------------------------
class EulerData:
    def __init__(self, primes_small):
        self.P = primes_small  # odd and even primes up to cutoff

    def euler_tail_log(self, S0, Qs, lo, cutoffs):
        """sum of log E_ell over lo < ell <= cutoff (ell not in C automatically)."""
        ps = self.P[self.P > lo]
        f = np.zeros(len(ps), dtype=np.int64)
        for t, Q in zip(S0, Qs):
            v = np.ones(len(ps), dtype=np.int64)
            for q in Q:
                v *= legtab(q)[ps % q]
            f += (v == -1)
        k = 1 + f
        x = 1.0 / ps.astype(np.float64)
        logE = np.log1p(-k * x) - k * np.log1p(-x)
        cs = np.cumsum(logE)
        out = {}
        for c in cutoffs:
            i = np.searchsorted(ps, c, side="right")
            out[c] = float(cs[i - 1]) if i > 0 else 0.0
        return out, ps, f


def singular_series(S0, Qs, eul, cutoffs=(10**2, 10**3, 10**4, 10**5, 10**6, 10**7), exact_upto=1000):
    rho2, mu2, f2 = local_2(S0, Qs)
    E2 = rho2 / mu2
    rhoC, muC, C, fC, Aint, adm = block_rho(S0, Qs)
    EC = rhoC / muC if muC else None
    exactE = {}
    for ell in range(3, exact_upto + 1):
        if ell in C or not all(ell % d for d in range(2, int(ell ** 0.5) + 1)):
            continue
        rho, mu, f = local_odd(ell, S0, Qs)
        exactE[ell] = rho / mu
    tail, _, _ = eul.euler_tail_log(S0, Qs, exact_upto, [c for c in cutoffs if c > exact_upto])
    trunc = {}
    for c in cutoffs:
        val = float(E2) * float(EC)
        lg = 0.0
        for ell, e in exactE.items():
            if ell <= c:
                if e == 0:
                    lg = -math.inf
                    break
                lg += math.log(float(e))
        if c > exact_upto and lg > -math.inf:
            lg += tail[c]
        trunc[c] = val * math.exp(lg) if lg > -math.inf else 0.0
    return {
        "E2": E2, "f2": f2, "rhoC": rhoC, "muC": muC, "EC": EC, "C": C, "fC": fC,
        "exactE": exactE, "truncations": trunc, "S": trunc[max(cutoffs)],
    }


def L1_digamma(d):
    """L(1, chi_{-d}) with chi(a) = Jacobi (a/d), by -(1/d) sum chi(a) digamma(a/d)."""
    s = mp.mpf(0)
    for a in range(1, d):
        c = jacobi(a, d) if math.gcd(a, d) == 1 else 0
        if c:
            s += c * mp.digamma(mp.mpf(a) / d)
    return -s / d


def chi_list(d):
    return [jacobi(k, d) if math.gcd(k, d) == 1 else 0 for k in range(d)]


def Lprime_over_L_1(d):
    """L'(1,chi_{-d})/L(1,chi_{-d}) by a central difference of mpmath.dirichlet."""
    mp.mp.dps = 40
    ch = chi_list(d)
    h = mp.mpf("1e-12")
    Lplus = mp.dirichlet(1 + h, ch)
    Lminus = mp.dirichlet(1 - h, ch)
    Lp = (Lplus - Lminus) / (2 * h)
    L1 = (Lplus + Lminus) / 2
    return float(Lp / L1), float(L1), float(Lp)


def c_psi_data(t, Q, eul):
    m = m_of(t)
    d = math.prod(Q)
    D = -d
    h = class_number(D)
    w = 6 if d == 3 else 2
    L1_prim = 2 * math.pi * h / (w * math.sqrt(d))
    L1_dig = float(L1_digamma(d))
    # psi as a character mod m: Euler factors at q | m, q not in Q
    extra = 1.0
    extra_logder = 0.0
    for q in factor_small(m):
        if q not in Q:
            cq = jacobi(q, d)
            extra *= 1 - cq / q
            extra_logder += cq * math.log(q) / (q - cq)
    L1 = L1_prim * extra
    ps = eul.P
    v = np.ones(len(ps), dtype=np.int64)
    for q in Q:
        v *= legtab(q)[ps % q]
    notm = (m % ps) != 0
    neg = (v == -1) & notm
    pneg = ps[neg].astype(np.float64)
    prod_neg = float(np.exp(np.sum(np.log1p(-1.0 / pneg ** 2))))
    sum_neg_logder = float(np.sum(2 * np.log(pneg) / (pneg ** 2 - 1)))
    prod_m = math.prod(1 - 1 / q for q in factor_small(m))
    sum_m_logder = sum(math.log(q) / (q - 1) for q in factor_small(m))
    c = math.sqrt(L1 * prod_neg * prod_m / math.pi)
    lpl, L1mp, Lp = Lprime_over_L_1(d)
    GpG = lpl + extra_logder + sum_neg_logder + sum_m_logder
    lam1_over_lam0 = 0.5 - float(mp.euler) / 4 - GpG / 4
    return {
        "t": t, "m": m, "Q": list(Q), "D": D, "h": h, "L1_class_number_formula": L1_prim,
        "L1_digamma": L1_dig, "L1_mpmath": L1mp, "L1_mod_m": L1, "prod_neg": prod_neg,
        "c": c, "Lprime_over_L": lpl, "Gprime_over_G": GpG,
        "lambda1_over_lambda0": lam1_over_lam0, "lambda1": lam1_over_lam0 * c,
        "second_order_density_coefficient": lam1_over_lam0 - 0.5,
    }


# ----------------------------------------------------------------------------------
# Part C helpers: membership arrays, exact tests
# ----------------------------------------------------------------------------------
def good_array(n, m, Q, primes):
    good = np.ones(n + 1, dtype=bool)
    good[0] = False
    ps = primes[primes <= n]
    v = np.ones(len(ps), dtype=np.int8)
    for q in Q:
        v *= legtab(q)[ps % q]
    bad = ((m % ps) == 0) | (v != 1)
    for q in ps[bad]:
        good[q::q] = False
    return good


def factor_spf(x, spf):
    out = []
    while x > 1:
        q = int(spf[x])
        e = 0
        while x % q == 0:
            x //= q
            e += 1
        out.append((q, e))
    return out


def in_M(x, m, Q, spf):
    for q, _ in factor_spf(x, spf):
        if m % q == 0 or psi_val(q, Q) != 1:
            return False
    return True


def shift_fails_residue(p, s, spf):
    """Bradford: shift s succeeds iff some divisor of x^2 is = -x or = -1/4 mod m."""
    m = m_of(s)
    x = (p + m) // 4
    R = {1}
    for q, e in factor_spf(x, spf):
        qm = q % m
        pw = [1]
        for _ in range(2 * e):
            pw.append(pw[-1] * qm % m)
        R = {(r * w) % m for r in R for w in pw}
    return ((-x) % m not in R) and ((-pow(4, -1, m)) % m not in R)


def shift_fails_direct(p, s, spf):
    """Divisor enumeration of D^2, D = p*x; every solution is verified with Fractions."""
    m = m_of(s)
    x = (p + m) // 4
    D = p * x
    fac = factor_spf(x, spf) + [(p, 1)]
    divs = [1]
    for q, e in fac:
        divs = [dd * q ** k for dd in divs for k in range(2 * e + 1)]
    D2 = D * D
    for dd in divs:
        if dd * dd <= D2 and (D + dd) % m == 0 and (D + D2 // dd) % m == 0:
            y = (D + dd) // m
            z = (D + D2 // dd) // m
            assert Fraction(4, p) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
            return False
    return True


def spearman(x, y):
    def ranks(v):
        v = np.asarray(v, dtype=float)
        order = np.argsort(v, kind="mergesort")
        r = np.empty(len(v))
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
                j += 1
            r[order[i:j + 1]] = (i + j) / 2 + 1
            i = j + 1
        return r
    rx, ry = ranks(x), ranks(y)
    return float(np.corrcoef(rx, ry)[0, 1])


# ----------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10**8)
    ap.add_argument("--euler", type=int, default=10**7)
    ap.add_argument("--out", default="research/review/data/check_sharpness_singular_series_independent_1e8.json")
    ap.add_argument("--compare-dir", default="research/data")
    args = ap.parse_args()
    out = {"date": "2026-12-13", "limit": args.limit, "euler_cutoff": args.euler,
           "python": sys.version.split()[0], "numpy": np.__version__, "mpmath": mp.__version__,
           "platform": platform.platform(), "imports_from_repo": "none"}

    # ---------------- Part A1: Lemma 4 -------------------------------------------
    small = [int(q) for q in primes_upto(2000)]
    bad = []
    for t in range(0, 301):
        m = m_of(t)
        for ell in small[1:]:
            if ell > 1000:
                break
            if m % ell:
                if jacobi(ell, m) != legendre(-m, ell):
                    bad.append(("L4.1", t, ell))
            else:
                inv4 = pow(4, -1, ell)
                for p in range(1, ell):
                    x = (p + m) * inv4 % ell
                    if x == 0 or legendre(x, ell) != legendre(p, ell):
                        bad.append(("L4.3", t, ell, p))
        if (jacobi(2, m) == -1) != (t % 2 == 0):
            bad.append(("L4.4", t))
    out["lemma4"] = {"t_range": [0, 300], "ell_below": 1000, "violations": bad}
    log(f"Lemma 4 violations: {len(bad)}")

    # ---------------- Part A2: Theorem 7 and the square-class remark --------------
    th7_viol = []
    sets_tested = 0
    rng = np.random.default_rng(20261213)
    test_sets = [tuple(S) for r in (1, 2, 3) for S in itertools.combinations(range(1, 25), r)]
    test_sets += [tuple(sorted(rng.choice(np.arange(1, 201), size=k, replace=False).tolist()))
                  for k in (5, 6, 8) for _ in range(100)]
    for S in test_sets:
        S0 = (0,) + S
        Cp = set()
        for t in S0:
            Cp |= set(factor_small(m_of(t)))
        L = sorted(Cp | {q for q in small[1:] if q <= 60})
        for t in S0:
            m = m_of(t)
            # a = 1 represents the class a odd, a = 1 mod every ell in L
            x = 1 + t
            for ell in [2] + L:
                forb = (m % ell == 0) or (jacobi(ell, m) == -1 if ell != 2 else jacobi(2, m) == -1)
                if forb and x % ell == 0:
                    th7_viol.append(("forbidden divides", S, t, ell))
            if jacobi(x, m) != 1:
                th7_viol.append(("jacobi", S, t))
        sets_tested += 1
    # remark: every QR class p mod ell (ell odd) passes the local tests at ell
    rem_viol = []
    for S in test_sets[:2324]:
        S0 = (0,) + S
        for ell in small[1:40]:
            for p in range(1, ell):
                if legendre(p, ell) != 1:
                    continue
                for t in S0:
                    m = m_of(t)
                    if m % ell == 0:
                        if legendre(p, ell) != 1:
                            rem_viol.append((S, ell, p, t))
                    elif jacobi(ell, m) == -1 and (p + m) % ell == 0:
                        rem_viol.append((S, ell, p, t))
    # 'equivalently p = 4a-3 = 1 (mod 8 ell)' for one ell; joint version needs 8*prod(L)
    eq_viol = []
    for ell in small[1:30]:
        lhs = {a for a in range(2 * ell) if a % 2 == 1 and a % ell == 1}
        rhs = {a for a in range(2 * ell) if (4 * a - 3) % (8 * ell) == 1}
        if lhs != rhs:
            eq_viol.append(ell)
    out["theorem7"] = {"sets_tested": sets_tested, "violations": th7_viol[:20],
                       "n_violations": len(th7_viol),
                       "square_class_remark_violations": len(rem_viol),
                       "equivalently_single_ell_mismatches": eq_viol}
    log(f"Theorem 7: {sets_tested} sets, violations {len(th7_viol)}; remark violations {len(rem_viol)}")

    # ---------------- Part A3: expansion of rho/mu for large ell --------------------
    exp_check = []
    for f in range(0, 7):
        k = 1 + f
        for ell in (10007, 100003):
            x = Fraction(1, ell)
            val = (1 - k * x) / (1 - x) ** k
            approx = 1 - Fraction(k * (k - 1), 2) * x * x
            exp_check.append({"f": f, "ell": ell, "ell^3*(val-approx)": float((val - approx) * ell ** 3)})
    out["expansion_check"] = exp_check

    # ---------------- primes for Euler products -----------------------------------
    log("sieving primes for Euler products")
    P_euler = primes_upto(args.euler)
    eul = EulerData(P_euler)

    # ---------------- Part A4/B: the 14 sets -----------------------------------------
    SETS = [(), (1,), (5,), (7,), (1, 5), (1, 5, 7), (2,), (3,), (1, 2), (1, 3), (2, 3),
            (1, 2, 3), (1, 2, 3, 5), (1, 2, 3, 5, 11)]
    cdata = {}
    for t in sorted({0} | {t for S in SETS for t in S}):
        Q = jacobi_Q(t)
        cdata[t] = c_psi_data(t, Q, eul)
        log(f"c for t={t} m={m_of(t)} Q={Q}: h={cdata[t]['h']} c={cdata[t]['c']:.6f} "
            f"lam1/lam0={cdata[t]['lambda1_over_lambda0']:.6f}")
    # sanity checks of helpers against known values
    assert abs(cdata[0]["L1_class_number_formula"] - math.pi / (3 * math.sqrt(3))) < 1e-15
    for t in cdata:
        assert abs(cdata[t]["L1_class_number_formula"] - cdata[t]["L1_digamma"]) < 1e-12
        assert abs(cdata[t]["L1_class_number_formula"] - cdata[t]["L1_mpmath"]) < 1e-9
    known_h = {-3: 1, -7: 1, -11: 1, -15: 2, -19: 1, -23: 3, -31: 3, -43: 1, -47: 5, -67: 1, -163: 1}
    for D, h in known_h.items():
        assert class_number(D) == h, (D, class_number(D), h)

    sets_out = {}
    for S in SETS:
        S0 = (0,) + S
        Qs = [jacobi_Q(t) for t in S0]
        ss = singular_series(S0, Qs, eul)
        prod_c = math.prod(cdata[t]["c"] for t in S0)
        rank = f2_rank([char_vector(Q) for Q in Qs])
        bf = block_rho_bruteforce(S0, Qs)
        rec = {
            "S0": list(S0), "Q": [list(Q) for Q in Qs], "rank": rank,
            "alpha": 1 + len(S0) / 2,
            "E2": str(ss["E2"]), "f2": ss["f2"],
            "conductor_primes": ss["C"], "rhoC": str(ss["rhoC"]), "muC": str(ss["muC"]),
            "EC": str(ss["EC"]), "EC_float": float(ss["EC"]),
            "rhoC_bruteforce": (str(bf) if bf is not None else None),
            "rhoC_bruteforce_agrees": (bf == ss["rhoC"]) if bf is not None else None,
            "exact_factors_small": {str(l): str(e) for l, e in ss["exactE"].items() if l <= 31},
            "truncations": {str(k): v for k, v in ss["truncations"].items()},
            "singular_series": ss["S"], "prod_c": prod_c,
            "C_Lambda_weighted_coefficient": ss["S"] * prod_c,
            "C_S": ss["S"] * prod_c / 4,
        }
        # conductor primes one at a time when the block factorises (single-prime moduli)
        per = {}
        for ell in ss["C"]:
            owners = [t for t in S0 if m_of(t) % ell == 0]
            if len(owners) == 1 and m_of(owners[0]) == ell:
                adm, f = block_admissible(ell, S0, Qs)
                s = owners[0]
                good = [a for a in adm if legendre(a + s, ell) == 1]
                naive = Fraction(len(adm), ell)
                rho = Fraction(len(good), ell)
                mu = Fraction(1, 2) * (1 - Fraction(1, ell)) ** (1 + f)
                per[str(ell)] = {"f": f, "naive_admissible": str(naive), "admissible_with_character": str(rho),
                                 "E": str(rho / mu), "(1-1/l)^-f": str((1 - Fraction(1, ell)) ** (-f)),
                                 "E_equals_(1-1/l)^-f": rho / mu == (1 - Fraction(1, ell)) ** (-f)}
        rec["single_prime_conductor_factors"] = per
        # exponent: Mertens-weighted mean of 1+f_ell over primes up to 1e7
        _, ps, f = eul.euler_tail_log(S0, Qs, 1000, [args.euler])
        w = np.log(ps.astype(float)) / ps
        rec["dimension_mertens_weighted_1e3_1e7"] = float(np.sum((1 + f) * w) / np.sum(w))
        rec["mean_f_over_primes_1e3_1e7"] = float(np.mean(f))
        sets_out["{" + ",".join(map(str, S)) + "}"] = rec
        log(f"S={S}: Sigma={ss['S']:.6f} C_S={rec['C_S']:.5f} rank={rank} EC={ss['EC']} bf_ok={rec['rhoC_bruteforce_agrees']}")
    out["sets"] = sets_out
    out["c_psi"] = {str(t): v for t, v in cdata.items()}

    # ---------------- Part A5: rank law over S in {1..24}, |S|<=3 -------------------
    log("rank law and zero search")
    rank_viol, eq_viol2, A_viol, bf_mismatch, bf_checked = [], [], [], [], 0
    dep_count_20 = 0
    six = None
    for r in (1, 2, 3):
        for S in itertools.combinations(range(1, 25), r):
            S0 = (0,) + S
            Qs = [jacobi_Q(t) for t in S0]
            vecs = [char_vector(Q) for Q in Qs]
            rk = f2_rank(vecs)
            if max(S) <= 20 and rk < len(S0):
                dep_count_20 += 1
            total, Aint, adm, fdict, C = block_expansion(S0, Qs)
            P = math.prod(C)
            rho = Fraction(total, (1 << len(S0)) * P)
            # e_ell: number of distinct excluded nonzero p-classes -m_t (t forbidden, ell not | m_t)
            bound = Fraction(1, 2 ** rk)
            all_e_zero = True
            for ell in C:
                cls = {(-m_of(t)) % ell for t, Q in zip(S0, Qs) if m_of(t) % ell and forbidden(ell, t, Q)}
                e = len(cls)
                if e:
                    all_e_zero = False
                bound *= 1 - Fraction(1 + e, ell)
                for U in range(1 << len(S0)):
                    n_use = sum(1 for i in range(len(S0)) if U >> i & 1 and ell in Qs[i])
                    want = (ell - 1 - e) if n_use % 2 == 0 else e
                    if Aint[(ell, U)] != want:
                        A_viol.append((S, ell, U, Aint[(ell, U)], want))
            if rho < bound:
                rank_viol.append((S, str(rho), str(bound)))
            if all_e_zero and rho != bound:
                eq_viol2.append((S, str(rho), str(bound)))
            if P <= 1_500_000 and (len(S) <= 2 or S[0] % 3 == 0):
                bf = block_rho_bruteforce(S0, Qs, maxP=1_500_000)
                bf_checked += 1
                if bf != rho:
                    bf_mismatch.append(S)
            if S == (6,):
                six = {"rho_C": str(rho), "mu_C": str(Fraction(1, 4) * (1 - Fraction(1, 3)) ** 3),
                       "factor": str(rho / (Fraction(1, 4) * (1 - Fraction(1, 3)) ** 3)), "rank": rk}
    out["rank_law"] = {"sets": 2324, "inequality_violations": rank_viol[:10],
                       "n_inequality_violations": len(rank_viol),
                       "equality_when_all_e_zero_violations": eq_viol2[:10],
                       "A_ell_formula_violations": A_viol[:10], "n_A_ell_violations": len(A_viol),
                       "bruteforce_checked": bf_checked, "bruteforce_mismatches": bf_mismatch,
                       "dependent_sets_S_in_1_20_size_le_3": dep_count_20, "S={6}": six}
    log(f"rank law: ineq viol {len(rank_viol)}, eq viol {len(eq_viol2)}, A viol {len(A_viol)}, "
        f"bf checked {bf_checked} mismatches {len(bf_mismatch)}, dependent(<=20) {dep_count_20}")

    # ---------------- Part A6: zero search ------------------------------------------
    nb = {t: odd_branches(t) for t in range(1, 51)}
    single_total = sum(len(nb[t]) for t in range(1, 51))
    single_dead = []
    for t in range(1, 51):
        for Q in nb[t]:
            z = zero_check((0, t), [jacobi_Q(0), Q])
            if z:
                single_dead.append({"t": t, "m": m_of(t), "Q": list(Q), "jacobi": Q == jacobi_Q(t), "dies_at": z})
    choices, jac_zero, all_zero_sets = 0, [], []
    for r in (1, 2, 3):
        for S in itertools.combinations(range(1, 25), r):
            S0 = (0,) + S
            live = 0
            for combo in itertools.product(*[nb[t] for t in S]):
                choices += 1
                Qs = [jacobi_Q(0)] + list(combo)
                z = zero_check(S0, Qs)
                if z is None:
                    live += 1
                elif all(Q == jacobi_Q(t) for t, Q in zip(S, combo)):
                    jac_zero.append((S, z))
            if live == 0:
                all_zero_sets.append(S)
    out["zero_search"] = {"single_shift_leading_branches_t_le_50": single_total,
                          "single_shift_dead": len(single_dead), "single_dead_list": single_dead,
                          "branch_choices_S_in_1_24": choices, "jacobi_choices_with_zero": jac_zero,
                          "sets_with_all_branches_zero": all_zero_sets}
    log(f"zero search: {single_total} single branches, {len(single_dead)} dead; {choices} choices; "
        f"jacobi zeros {len(jac_zero)}; all-zero sets {len(all_zero_sets)}")

    # shared Jacobi characters for t <= 50
    shared = {}
    for t in range(0, 51):
        shared.setdefault(jacobi_Q(t), []).append(t)
    out["shared_characters_t_le_50"] = {"*".join(map(str, Q)): ts for Q, ts in shared.items() if len(ts) > 1}

    # ---------------- Part C: data -----------------------------------------------
    N = args.limit
    A = (N + 3) // 4
    log("sieving primes to the limit")
    P_all = primes_upto(N)
    p1 = P_all[P_all % 4 == 1]
    a_all = (p1 + 3) // 4
    nmax = A + 260
    small_for_spf = P_all[P_all <= int(nmax ** 0.5) + 1]
    P_mid = P_all[P_all <= nmax]
    del P_all
    log("membership arrays")
    goods = {}
    for t in sorted({0} | {t for S in SETS for t in S}):
        goods[t] = good_array(nmax, m_of(t), jacobi_Q(t), P_mid)
    res_mask = goods[0][a_all]
    p_res = p1[res_mask]
    a_res = a_all[res_mask]
    log(f"residual primes <= {N}: {len(p_res)}")
    checkpoints = [10**5, 3 * 10**5, 10**6, 3 * 10**6, 10**7, 3 * 10**7, 10**8]
    checkpoints = [c for c in checkpoints if c <= N]
    counts = {}
    for S in SETS:
        mask = np.ones(len(p_res), dtype=bool)
        for t in S:
            mask &= goods[t][a_res + t]
        ps = p_res[mask]
        counts["{" + ",".join(map(str, S)) + "}"] = {str(X): int(np.searchsorted(ps, X, side="right")) for X in checkpoints}
    out["jacobi_branch_counts"] = counts
    log("counts: " + ", ".join(f"{k}:{v[str(checkpoints[-1])]}" for k, v in counts.items()))

    # first-order and two-term predictions (chunked sums over a)
    log("predictions")
    preds = {k: {"first": {}, "sd2": {}} for k in counts}
    acc = {k: [0.0, 0.0] for k in counts}
    Aof = {X: (X + 3) // 4 for X in checkpoints}
    chunk = 1_000_000
    seg_lo = 2
    all_t = sorted({0} | {t for S in SETS for t in S})
    for X in checkpoints:  # sum over 2 <= a <= A(X), segment by segment
        seg_hi = Aof[X]
        lo = seg_lo
        while lo <= seg_hi:
            hi = min(lo + chunk - 1, seg_hi)
            a = np.arange(lo, hi + 1, dtype=np.float64)
            lp = 1.0 / np.log(4 * a - 3)
            lt = {}
            for t in all_t:
                L_ = np.log(a + t)
                lt[t] = (L_ ** -0.5, 1 + cdata[t]["second_order_density_coefficient"] / L_)
            for S in SETS:
                k = "{" + ",".join(map(str, S)) + "}"
                base = lp.copy()
                sd = lp.copy()
                for t in (0,) + S:
                    base *= lt[t][0]
                    sd *= lt[t][0] * lt[t][1]
                K = sets_out[k]["singular_series"] * sets_out[k]["prod_c"]
                acc[k][0] += K * float(base.sum())
                acc[k][1] += K * float(sd.sum())
            lo = hi + 1
        for k in counts:
            preds[k]["first"][str(X)] = acc[k][0]
            preds[k]["sd2"][str(X)] = acc[k][1]
        seg_lo = seg_hi + 1
    for k in counts:
        al = sets_out[k]["alpha"]
        for X in checkpoints:
            obs = counts[k][str(X)]
            preds[k].setdefault("pure", {})[str(X)] = sets_out[k]["C_S"] * X / math.log(X) ** al
            preds[k].setdefault("ratios", {})[str(X)] = {
                "obs/first": obs / preds[k]["first"][str(X)],
                "obs/sd2": obs / preds[k]["sd2"][str(X)],
                "obs/pure": obs / preds[k]["pure"][str(X)]}
    out["predictions"] = preds
    for k in counts:
        r = preds[k]["ratios"][str(checkpoints[-1])]
        log(f"{k}: obs/1st={r['obs/first']:.3f} obs/SD2={r['obs/sd2']:.3f} obs/pure={r['obs/pure']:.3f}")

    # correlation ratios (Jacobi branch), observed and model (first order at X; asymptotic)
    R = counts["{}"]
    corr = {}
    for S in SETS:
        if len(S) < 2:
            continue
        k = "{" + ",".join(map(str, S)) + "}"
        rows = {}
        for X in checkpoints:
            num = counts[k][str(X)] * R[str(X)] ** (len(S) - 1)
            den = math.prod(counts["{" + str(t) + "}"][str(X)] for t in S) if all(("{" + str(t) + "}") in counts for t in S) else None
            if den is None:
                continue
            pn = preds[k]["first"][str(X)] * preds["{}"]["first"][str(X)] ** (len(S) - 1)
            pd = math.prod(preds["{" + str(t) + "}"]["first"][str(X)] for t in S)
            rows[str(X)] = {"observed": num / den, "model_first_order": pn / pd}
        if rows:
            asym = sets_out[k]["singular_series"] * sets_out["{}"]["singular_series"] ** (len(S) - 1) / \
                math.prod(sets_out["{" + str(t) + "}"]["singular_series"] for t in S)
            corr[k] = {"by_X": rows, "model_asymptotic": asym}
    # the Theorem 6 section's full-failure ratios use N_S; recompute them from the repo JSON later
    out["correlation_ratios_jacobi_branch"] = corr

    # ---------------- residue-class test -----------------------------------------
    log("residue-class test")
    pair_mask = goods[1][a_res + 1] & goods[5][a_res + 5]
    p_pair = p_res[pair_mask]
    a_pair = a_res[pair_mask]

    def residue_test(pp, aa, S0, Qs):
        res = {}
        inv_logY = float(np.mean(1.0 / np.log(aa.astype(float))))
        chi_total, dof_total = 0.0, 0
        divrows = []
        for ell in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
            cnt = np.bincount(pp % ell, minlength=ell)
            adm = []
            divc = {}
            for c in range(1, ell):
                ok = True
                for t, Q in zip(S0, Qs):
                    m = m_of(t)
                    if m % ell == 0:
                        # ell | m_t: x_t = p/4 mod ell is a unit; if psi_t = (./ell) alone, the
                        # conductor condition psi_t(x_t) = 1 is (p/ell) = 1 (Lemma 4(3)).
                        assert Q == (ell,) or ell not in Q
                        if Q == (ell,) and legendre(c, ell) != 1:
                            ok = False
                    elif (c + m) % ell == 0 and forbidden(ell, t, Q):
                        ok = False
                if not ok:
                    continue
                adm.append(c)
                for t, Q in zip(S0, Qs):
                    m = m_of(t)
                    if m % ell and (c + m) % ell == 0 and not forbidden(ell, t, Q):
                        divc[c] = t
            outside = [c for c in range(ell) if c not in adm and cnt[c] > 0]
            rem = [c for c in adm if c not in divc]
            mbar = float(np.mean(cnt[rem]))
            chi = float(np.sum((cnt[rem] - mbar) ** 2) / mbar)
            chi_total += chi
            dof_total += len(rem) - 1
            for c, t in divc.items():
                ratio = cnt[c] / mbar
                pred = 1 + ell / (ell - 1) * 0.5 * math.log(ell) * inv_logY
                sig = ratio * math.sqrt(1 / cnt[c] + 1 / (mbar * len(rem)))
                divrows.append({"ell": ell, "class_p": c, "t": t, "count": int(cnt[c]),
                                "ratio": ratio, "pred": pred, "sigma": sig, "z": (ratio - pred) / sig})
            res[str(ell)] = {"admissible": len(adm), "remaining": len(rem), "chi2": chi,
                             "dof": len(rem) - 1, "occupied_outside_admissible": outside,
                             "min_remaining_over_mean": float(cnt[rem].min() / mbar),
                             "nonresidue_excess": (float(np.mean([cnt[c] for c in rem if legendre(c, ell) == -1]) / mbar)
                                                   if any(legendre(c, ell) == -1 for c in rem) else None)}
        return {"per_ell": res, "divisibility_classes": divrows, "chi2_total": chi_total,
                "dof_total": dof_total, "mean_inv_logY": inv_logY}

    S0p = (0, 1, 5)
    Qp = [jacobi_Q(t) for t in S0p]
    rt_pair = residue_test(p_pair, a_pair, S0p, Qp)
    rt_res = residue_test(p_res, a_res, (0,), [jacobi_Q(0)])
    # ell = 17 split-half correlation of the per-class deviations
    half = len(p_pair) // 2
    def devs(pp):
        cnt = np.bincount(pp % 17, minlength=17)
        rem = [c for c in range(1, 17) if (c + 3) % 17 and (c + 7) % 17 and (c + 23) % 17]
        mb = np.mean(cnt[rem])
        return np.array([cnt[c] / mb - 1 for c in rem])
    rt_pair["ell17_half_correlation_count_halves"] = float(np.corrcoef(devs(p_pair[:half]), devs(p_pair[half:]))[0, 1])
    lo_half = p_pair[p_pair <= N // 2]
    hi_half = p_pair[p_pair > N // 2]
    rt_pair["ell17_half_correlation_range_halves"] = float(np.corrcoef(devs(lo_half), devs(hi_half))[0, 1])

    def chi2_sf(x, k):
        return float(mp.gammainc(mp.mpf(k) / 2, mp.mpf(x) / 2, mp.inf, regularized=True))
    rt_pair["p_value_total"] = chi2_sf(rt_pair["chi2_total"], rt_pair["dof_total"])
    rt_pair["p_value_ell17"] = chi2_sf(rt_pair["per_ell"]["17"]["chi2"], rt_pair["per_ell"]["17"]["dof"])
    rt_pair["p_value_ell17_bonferroni_9"] = min(1.0, 9 * rt_pair["p_value_ell17"])
    out["residue_test_pair"] = rt_pair
    out["residue_test_residual_control"] = rt_res
    log(f"pair residue test: chi2 {rt_pair['chi2_total']:.1f} on {rt_pair['dof_total']}; "
        f"residual chi2 {rt_res['chi2_total']:.1f} on {rt_res['dof_total']}; "
        f"max |z| pair {max(abs(r['z']) for r in rt_pair['divisibility_classes']):.2f}")

    # ---------------- exact tests and next-shift ranking ----------------------------
    log("spf table")
    spf = spf_table(nmax, small_for_spf)
    # cross-check the residue-set test against divisor enumeration on a sample
    xc_bad = 0
    xc_n = 0
    for p in p_res[:400]:
        p = int(p)
        for s in range(1, 51):
            if m_of(s) >= p:
                continue
            xc_n += 1
            if shift_fails_residue(p, s, spf) != shift_fails_direct(p, s, spf):
                xc_bad += 1
    out["exact_test_crosscheck"] = {"tests": xc_n, "mismatches": xc_bad}
    log(f"residue-set vs divisor enumeration: {xc_n} tests, {xc_bad} mismatches")

    f1 = np.array([shift_fails_residue(int(p), 1, spf) for p in p_res])
    thm1_mismatch = int(np.sum(f1 != goods[1][a_res + 1]))
    surv = []
    for p in p_res[f1]:
        p = int(p)
        if p > 23 and shift_fails_residue(p, 5, spf):
            surv.append(p)
    surv = np.array(surv, dtype=np.int64)
    a_s = (surv + 3) // 4
    jac5 = goods[5][a_s + 5]
    out["E_15"] = {"shift1_failures": int(f1.sum()), "theorem1_mismatches": thm1_mismatch,
                   "E15": int(len(surv)), "jacobi_part": int(jac5.sum()),
                   "exponent_part": int((~jac5).sum())}
    log(f"E_15 = {len(surv)} = {int(jac5.sum())} + {int((~jac5).sum())}; shift-1 failures {int(f1.sum())}")

    # model ratios rho_t and observed/exact counts for t <= 50, t != 1,5
    S15 = sets_out["{1,5}"]["singular_series"]
    ranking = []
    pair_jac = surv[jac5]
    for t in range(2, 51):
        if t == 5:
            continue
        rows = []
        tot = 0.0
        for Q in odd_branches(t):
            S0 = (0, 1, 5, t)
            Qs = [jacobi_Q(0), jacobi_Q(1), jacobi_Q(5), Q]
            if zero_check(S0, Qs):
                rows.append({"Q": list(Q), "live": False})
                continue
            ss = singular_series(S0, Qs, eul, cutoffs=(10**7,))
            cd = c_psi_data(t, Q, eul)
            contrib = ss["S"] * cd["c"] / S15
            tot += contrib
            rows.append({"Q": list(Q), "live": True, "Sigma": ss["S"], "c": cd["c"], "h": cd["h"],
                         "kappa_coef": cd["second_order_density_coefficient"], "rho_contrib": contrib})
        live = [r for r in rows if r["live"]]
        m = m_of(t)
        nlead = 0
        for p in pair_jac:
            x = (int(p) + m) // 4
            if any(in_M(x, m, tuple(r["Q"]), spf) for r in live):
                nlead += 1
        nexact = 0
        nskip = 0
        split = {"jacobi_5_and_jacobi_t": 0, "exponent_branch_5": 0, "jacobi_5_non_jacobi_t": 0}
        for p, j5 in zip(surv, jac5):
            p = int(p)
            if m >= p:
                nskip += 1
                continue
            if shift_fails_residue(p, t, spf):
                nexact += 1
                if t == 7:
                    if not j5:
                        split["exponent_branch_5"] += 1
                    elif in_M((p + m) // 4, m, jacobi_Q(t), spf):
                        split["jacobi_5_and_jacobi_t"] += 1
                    else:
                        split["jacobi_5_non_jacobi_t"] += 1
        if t == 7:
            out["E_157_split"] = {"E_157": nexact, **split}
        ranking.append({"t": t, "m": m, "branches": rows, "n_live": len(live), "rho_t": tot,
                        "observed_leading_among_jacobi_pair": nlead, "exact_failures": nexact,
                        "exact_rate": nexact / len(surv), "survivors_with_m_ge_p": nskip,
                        "h_if_prime_m": (class_number(-m) if len(factor_small(m)) == 1 and list(factor_small(m).values())[0] == 1 else None)})
    log("ranking computed; SD2 predictions for triples")
    # SD2 predictions for {1,5,t} per live branch at X = limit
    base_terms = None
    Amax = Aof[checkpoints[-1]]
    acc_t = {r["t"]: 0.0 for r in ranking}
    lo = 2
    while lo <= Amax:
        hi = min(lo + chunk - 1, Amax)
        a = np.arange(lo, hi + 1, dtype=np.float64)
        b = 1.0 / np.log(4 * a - 3)
        for t0 in (0, 1, 5):
            L_ = np.log(a + t0)
            b *= L_ ** -0.5 * (1 + cdata[t0]["second_order_density_coefficient"] / L_)
        for r in ranking:
            L_ = np.log(a + r["t"])
            Lm = L_ ** -0.5
            for br in r["branches"]:
                if br["live"]:
                    K = br["Sigma"] * cdata[0]["c"] * cdata[1]["c"] * cdata[5]["c"] * br["c"]
                    acc_t[r["t"]] += K * float(np.sum(b * Lm * (1 + br["kappa_coef"] / L_)))
        lo = hi + 1
    for r in ranking:
        r["pred_leading_SD2"] = acc_t[r["t"]]
        r["obs/pred_leading"] = r["observed_leading_among_jacobi_pair"] / acc_t[r["t"]] if acc_t[r["t"]] else None
    rhos = [r["rho_t"] for r in ranking]
    out["ranking"] = {
        "rows": ranking,
        "spearman_rho_vs_exact_rate": spearman(rhos, [r["exact_rate"] for r in ranking]),
        "spearman_rho_vs_observed_leading": spearman(rhos, [r["observed_leading_among_jacobi_pair"] for r in ranking]),
        "single_branch_obs_over_pred_range": [
            min(r["obs/pred_leading"] for r in ranking if r["n_live"] == 1),
            max(r["obs/pred_leading"] for r in ranking if r["n_live"] == 1)],
        "n_single_branch": sum(1 for r in ranking if r["n_live"] == 1),
        "multi_branch": [(r["t"], r["n_live"], r["obs/pred_leading"]) for r in ranking if r["n_live"] >= 2],
    }
    pr = [r for r in ranking if r["h_if_prime_m"] is not None]
    out["ranking"]["prime_m_count"] = len(pr)
    out["ranking"]["spearman_h_vs_exact_rate_prime_m"] = spearman([r["h_if_prime_m"] for r in pr], [r["exact_rate"] for r in pr])
    out["ranking"]["pearson_h_vs_exact_rate_prime_m"] = float(np.corrcoef([r["h_if_prime_m"] for r in pr], [r["exact_rate"] for r in pr])[0, 1])
    out["ranking"]["spearman_L1_vs_exact_rate_prime_m"] = spearman([r["h_if_prime_m"] / math.sqrt(r["m"]) for r in pr], [r["exact_rate"] for r in pr])
    out["ranking"]["prime_m_by_exact_rate_desc"] = [(r["m"], r["h_if_prime_m"], round(r["exact_rate"], 4)) for r in sorted(pr, key=lambda r: -r["exact_rate"])]
    log(f"spearman rho/exact {out['ranking']['spearman_rho_vs_exact_rate']:.3f}, "
        f"rho/leading {out['ranking']['spearman_rho_vs_observed_leading']:.3f}")

    # ---------------- comparison with the repository's JSONs ----------------------
    cmp = {}
    try:
        d = json.load(open(f"{args.compare_dir}/erdos_singular_series_1e8.json"))
        for k, rec in sets_out.items():
            j = d["jacobi_branch_sets"].get(k)
            if not j:
                continue
            rows = {str(r["X"]): r for r in j["rows"]}
            cmp[k] = {
                "Sigma_mine": rec["singular_series"], "Sigma_repo": j["singular_series"]["singular_series"],
                "C_S_mine": rec["C_S"], "C_S_repo": j["asymptotic_constant_C_S (N ~ C_S X/(log X)^alpha)"],
                "counts_equal": all(rows[str(X)]["observed"] == counts[k][str(X)] for X in checkpoints if str(X) in rows),
                "first_mine_vs_repo_at_limit": (preds[k]["first"][str(checkpoints[-1])],
                                                rows.get(str(checkpoints[-1]), {}).get("pred_first_order_integral")),
                "sd2_mine_vs_repo_at_limit": (preds[k]["sd2"][str(checkpoints[-1])],
                                              rows.get(str(checkpoints[-1]), {}).get("pred_selberg_delange_2term")),
            }
        sd = d["selberg_delange"]
        cmp["selberg_delange"] = {k: {"c_repo": v["lambda0_c"], "lambda1_repo": v["lambda1"],
                                      "c_mine": cdata[int(k)]["c"] if int(k) in cdata else None,
                                      "lambda1_mine": cdata[int(k)]["lambda1"] if int(k) in cdata else None}
                                  for k, v in sd.items()}
        jf = json.load(open(f"{args.compare_dir}/erdos_joint_failures_1e8.json"))
        # L_S (Lemma-2-only count) against my Jacobi-branch counts, all X; and the full-failure
        # (N_S) correlation ratios that the Theorem 6 section quotes, recomputed from N_S.
        lmatch, lmis, nsr = 0, [], {}
        for row in jf["rows"]:
            X = str(row["X"])
            for k, v in row["sets"].items():
                if k in counts and X in counts[k]:
                    if v["lemma2_only_L_S"] == counts[k][X]:
                        lmatch += 1
                    else:
                        lmis.append((k, X, v["lemma2_only_L_S"], counts[k][X]))
            if row["X"] == checkpoints[-1]:
                Rr = row["residual"]
                for k, v in row["sets"].items():
                    ts = [int(x) for x in k.strip("{}").split(",")]
                    if len(ts) >= 2 and all("{%d}" % t in row["sets"] for t in ts):
                        nsr[k] = v["N_S"] * Rr ** (len(ts) - 1) / math.prod(row["sets"]["{%d}" % t]["N_S"] for t in ts)
        cmp["L_S_vs_my_jacobi_counts"] = {"matches": lmatch, "mismatches": lmis}
        cmp["full_failure_N_S_correlation_ratios_at_limit"] = nsr
    except Exception as e:  # comparison is optional
        cmp["error"] = repr(e)
    try:
        d2 = json.load(open(f"{args.compare_dir}/erdos_shift_character_law_1e8.json"))
        rr = {r["t"]: r for r in d2["next_shift_ranking_relative_to_{1,5}"]["rows"]}
        diffs = []
        for r in ranking:
            o = rr.get(r["t"])
            if o:
                diffs.append({"t": r["t"], "rho_mine": round(r["rho_t"], 5), "rho_repo": o["kappa=C_{1,5,t}/C_{1,5}"],
                              "exact_mine": r["exact_failures"], "exact_repo": o["exact_failure_count_among_pair"],
                              "lead_mine": r["observed_leading_among_jacobi_pair"], "lead_repo": o["observed_leading_count"],
                              "pred_mine": round(r["pred_leading_SD2"], 1), "pred_repo": o["predicted_leading_count"]})
        cmp["ranking_rows"] = diffs
        cmp["dependent_sets_count_repo"] = d2.get("dependent_sets_count")
        cmp["zero_search_repo"] = {k: v for k, v in d2["local_zero_search"].items() if k != "zero_branch_examples"}
    except Exception as e:
        cmp["error2"] = repr(e)
    out["comparison_with_repo"] = cmp
    out["runtime_seconds"] = round(time.time() - T0, 1)

    def conv(o):
        if isinstance(o, Fraction):
            return str(o)
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, (np.floating,)):
            return float(o)
        if isinstance(o, (np.bool_,)):
            return bool(o)
        if isinstance(o, tuple):
            return list(o)
        raise TypeError(type(o))
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1, default=conv)
    log(f"wrote {args.out}")


if __name__ == "__main__":
    main()
