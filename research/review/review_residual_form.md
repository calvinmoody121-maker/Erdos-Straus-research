# Independent review: residual primes and the Eisenstein norm form

## Verdict

The equivalence is **correct for primes (p>3)**, with the stated coprimality condition. No counterexample or missing congruence hypothesis was found. The finite computation is supplementary; the argument is elementary algebraic number theory.

## Proof

Put (a=(p+3)/4), so (p=4a-3). For a positive integer (a) with (3\nmid a),

\[
a=U^2+UV+V^2,\qquad \gcd(U,V)=1
\]

holds for some integers (U,V) exactly when every prime divisor of (a) is (1\pmod3).

For the forward construction, use the Eisenstein integer ring in the basis
\(1,\rho\), where \(\rho=e^{\pi i/3}\); its norm is
\(N(U+V\rho)=U^2+UV+V^2\). Each rational prime \(q\equiv1\pmod3\)
splits as \(q=\pi_q\overline{\pi_q}\). If
\(a=\prod q^{e_q}\) has only such prime factors, choose one factor above
each \(q\) and set \(\alpha=\prod\pi_q^{e_q}\). Then \(N(\alpha)=a\).
The coordinates of \(\alpha\) are coprime: if a rational prime \(\ell\)
divided both, then \(\ell\mid\alpha\); since \(\ell\mid N(\alpha)=a\),
it is one of the split primes above, and both conjugate factors above
\(\ell\) would divide \(\alpha\), whereas the construction uses only one.

Conversely, suppose \(a=N(\alpha)\) with coprime coordinates. The prime
\(3\) does not divide \(a\) by hypothesis. A prime \(q\equiv2\pmod3\)
is inert in the Eisenstein integers. If it divided \(a=N(\alpha)\),
inertness would force \(q\mid\alpha\), hence \(q\) would divide both
coordinates, contrary to coprimality. Thus no prime \(2\pmod3\) divides
\(a\), and every prime divisor is (1\pmod3\). The case \(a=1\) is
included: it is the norm of \(1\), with coprime coordinates \((1,0)\).

Now apply this criterion to (a=(p+3)/4). If (p>3) is prime, then
\(p\equiv a\pmod3\), so \(3\nmid a\). In the norm direction, a primitive
norm is odd: modulo (2), (U^2+UV+V^2) is even only when both (U,V)
are even. If its prime factors are all (1\pmod3), it is also
\(1\pmod3). Therefore (p=4a-3\) is (1\pmod8) and (1\pmod3), hence
\(1\pmod{24}), and its defining factor condition makes it residual.
Conversely, a residual (p) has (3\nmid a) and all prime factors of
\(a) are (1\pmod3); the construction above gives the required coprime
\(U,V\).

## Scope and edge cases

- The restriction (p>3) is needed to ensure (3\nmid(p+3)/4). The
  equivalence is not asserted for (p=3).
- No separate 2-adic hypothesis is missing: primitivity forces the norm
  odd, and oddness gives (p\equiv1\pmod8).
- The residual condition (p\equiv1\pmod{24}) is consistent with, and in
  this prime domain follows from, the norm's oddness and its prime factors
  being (1\pmod3).
- The existing computation through (p<10^7) checks examples only; it is
  not used in the proof.
