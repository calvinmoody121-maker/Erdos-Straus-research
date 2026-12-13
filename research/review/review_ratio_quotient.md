# Independent review: exact ratio-set quotient theorem

## Verdict and scope

A fresh referee independently reconstructed the exact fixed-shift criterion,
the stabilizer-quotient Kneser bound, the two-prime quotient-trap corollary,
and the comparison with Dahan 2026b, Theorem 2.10(c). No counterexample was
found. The theorem and corollary are mathematically **reviewed** on their
stated domains, including composite odd moduli \(m=4s+3\). This review does
not establish priority for the general-modulus formulation or the corollary.

## Exact quotient theorem

Write \(m=4s+3\), \(x=(p+m)/4\), \(G=(\mathbb Z/m\mathbb Z)^*\), and
\[
\mathcal Q(x)=\{d_1d_2^{-1}\bmod m:d_1,d_2\mid x\}.
\]
The fixed-shift identity reduces to divisors \(t\mid x^2\) in the two
congruence classes \(t\equiv-x\) and \(t\equiv-1/4\pmod m\). Writing
\(t=d_1(x/d_2)\) shows \(t/x=d_1/d_2\in\mathcal Q(x)\). Hence the Type II
condition is \(-1\in\mathcal Q(x)\), and the Type I condition is
\(-p^{-1}\in\mathcal Q(x)\), because \(p\equiv4x\pmod m\). Since
\(\mathcal Q(x)\) is inverse-closed, the exact success criterion is
\[
\mathcal Q(x)\cap\{-1,-p,-p^{-1}\}\ne\varnothing.
\]
All residues involved are units: \(p\nmid m\), and
\(\gcd(x,m)\mid p\), so \(\gcd(x,m)=1\). This does not require \(m\) to be
prime.

If \(e_q=v_q(x)\), then
\[
\mathcal Q(x)=\prod_{q\mid x}\{q^j:-e_q\le j\le e_q\}.
\]
Let \(H=\operatorname{Stab}_G(\mathcal Q(x))\) and
\(d_q=\operatorname{ord}_{G/H}(qH)\). The quotient product has trivial
stabilizer by the definition of \(H\). Kneser's theorem in the finite
abelian group \(G/H\) gives
\[
|\mathcal Q(x)/H|\ge
1+\sum_{q\mid x}\min(2e_q,d_q-1).
\]
On failure, the \(r_H\) distinct target cosets are absent, so
\[
|\mathcal Q(x)/H|\le [G:H]-r_H,
\quad
1+\sum_{q\mid x}\min(2e_q,d_q-1)\le[G:H]-r_H.
\]
This proves the stated necessary deficit for composite as well as prime
moduli; cyclicity is not used.

## Two-prime quotient trap

For \(x=q^e r\), with distinct primes \(q,r\nmid m\), set
\(H=\langle q\bmod m\rangle<G\) and \(z=rH\). If \(2e+1\ge|H|\), the quotient
product is \(\{H,z,z^{-1}\}\). When \(\operatorname{ord}(z)\ge4\), these are
three distinct cosets and have trivial translation stabilizer: a nontrivial
stabilizer of a three-element set would have order three and make the set a
coset of a subgroup of order three, forcing \(\operatorname{ord}(z)=3\).
Thus \(H\) is the actual full-ratio-set stabilizer. If the three target
cosets are disjoint from \(\{H,z,z^{-1}\}\), the exact criterion gives
failure.

The edge cases explain the order hypothesis: order one collapses the set to
one coset; order two identifies \(z=z^{-1}\); order three makes the quotient
product a subgroup of order three with nontrivial stabilizer. Therefore the
corollary requires \(H<G\), \(\operatorname{ord}(z)\ge4\), coprimality, and
target-coset disjointness. Properness alone is not enough.

## Comparison with Dahan 2026b, Theorem 2.10(c)

On Dahan's common domain, \(n\) is a residual prime, \(m<n\) is a prime
congruent to \(3\bmod4\), and \((m/n)=-1\). Dahan's exact criterion is
\[
\mathcal Q(x)\cap\{-1,-n,-n^{-1}\}\ne\varnothing,
\qquad x=(n+m)/4.
\]
The repository condition (K) implies \(B=K\) by its Kneser bound. The
normalized Type I target belongs to \(K\), so \(B=K\) supplies a Type I
solution and hence Dahan's criterion. The converse fails:

- \(n=409\) is prime (trial division through \(19\)) and residual since
  \(n\equiv1\bmod24\) and
  \((n+3)/4=103\) is prime with \(103\equiv1\bmod3\).
- \(m=59\) is prime, \(m\equiv3\bmod4\), \(n>m\), and
  \((m/n)=(n/m)=(-4/59)=-1\).
- \(x=(n+m)/4=117=3^2\cdot13\equiv-1\bmod59\), so
  \(-1\in\mathcal Q(x)\); Dahan's exact criterion succeeds (Type II witness
  \(t=1\)).
- \(11^2\equiv3\bmod59\), while
  \((13/59)=(59/13)=(7/13)=-1\), so \(3\) is a residue and \(13\) is a
  nonresidue as used in the \(B\) computation below.
- The Jacobi kernel modulo \(59\) has order \(29\), hence its only proper
  subgroup is trivial. With \(q_0=13\), the repository product is
  \(B=\{1,3,9,27,22\}\), and its subgroup-test sum is \(4<28\). Thus (K)
  fails.

Therefore (K) is a strict sufficient subcriterion on the common domain.
Dahan's exact ratio criterion is known; this comparison does not establish
novelty for (K). Dahan's prime-domain stabilizer/three-coset consequence
overlaps the prime specialization of the quotient theorem. The broader
composite-modulus formulation and two-prime corollary have no priority claim.

## Independent checks and limitations

The referee independently checked the divisor/residue identities and the
examples \(m=19,31,63\), as well as the \((409,59)\) comparison. The
standard-library checker in this repository separately enumerates failures
below \(10^6\); it is finite implementation evidence only, not part of the
proof. No density result, finite shift cover, or infinite family of genuine
residual-prime counterexamples is established by this review.
