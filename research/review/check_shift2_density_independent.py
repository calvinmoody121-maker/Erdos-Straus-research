#!/usr/bin/env python3
"""Independent check of Theorem 3 (shift 2), Lemma 3, the Type II
reformulation, Corollary 2 and the density table of Theorem 4 in
research/erdos_straus.md.

Written from scratch for the review of 2026-12-13.  Standalone: it imports
nothing from the repository (not even the reviewer's earlier script) and does
not use SymPy.  Primes come from a NumPy sieve of Eratosthenes, and
factorisations from a NumPy smallest-prime-factor table.

Parts
-----
A. Shift 2, every residual prime p < LIMIT.
   DIRECT : enumerate every divisor d of D^2 (D = p*x, x = (p+11)/4) and accept
            d if d < D^2/d, D+d = 0 and D+D^2/d = 0 (mod 11).  No Lemma 0/1.
            Every solution is verified with Fraction (4/p = 1/x+1/y+1/z,
            x < y < z).
   THEOREM: classification (a) / (b) / success, computed from the factorisation
            of x exactly as worded in the statement of Theorem 3.
   WORDS  : the "in words" version of (b), checked to give the same answer.
   WITNESS: for every success, the divisor t produced by the written proof
            (cases 1, 2, 3, and the Type I construction with S = +-3) is
            built, checked to divide x^2, to be = 8 (mod 11), and to give a
            verified solution with d = p^2 t.
   BRUTE  : for residual p < BRUTE_LIMIT, decide shift 2 by looping over y.
   Also checks: x odd, 3 | x, residual p never = 8 (mod 11), shift 2 always
   succeeds for p = 7, 10 (mod 11), Corollary 2 (min shift > 3 implies
   Mordell class and p mod 11 in {1,2,3,4,5,6,9}), smallest examples of (b).

B. Density table: residual primes, shift-1 failures (DIRECT), shifts 1 and 3
   both failing (DIRECT), cumulative at 10^5, 10^6, 10^7, 10^8 (those <= LIMIT),
   with ratios to X/(log X)^{3/2}, X/(log X)^2, X/(log X)^{5/2}.

C. Lemma 3 table: residual p < TABLE_LIMIT, shifts 1..12; every shift is
   decided by DIRECT and each failure is sorted into: fails by Lemma 2 (no
   prime factor of x with Jacobi symbol -1 mod m), by Lemma 3 only (-x and
   -1/4 both outside the subgroup G_x), or exponent failure.  Also checks the
   Type II reformulation (t | x^2, t = -x  <=>  coprime u, w | x, m | u+w) by
   brute force on every (p, s) in this range.

D. Sieve sets of Theorem 4: for every prime 7 < l < 10^5, the residues in
   Omega(l) are distinct; and for every residual p < LIMIT failing shifts 1
   and 3 and every such l < min(p, 1000), p mod l is outside Omega(l).
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction
from itertools import product

import numpy as np

MORDELL = {1, 121, 169, 289, 361, 529}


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


def direct(p, s, fac_x):
    """Divisor search on D^2; returns (d, y, z) or None."""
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
        y, z = (D + d) // m, (D + e) // m
        verify(p, x, y, z)
        return d, y, z
    return None


def brute(p, s):
    """Loop over y; no divisor theory."""
    x = (p + 3) // 4 + s
    rem = Fraction(4, p) - Fraction(1, x)
    num, den = rem.numerator, rem.denominator
    for y in range(den // num + 1, 2 * den // num + 1):
        a = num * y - den
        if a > 0 and (den * y) % a == 0:
            z = den * y // a
            if z > y > x:
                verify(p, x, y, z)
                return y, z
    return None


# --------------------------------------------------------------- Theorem 3 --
QR11 = {1, 3, 4, 5, 9}


def thm3_class(fx):
    """'a', 'b' or None (success), from the statement of Theorem 3."""
    if all(q % 11 in QR11 for q in fx):
        return "a"
    # (b): x = 3 u w, primes of w all = 1, u in {q, q', q q'} with q = 2, q' = 6
    if fx.get(3, 0) != 1:
        return None
    rest = {q: e for q, e in fx.items() if q != 3}
    w_ok = all(q % 11 in (1, 2, 6) for q in rest)
    P = sum(e for q, e in rest.items() if q % 11 == 2)
    M = sum(e for q, e in rest.items() if q % 11 == 6)
    if w_ok and P <= 1 and M <= 1 and P + M >= 1:
        return "b"
    return None


def thm3_words(fx):
    """The 'in words' reading of (b) (no 'at least one' clause), or (a)."""
    if all(q % 11 in QR11 for q in fx):
        return True
    rest = {q: e for q, e in fx.items() if q != 3}
    return (fx.get(3, 0) == 1 and all(q % 11 in (1, 2, 6) for q in rest)
            and sum(e for q, e in rest.items() if q % 11 == 2) <= 1
            and sum(e for q, e in rest.items() if q % 11 == 6) <= 1)


def thm3_witness(p, fx, branches):
    """Build the divisor t of x^2 that the proof of Theorem 3 names."""
    x = (p + 11) // 4
    q0 = next(q for q in sorted(fx) if q % 11 not in QR11)
    if fx.get(3, 0) >= 2:
        t = next(q0 * 3 ** j for j in range(5) if q0 * 3 ** j % 11 == 8)
        key = "case 1 (9 | x)"
    else:
        rs = [r for r in sorted(fx) if r != 3 and r % 11 in (3, 4, 5, 9)]
        qs = [q for q in sorted(fx) if q % 11 in (7, 8, 10)]
        if rs:
            r = rs[0]
            t = next(q0 * 3 ** j * r ** k for j in range(3) for k in range(3)
                     if q0 * 3 ** j * r ** k % 11 == 8)
            key = "case 2 (residue prime r != 3)"
        elif qs:
            q = qs[0]
            t = {7: 9 * q, 8: q, 10: 3 * q}[q % 11]
            key = f"case 3 (q = {q % 11})"
        else:
            Pp = [q for q in sorted(fx) if q % 11 == 2]
            Mp = [q for q in sorted(fx) if q % 11 == 6]
            P = sum(fx[q] for q in Pp)
            M = sum(fx[q] for q in Mp)
            if P >= 2:
                primes, j, key = Pp, 0, "last case, P>=2: S=+3, j=0"
            elif M >= 2:
                primes, j, key = Mp, 2, "last case, M>=2: S=-3, j=2"
            else:
                raise AssertionError(f"no witness but not (a)/(b): p={p} {fx}")
            need, t = 3, 3 ** j
            for q in primes:                       # total exponent 3 from x^2
                k = min(need, 2 * fx[q])
                t *= q ** k
                need -= k
            assert need == 0
    branches[key] = branches.get(key, 0) + 1
    if (x * x) % t or t % 11 != 8:
        raise AssertionError(f"witness t={t} invalid for p={p}")
    D = p * x
    d = p * p * t
    e = D * D // d
    if (D + d) % 11 or (D + e) % 11:
        raise AssertionError(f"witness congruence fails p={p}")
    y, z = sorted(((D + d) // 11, (D + e) // 11))
    verify(p, x, y, z)


# ----------------------------------------------------------------- Lemma 3 --
def subgroup(gens, m):
    G = {1}
    frontier = [1]
    while frontier:
        g = frontier.pop()
        for h in gens:
            k = g * h % m
            if k not in G:
                G.add(k)
                frontier.append(k)
    return G


def type2_reform(x, fx, m):
    """Return (exists t | x^2 with t = -x, exists coprime u, w | x with m | u+w)."""
    fac2 = {q: 2 * e for q, e in fx.items()}
    lhs = any((t + x) % m == 0 for t in divisors_from(fac2))
    divs = divisors_from(fx)
    rhs = any((u + w) % m == 0 and math.gcd(u, w) == 1 for u in divs for w in divs)
    return lhs, rhs


# ------------------------------------------------------------------- main ---
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10**8)
    ap.add_argument("--brute-limit", type=int, default=10**4)
    ap.add_argument("--table-limit", type=int, default=3 * 10**6)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    L = args.limit
    t0 = time.time()

    # static checks of the tables in the proof of Theorem 3
    ind = {pow(2, k, 11): k for k in range(10)}
    assert len(ind) == 10                                         # 2 is primitive
    assert [ind[r] for r in range(1, 11)] == [0, 1, 8, 2, 4, 9, 7, 3, 6, 5]
    iota = {r: (ind[r] % 2, ind[r] % 5) for r in range(1, 11)}
    assert [iota[r] for r in range(1, 11)] == [(0, 0), (1, 1), (0, 3), (0, 2), (0, 4),
                                                (1, 4), (1, 2), (1, 3), (0, 1), (1, 0)]
    assert {r for r in range(1, 11) if iota[r][0] == 0} == QR11
    assert pow(4, -1, 11) == 3 and (-3) % 11 == 8
    assert sorted(pow(3, j, 11) for j in range(5)) == sorted(QR11)
    assert (9 * 7) % 11 == 8 and (3 * 10) % 11 == 8
    assert {(3 - 3 * j) % 5 for j in range(3)} == {0, 2, 3}
    odd_ok = sorted(S for S in range(-9, 10) if S % 2 and S % 5 in (0, 2, 3))
    assert 1 not in odd_ok and -1 not in odd_ok and 3 in odd_ok and -3 in odd_ok
    # Cauchy-Davenport instance: {0,3,1} + {0,c,2c} = Z/5 for every c != 0
    for c in range(1, 5):
        assert {(a + b) % 5 for a in (0, 3, 1) for b in (0, c, 2 * c)} == set(range(5))

    is_p = prime_table(L)
    spf = spf_table(L // 4 + 64)
    t_sieve = time.time() - t0

    marks = [X for X in (10**5, 10**6, 10**7, 10**8, 10**9) if X <= L]
    cum = dict(res=0, f1=0, f13=0)
    density = []
    A = dict(residual=0, s2_fail=0, fail_a=0, fail_b=0, mismatch=[], words_mismatch=[],
             x_parity_or_3=[], res_8mod11=[], s2_fail_7_10=[], brute_checked=0,
             brute_mismatch=[], first_b=[], first_b_by_u={}, cor2_viol=[], minshift_gt3=0,
             minshift_gt3_mod11={})
    branches = {}
    SIEVE_L = [l for l in range(11, 1000) if is_p[l]]
    D_viol = []
    ps = np.nonzero(is_p)[0]
    ps = ps[(ps % 24) == 1].tolist()
    mi = 0
    for p in ps:
        while mi < len(marks) and p >= marks[mi]:
            density.append(dict(X=marks[mi], **cum))
            mi += 1
        a = (p + 3) // 4
        if any(q % 3 != 1 for q in factor(a, spf)):
            continue
        A["residual"] += 1
        cum["res"] += 1
        f1 = factor(a + 1, spf)
        f2 = factor(a + 2, spf)
        f3 = factor(a + 3, spf)
        x2 = a + 2
        if x2 % 2 == 0 or x2 % 3:
            A["x_parity_or_3"].append(p)
        if p % 11 == 8:
            A["res_8mod11"].append(p)
        r1 = direct(p, 1, f1) is not None
        r2 = direct(p, 2, f2) is not None
        r3 = direct(p, 3, f3) is not None
        cls = thm3_class(f2)
        if (cls is None) != r2:
            A["mismatch"].append(p)
        if thm3_words(f2) != (not r2):
            A["words_mismatch"].append(p)
        if not r2:
            A["s2_fail"] += 1
            A["fail_" + cls] += 1
            if p % 11 in (7, 10):
                A["s2_fail_7_10"].append(p)
            if cls == "b":
                if len(A["first_b"]) < 5:
                    A["first_b"].append((p, f2))
                P2 = sum(e for q, e in f2.items() if q % 11 == 2)
                M6 = sum(e for q, e in f2.items() if q % 11 == 6)
                kind = {(1, 0): "u=q (=2)", (0, 1): "u=q' (=6)", (1, 1): "u=qq'"}[(P2, M6)]
                A["first_b_by_u"].setdefault(kind, (p, f2))
        else:
            thm3_witness(p, f2, branches)
        if p < args.brute_limit:
            A["brute_checked"] += 1
            if (brute(p, 2) is not None) != r2:
                A["brute_mismatch"].append(p)
        if not r1:
            cum["f1"] += 1
        if not r1 and not r3:
            cum["f13"] += 1
            for l in SIEVE_L:
                if l >= p:
                    break
                om = {0}
                if l % 3 == 2:
                    om.add(-3 % l)
                if jacobi(l, 7) == -1:
                    om.add(-7 % l)
                if jacobi(l, 15) == -1:
                    om.add(-15 % l)
                if p % l in om:
                    D_viol.append((p, l))
        if not (r1 or r2 or r3):
            A["minshift_gt3"] += 1
            k = p % 11
            A["minshift_gt3_mod11"][k] = A["minshift_gt3_mod11"].get(k, 0) + 1
            if p % 840 not in MORDELL or k not in (1, 2, 3, 4, 5, 6, 9):
                A["cor2_viol"].append(p)
    while mi < len(marks):
        if marks[mi] <= L:
            density.append(dict(X=marks[mi], **cum))
        mi += 1
    for row in density:
        lx = math.log(row["X"])
        row["ratio_res"] = round(row["res"] / (row["X"] / lx ** 1.5), 3)
        row["ratio_f1"] = round(row["f1"] / (row["X"] / lx ** 2), 3)
        row["ratio_f13"] = round(row["f13"] / (row["X"] / lx ** 2.5), 3)
        row["pct_f1"] = round(100 * row["f1"] / row["res"], 2)
    t_A = time.time() - t0 - t_sieve

    # ---- D: distinctness of Omega(l) ----
    omega_nondistinct = []
    for l in range(11, 10**5):
        if not is_p[l]:
            continue
        cand = [0]
        if l % 3 == 2:
            cand.append(-3 % l)
        if jacobi(l, 7) == -1:
            cand.append(-7 % l)
        if jacobi(l, 15) == -1:
            cand.append(-15 % l)
        if len(set(cand)) != len(cand):
            omega_nondistinct.append(l)
    # Mertens-in-AP densities: proportion of primes in each extra condition
    pl = np.nonzero(is_p[:10**7])[0]
    pl = pl[pl > 7].tolist()
    dens = dict(l2mod3=sum(l % 3 == 2 for l in pl) / len(pl),
                nonres7=sum(jacobi(l, 7) == -1 for l in pl) / len(pl),
                jac15neg=sum(jacobi(l, 15) == -1 for l in pl) / len(pl))

    # ---- C: Lemma 3 table and Type II reformulation ----
    T = args.table_limit
    table = {s: dict(succeeds=0, lemma2=0, lemma3_only=0, exponent=0) for s in range(1, 13)}
    reform_checked = 0
    reform_mismatch = []
    nres_T = 0
    for p in ps:
        if p >= T:
            break
        a = (p + 3) // 4
        if any(q % 3 != 1 for q in factor(a, spf)):
            continue
        nres_T += 1
        for s in range(1, 13):
            m = 4 * s + 3
            x = a + s
            fx = factor(x, spf)
            ok = direct(p, s, fx) is not None
            if ok:
                table[s]["succeeds"] += 1
            elif not any(jacobi(q, m) == -1 for q in fx):
                table[s]["lemma2"] += 1
            else:
                G = subgroup([q % m for q in fx], m)
                if (-x) % m not in G and (-pow(4, -1, m)) % m not in G:
                    table[s]["lemma3_only"] += 1
                else:
                    table[s]["exponent"] += 1
            if p < 2 * 10**5:
                lhs, rhs = type2_reform(x, fx, m)
                reform_checked += 1
                if lhs != rhs:
                    reform_mismatch.append((p, s))
    t_total = time.time() - t0

    out = dict(limit=L, sieve_seconds=round(t_sieve, 1), shift2_and_density_seconds=round(t_A, 1),
               total_seconds=round(t_total, 1), shift2=A, proof_branches=dict(sorted(branches.items())),
               density_table=density, omega_checked_up_to=10**5, omega_nondistinct=omega_nondistinct,
               omega_avoidance_violations=D_viol[:20], omega_avoidance_violation_count=len(D_viol),
               prime_proportions_below_1e7=dens, lemma3_table_limit=T, lemma3_table_residual=nres_T,
               lemma3_table=table, type2_reform_checked=reform_checked,
               type2_reform_mismatch=reform_mismatch)
    text = json.dumps(out, indent=1, default=str)
    print(text)
    if args.json:
        with open(args.json, "w") as fh:
            fh.write(text + "\n")
    bad = (A["mismatch"] or A["brute_mismatch"] or A["x_parity_or_3"] or A["res_8mod11"]
           or A["s2_fail_7_10"] or A["cor2_viol"] or omega_nondistinct or D_viol or reform_mismatch)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
