# Independent review: infinitely many obstruction moduli

## Verdict and exact scope

**PROVED HERE — REVIEWED:** infinitely many prime moduli
\(m\equiv7\pmod{24}\) support the \(\langle2\rangle\)-subgroup mechanism and
the construction gives factorization-level shift traps. This does **not**
prove infinitely many residual-prime counterexamples to a shift.

## Chebotarev construction

Set
\[
E=\mathbb Q(\zeta_{24}),\qquad
F=\mathbb Q(\zeta_3,\sqrt[3]{2}).
\]
The field \(E\) is abelian of degree \(8\). The splitting field \(F\) of
\(T^3-2\) has Galois group \(S_3\), degree \(6\), and maximal abelian
subextension \(\mathbb Q(\zeta_3)\). Thus
\[
E\cap F=\mathbb Q(\zeta_3),\qquad [EF:\mathbb Q]=24.
\]
The automorphism \(7\in\operatorname{Gal}(E/\mathbb Q)\) acts trivially on
\(\mathbb Q(\zeta_3)\), as does the identity on \(F\). They therefore define a
compatible automorphism of \(EF/\mathbb Q\). Chebotarev gives infinitely many
unramified primes \(m\) with this Frobenius: \(m\equiv7\pmod{24}\) and \(m\)
splits completely in \(F\). Hence \(2\) is both a square and a cube modulo
\(m\). Since \((\mathbb Z/m\mathbb Z)^*\) is cyclic and \(6\mid m-1\), \(2\)
is a sixth power.

Let \(K\) be the quadratic-residue subgroup and \(H=\langle2\rangle\). Then
\[
|K|=(m-1)/2,\qquad |H|=\operatorname{ord}_m(2)\mid(m-1)/6,
\]
so \([K:H]\ge3\) and \(H<K\).

## Factorization-level trap

Choose \(k\in K\setminus H\), set \(T=-1/4\), and choose a prime
\(q_0\equiv Tk^{-1}\pmod m\). This residue class is a unit. The quadratic
character of \(T\) is \(-1\), so \(q_0\) is a nonresidue, while
\(q_0^{-1}T=k\notin H\).

Choose \(e\) with \(2e+1\ge\operatorname{ord}_m(2)\), and let
\(x=2^e q_0\). The \(2\)-progression fills \(H\), so the restricted Type I
product is \(H\) and misses \(k\). In the full ratio quotient,
\[
q_0H=-k^{-1}H,\qquad
\overline{\mathcal Q}(x)=\{H,-k^{-1}H,-kH\}.
\]
Because \(K/H\) has odd order and \(kH\ne H\), its inverse \(k^{-1}H\) is
distinct from \(kH\). Also \(-1\notin K\). The target cosets are
\[
\{-H,-pH,-p^{-1}H\}=\{-H,k^{-1}H,kH\},
\]
where \(p=4\cdot2^e q_0-m\), and are disjoint from the quotient product.
Thus the factorization-level fixed-shift targets are all missed.

For fixed \(m,k,e\), the Chinese remainder theorem supplies a unit class
modulo \(6m\) imposing both \(q_0\equiv Tk^{-1}\pmod m\) and
\(p=4\cdot2^e q_0-m\equiv1\pmod{24}\). Dirichlet gives infinitely many
prime \(q_0\) in this class. It guarantees the prime factor \(q_0\), not the
primality of \(p\).

## Boundary of the result

To obtain genuine residual-prime examples one still needs \(p\) prime and
\[
\frac{p+3}{4}=2^e q_0-s
\]
to have every prime factor congruent to \(1\pmod3\). Dirichlet proves the two
linear forms prime separately, not simultaneously; Chebotarev does not
address this prime-pair or residuality requirement. No infinite family of
genuine residual-prime counterexamples is claimed.

Dependencies are Chebotarev's density theorem, Dirichlet's theorem on primes
in arithmetic progressions, CRT, and standard facts about cyclic finite
fields and the \(S_3\) splitting field of \(T^3-2\). The review found no
hidden field-intersection or local-admissibility obstruction in the
factorization-level construction.
