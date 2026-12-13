#!/usr/bin/env python3
"""Independent check of Theorem 1 (shift 1), Theorem 2 (shift 3) and the
Mordell-class corollary in research/erdos_straus.md.

Written from scratch for the review of 2026-12-13.  It imports nothing from
the repository and does not use SymPy.  Primality and factorisation come from
NumPy sieves (Eratosthenes for p, smallest-prime-factor table for (p+3)/4,
(p+7)/4, (p+15)/4).

For every residual prime p < LIMIT (p = 1 mod 24 and every prime factor of
(p+3)/4 is 1 mod 3), and for s = 1 and s = 3:

  * DIRECT: x = (p+3)/4 + s, m = 4s+3, D = p*x.  Enumerate every divisor d of
    D^2 (from the factorisation of D, not of x), and accept d if d < D^2/d,
    D + d = 0 (mod m) and D + D^2/d = 0 (mod m).  This uses neither Lemma 0
    nor Lemma 1.  Every accepted solution is verified with Fraction:
    4/p == 1/x + 1/y + 1/z and x < y < z.
  * THEOREM: the factor condition of Theorem 1 / Theorem 2.
  * WITNESS: the explicit divisor t produced by each case of the written
    proof; we check t | x^2 and that d = p*t (Type II) or d = p^2*t (Type I)
    gives a verified solution.  Branch counts are reported so that one can
    see every case of the proof is exercised.

It also checks the corollary (every residual prime outside the six classes
mod 840 succeeds at s = 1 or s = 3, by the DIRECT test) and the reduction of
the six classes to pairs (p mod 5, p mod 7).

Optional extras:
  --brute-limit B : for residual p < B, decide shifts 1 and 3 by brute force
                    over y (no divisor theory at all) and compare.
  --stress-limit S: run DIRECT vs THEOREM for *all* primes p = 1 mod 8 with
                    15 < p < S (residual or not), and for primes p = 5 mod 8
                    (where x is odd), to see which hypotheses the proofs use.
                    The proof witnesses are also run on all p = 1 mod 8
                    (Theorem 1) and all p = 1 mod 24 (Theorem 2).
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np

MORDELL = {1, 121, 169, 289, 361, 529}


def prime_table(n):
    """Boolean array is_p[0..n]."""
    is_p = np.ones(n + 1, dtype=bool)
    is_p[:2] = False
    for i in range(2, math.isqrt(n) + 1):
        if is_p[i]:
            is_p[i * i :: i] = False
    return is_p


def spf_table(n):
    """Smallest prime factor table spf[0..n] (spf[k] = k for primes)."""
    spf = np.zeros(n + 1, dtype=np.int32)
    for i in range(2, math.isqrt(n) + 1):
        if spf[i] == 0:
            seg = spf[i * i :: i]
            seg[seg == 0] = i
    idx = np.nonzero(spf == 0)[0]
    spf[idx] = idx.astype(np.int32)
    return spf


def factor(n, spf):
    """Return dict prime -> exponent, using the spf table."""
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
        new = []
        pw = 1
        for _ in range(e + 1):
            for d in divs:
                new.append(d * pw)
            pw *= q
        divs = new
    return divs


def verify(p, x, y, z):
    ok = x < y < z and Fraction(4, p) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    if not ok:
        raise AssertionError(f"bad representation p={p}: {x},{y},{z}")


def direct(p, s, fac_x):
    """Decide shift s by divisor enumeration on D^2.  Returns (d, y, z) or None."""
    x = (p + 3) // 4 + s
    m = 4 * s + 3
    D = p * x
    N2 = D * D
    facD = dict(fac_x)
    facD[p] = facD.get(p, 0) + 1          # p does not divide x here, but stay general
    fac2 = {q: 2 * e for q, e in facD.items()}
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
    """Decide shift s by looping over y; no divisor theory.

    rem = 4/p - 1/x = num/den in lowest terms.  For each y with
    rem/2 <= 1/y < rem, test whether rem - 1/y = (num*y - den)/(den*y) is a
    unit fraction 1/z with z > y (integer test), then verify with Fraction.
    """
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


def thm1(fac_x):
    return any(q % 7 in (3, 5, 6) for q in fac_x)


def thm2(fac_x):
    return any(q % 15 in (7, 11, 13, 14) for q in fac_x)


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


def check_witness(p, s, t, kind, x):
    """t | x^2 and d = p t (II) or p^2 t (I) gives a verified solution."""
    m = 4 * s + 3
    if (x * x) % t:
        raise AssertionError(f"witness t={t} does not divide x^2, p={p}, s={s}")
    D = p * x
    d = p * t if kind == "II" else p * p * t
    e = D * D // d
    if (D + d) % m or (D + e) % m:
        raise AssertionError(f"witness fails congruence p={p} s={s} t={t} {kind}")
    y, z = sorted(((D + d) // m, (D + e) // m))
    verify(p, x, y, z)


def witness1(p, fac_x, branches):
    """Follow the proof of Theorem 1."""
    x = (p + 7) // 4
    assert x % 2 == 0
    if jacobi(x, 7) == -1:
        t = next(t for t in (1, 2, 4) if (t + x) % 7 == 0)
        branches[f"T1 (x/7)=-1, t={t}"] = branches.get(f"T1 (x/7)=-1, t={t}", 0) + 1
        check_witness(p, 1, t, "II", x)
    else:
        q = next(q for q in sorted(fac_x) if q % 7 in (3, 5, 6))
        t = next(t for t in (q, 2 * q, 4 * q) if t % 7 == 5)
        key = f"T1 (x/7)=+1, q={q % 7} mod 7"
        branches[key] = branches.get(key, 0) + 1
        check_witness(p, 1, t, "I", x)


def witness2(p, fac_x, branches):
    """Follow the proof of Theorem 2."""
    x = (p + 15) // 4
    assert x % 2 == 0
    Nq = [q for q in sorted(fac_x) if q % 15 in (7, 11, 13, 14)]
    good = [q for q in Nq if q % 15 in (11, 13, 14)]
    if good:
        q = good[0]
        t = next(t for t in (q, 2 * q, 4 * q) if t % 15 == 11)
        key = f"T2 some q={q % 15} mod 15 -> Type I"
        branches[key] = branches.get(key, 0) + 1
        check_witness(p, 3, t, "I", x)
        return
    q = Nq[0]
    r = p % 15
    if r == 7:
        branches["T2 all N-primes 7, p=7: t=2"] = branches.get("T2 all N-primes 7, p=7: t=2", 0) + 1
        check_witness(p, 3, 2, "II", x)
    elif r == 13:
        branches["T2 all N-primes 7, p=13: t=2q^2"] = branches.get("T2 all N-primes 7, p=13: t=2q^2", 0) + 1
        check_witness(p, 3, 2 * q * q, "II", x)
    else:
        assert r in (1, 4)
        mult = sum(fac_x[q] for q in Nq)
        assert mult % 2 == 0 and mult >= 2, (p, fac_x)
        # u = q1^2 q2 with q1 q2 | x (q1 = q2 allowed)
        if fac_x[Nq[0]] >= 2:
            u = Nq[0] ** 3
            sub = "u=q^3"
        else:
            u = Nq[0] ** 2 * Nq[1]
            sub = "u=q1^2 q2"
        key = f"T2 all N-primes 7, p={r}: t=2u ({sub})"
        branches[key] = branches.get(key, 0) + 1
        check_witness(p, 3, 2 * u, "I", x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10**7)
    ap.add_argument("--brute-limit", type=int, default=3000)
    ap.add_argument("--stress-limit", type=int, default=10**6)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    L = args.limit
    t0 = time.time()

    # --- static residue-table checks (independent recomputation) ---
    assert sorted({k * k % 7 for k in range(1, 7)}) == [1, 2, 4]
    units15 = [k for k in range(15) if math.gcd(k, 15) == 1]
    assert sorted(k for k in units15 if jacobi(k, 15) == 1) == [1, 2, 4, 8]
    assert sorted(k for k in units15 if jacobi(k, 15) == -1) == [7, 11, 13, 14]
    assert pow(4, -1, 15) == 4 and pow(4, -1, 7) == 2 and 7 ** 3 % 15 == 13
    table = {r: ((-4 * r) % 15, (-4) % 15, jacobi(r, 15)) for r in (1, 4, 7, 13)}
    assert table == {7: (2, 11, -1), 13: (8, 11, -1), 1: (11, 11, 1), 4: (14, 11, 1)}
    cos = {q: [q * k % 15 for k in (1, 2, 4)] for q in (7, 11, 13, 14)}
    assert cos == {7: [7, 14, 13], 11: [11, 7, 14], 13: [13, 11, 7], 14: [14, 13, 11]}
    pairs = sorted((c % 5, c % 7) for c in MORDELL)
    assert all(c % 24 == 1 for c in MORDELL)
    assert pairs == sorted((a, b) for a in (1, 4) for b in (1, 2, 4))
    # CRT: among classes mod 840 that are 1 mod 24 and units, the six are exactly the QR pairs
    for c in range(840):
        if c % 24 == 1 and math.gcd(c, 35) == 1:
            assert (c in MORDELL) == (c % 5 in (1, 4) and c % 7 in (1, 2, 4))

    is_p = prime_table(L)
    spf = spf_table(max(L // 4 + 16, args.stress_limit // 4 + 16))
    t_sieve = time.time() - t0

    stats = dict(residual=0, s1_ok=0, s1_fail=0, s3_ok=0, s3_fail=0,
                 mismatch1=[], mismatch3=[], cor_violations=[],
                 outside_mordell=0, both_fail=0, s1_fail_s3_ok=0,
                 repeated_factor_x1=0, repeated_factor_x3=0, brute_checked=0,
                 brute_mismatch=[], first_residual=[])
    branches = {}
    ps = np.nonzero(is_p)[0]
    ps = ps[(ps % 24) == 1]
    for p in ps.tolist():
        a = (p + 3) // 4
        fa = factor(a, spf)
        if any(q % 3 != 1 for q in fa):
            continue
        stats["residual"] += 1
        if len(stats["first_residual"]) < 15:
            stats["first_residual"].append(p)
        f1 = factor(a + 1, spf)
        f3 = factor(a + 3, spf)
        if any(e > 1 and q != 2 for q, e in f1.items()):
            stats["repeated_factor_x1"] += 1
        if any(e > 1 and q != 2 for q, e in f3.items()):
            stats["repeated_factor_x3"] += 1
        r1 = direct(p, 1, f1) is not None
        r3 = direct(p, 3, f3) is not None
        stats["s1_ok" if r1 else "s1_fail"] += 1
        stats["s3_ok" if r3 else "s3_fail"] += 1
        if r1 != thm1(f1):
            stats["mismatch1"].append(p)
        if r3 != thm2(f3):
            stats["mismatch3"].append(p)
        if thm1(f1):
            witness1(p, f1, branches)
        if thm2(f3):
            witness2(p, f3, branches)
        if not r1 and not r3:
            stats["both_fail"] += 1
        if not r1 and r3:
            stats["s1_fail_s3_ok"] += 1
        if p % 840 not in MORDELL:
            stats["outside_mordell"] += 1
            if not (r1 or r3):
                stats["cor_violations"].append(p)
        if p < args.brute_limit:
            stats["brute_checked"] += 1
            b1 = brute(p, 1) is not None
            b3 = brute(p, 3) is not None
            if (b1, b3) != (r1, r3):
                stats["brute_mismatch"].append(p)
    t_main = time.time() - t0 - t_sieve

    # --- stress: all primes p = 1 mod 8 (residual or not), and p = 5 mod 8 ---
    stress = dict(n_1mod8=0, mis1_1mod8=0, mis3_1mod8=0,
                  n_5mod8=0, mis1_5mod8=0, mis3_5mod8=0, ex_5mod8=[])
    stress_branches = {}
    S = min(args.stress_limit, L)
    for p in np.nonzero(is_p[:S])[0].tolist():
        if p <= 15 or p % 4 != 1:
            continue
        f1 = factor((p + 7) // 4, spf)
        f3 = factor((p + 15) // 4, spf)
        d1 = direct(p, 1, f1) is not None
        d3 = direct(p, 3, f3) is not None
        tag = "1mod8" if p % 8 == 1 else "5mod8"
        stress["n_" + tag] += 1
        # the written proofs need p = 1 mod 8 (Thm 1) and p = 1 mod 24 (Thm 2)
        if tag == "1mod8" and thm1(f1):
            witness1(p, f1, stress_branches)
        if p % 24 == 1 and thm2(f3):
            witness2(p, f3, stress_branches)
        if d1 != thm1(f1):
            stress["mis1_" + tag] += 1
            if tag == "5mod8" and len(stress["ex_5mod8"]) < 5:
                stress["ex_5mod8"].append((p, "s1", f1, d1))
        if d3 != thm2(f3):
            stress["mis3_" + tag] += 1
            if tag == "5mod8" and len(stress["ex_5mod8"]) < 10:
                stress["ex_5mod8"].append((p, "s3", f3, d3))
    stress["proof_branches_all_primes"] = dict(sorted(stress_branches.items()))
    t_total = time.time() - t0

    out = dict(limit=L, sieve_seconds=round(t_sieve, 1), main_seconds=round(t_main, 1),
               total_seconds=round(t_total, 1), **stats,
               proof_branches=dict(sorted(branches.items())), stress_limit=S, stress=stress)
    text = json.dumps(out, indent=1, default=str)
    print(text)
    if args.json:
        with open(args.json, "w") as fh:
            fh.write(text + "\n")
    bad = stats["mismatch1"] or stats["mismatch3"] or stats["cor_violations"] or stats["brute_mismatch"] \
        or stress["mis1_1mod8"] or stress["mis3_1mod8"]
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
