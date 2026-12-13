#!/usr/bin/env python3
"""Check: a prime p > 3 is residual iff p = 4(U^2+UV+V^2) - 3 with gcd(U, V) = 1.

Enumerates all coprime U >= V >= 0 with 4(U^2+UV+V^2) - 3 < LIMIT, collects the
primes produced, and compares with the residual primes below LIMIT
(is_residual_prime from erdos_shift_criterion.py). Requires SymPy.
"""
import argparse, json, math
from sympy import isprime, primerange
from research.erdos.erdos_shift_criterion import is_residual_prime

ap = argparse.ArgumentParser()
ap.add_argument("--limit", type=int, default=10**7)
lim = ap.parse_args().limit
form = set()
U = 0
while 4 * U * U - 3 < lim:
    for V in range(0, U + 1):
        p = 4 * (U * U + U * V + V * V) - 3
        if p >= lim:
            break
        if math.gcd(U, V) == 1 and p > 3 and isprime(p):
            form.add(p)
    U += 1
residual = {p for p in primerange(5, lim) if is_residual_prime(p)}
print(json.dumps({"limit": lim, "residual_primes": len(residual), "form_primes": len(form),
                  "residual_not_form": sorted(residual - form)[:20],
                  "form_not_residual": sorted(form - residual)[:20],
                  "agree": residual == form}, indent=2))
