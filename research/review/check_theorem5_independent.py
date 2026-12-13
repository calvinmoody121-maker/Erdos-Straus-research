#!/usr/bin/env python3
"""Independent check of Theorem 5 (safe-prime shifts) in research/erdos_straus.md.

Written from scratch for the review of 2026-12-13.  Standalone: no imports
from the repository, no SymPy.  NumPy sieves for primality and factorisation.

For every residual prime p < LIMIT and every shift s <= SMAX with m = 4s+3
prime and m < p:

  * DIRECT  : decide shift s by enumerating every divisor d of D^2 (D = p x)
              and testing D+d = 0 and D+D^2/d = 0 (mod m); every solution is
              verified with Fraction.
  * HYP     : x has a quadratic-nonresidue prime factor and Omega_m(x) >= r,
              where m = 2r+1 and Omega_m counts prime factors (with
              multiplicity) that are not +-1 mod m.
  * For safe m (r prime) and every x with a nonresidue factor q0 (any
    Omega_m), the set R of residues of the proof's restricted divisors
        e_{q0} odd in [1, 2v-1], other nonresidues even in [0, 2v],
        residues arbitrary in [0, 2v]
    is computed exactly (as a set of residues mod m).  We check that R lies in
    the nonresidue coset, that |R| >= min(r, 1 + sum(len_q - 1)) with the
    progression lengths stated in the proof (Cauchy-Davenport bound), and,
    when HYP holds, that -1/4 is in R and DIRECT succeeds.
  * For non-safe prime m, we list every p where HYP holds but DIRECT fails.
  * Also: largest Omega_m(x) among failures with a nonresidue factor, per m.
  * The two m = 31 examples are recomputed from scratch.
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np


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


def factor_trial(n):
    out, q = {}, 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def divisors_from(fac):
    divs = [1]
    for q, e in fac.items():
        divs = [d * q ** k for k in range(e + 1) for d in divs]
    return divs


def is_prime_small(n):
    return n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))


def verify(p, x, y, z):
    if not (x < y < z and Fraction(4, p) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)):
        raise AssertionError(f"bad representation p={p}: {x},{y},{z}")


def direct(p, s, fac_x):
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


def legendre(a, m):
    a %= m
    return 0 if a == 0 else (1 if pow(a, (m - 1) // 2, m) == 1 else -1)


def restricted_set(fx, m, q0):
    """Residues of the divisors used in the proof of Theorem 5; also the
    Cauchy-Davenport bound computed from the stated progression lengths."""
    r = (m - 1) // 2
    R = {1}
    excess = 0
    for q, v in fx.items():
        qr = q % m
        if q == q0:
            exps = range(1, 2 * v, 2)                  # length v
        elif legendre(qr, m) == -1:
            exps = range(0, 2 * v + 1, 2)              # length v+1
        else:
            exps = range(0, 2 * v + 1)                 # length 2v+1
        if qr not in (1, m - 1):                       # c_q != 0
            excess += len(exps) - 1
        R = {a * pow(qr, e, m) % m for a in R for e in exps}
    return R, min(r, 1 + excess)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=3 * 10**7)
    ap.add_argument("--smax", type=int, default=30)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    L = args.limit
    t0 = time.time()

    # The m = 31 examples, from scratch (trial division, no sieve)
    ex31 = []
    for p in (11730913, 22740961):
        a = (p + 3) // 4
        fa = factor_trial(a)
        x = a + 7
        fx = factor_trial(x)
        nonres = [q for q in fx if legendre(q, 31) == -1]
        om = sum(e for q, e in fx.items() if q % 31 not in (1, 30))
        ex31.append(dict(p=p, prime=is_prime_small(p), p_mod_24=p % 24,
                         a_factors=fa, residual=all(q % 3 == 1 for q in fa),
                         x=x, x_factors=fx, nonres_factors={q: q % 31 for q in nonres},
                         Omega31=om, order_of_2_mod_31=next(k for k in range(1, 31) if pow(2, k, 31) == 1),
                         shift7_direct=direct(p, 7, fx)))

    is_p = prime_table(L)
    spf = spf_table(L // 4 + 4 * args.smax + 16)
    ms = [4 * s + 3 for s in range(1, args.smax + 1) if is_prime_small(4 * s + 3)]
    safe = [m for m in ms if is_prime_small((m - 1) // 2)]
    stats = {m: dict(safe=m in safe, tested=0, hyp=0, hyp_fail=[], nonres_fail=0,
                     max_omega_fail_with_nonres=0, cd_violations=0, R_coset_violations=0,
                     target_not_in_R=0) for m in ms}
    nres = 0
    nres_ge124 = 0
    ps = np.nonzero(is_p)[0]
    ps = ps[(ps % 24) == 1].tolist()
    for p in ps:
        a = (p + 3) // 4
        if any(q % 3 != 1 for q in factor(a, spf)):
            continue
        nres += 1
        if p >= 124:
            nres_ge124 += 1
        for m in ms:
            if m >= p:
                continue
            s = (m - 3) // 4
            r = (m - 1) // 2
            st = stats[m]
            st["tested"] += 1
            fx = factor(a + s, spf)
            nonres = [q for q in sorted(fx) if legendre(q, m) == -1]
            om = sum(e for q, e in fx.items() if q % m not in (1, m - 1))
            hyp = bool(nonres) and om >= r
            ok = direct(p, s, fx) is not None
            if nonres and not ok:
                st["nonres_fail"] += 1
                st["max_omega_fail_with_nonres"] = max(st["max_omega_fail_with_nonres"], om)
            if hyp:
                st["hyp"] += 1
                if not ok:
                    st["hyp_fail"].append(dict(p=p, x_factors=fx, Omega=om))
            if st["safe"] and nonres:
                R, bound = restricted_set(fx, m, nonres[0])
                if any(legendre(t, m) != -1 for t in R):
                    st["R_coset_violations"] += 1
                if len(R) < bound:
                    st["cd_violations"] += 1
                if hyp and (-pow(4, -1, m)) % m not in R:
                    st["target_not_in_R"] += 1
    t_total = time.time() - t0

    out = dict(limit=L, smax=args.smax, seconds=round(t_total, 1), residual=nres,
               residual_ge_124=nres_ge124, safe_m=safe,
               nonsafe_m=[m for m in ms if m not in safe], m31_examples=ex31,
               per_m={str(m): v for m, v in stats.items()})
    text = json.dumps(out, indent=1, default=str)
    print(text)
    if args.json:
        with open(args.json, "w") as fh:
            fh.write(text + "\n")
    bad = any(stats[m]["hyp_fail"] or stats[m]["cd_violations"] or stats[m]["R_coset_violations"]
              or stats[m]["target_not_in_R"] for m in safe)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
