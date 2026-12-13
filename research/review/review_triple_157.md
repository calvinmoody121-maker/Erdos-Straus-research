# Independent review: exact criterion for (E_{\{1,5,7\}})

## Verdict: PROVED — REVIEWED (direct consequence of reviewed results)

Let (p>31) be residual, and put
\[
x_1=(p+7)/4,\qquad x_5=(p+23)/4,\qquad x_7=(p+31)/4.
\]
For (m\in\{7,23,31\}), write
\[
\mathcal Q_m(x)=\{d_1d_2^{-1}\bmod m:d_1,d_2\mid x\}.
\]
Then (p\in E_{\{1,5,7\}}) if and only if all three conditions hold:

1. Every prime factor of (x_1) is a quadratic residue modulo (7).
2. \(\mathcal Q_{23}(x_5)\cap\{-1,-p,-p^{-1}\}=\varnothing\).
3. \(\mathcal Q_{31}(x_7)\cap\{-1,-p,-p^{-1}\}=\varnothing\).

For each modulus, all residues are taken in its unit group. Indeed,

\[
4x_s=p+(4s+3),
\]

so any common divisor of (x_s) and (m_s=4s+3\le31) divides (p);
since (p>31) is prime, \(\gcd(x_s,m_s)=1\). Also (m_s<p), as
required by the fixed-shift criterion.

The reviewed exact quotient criterion says shift (s) succeeds exactly
when \(\mathcal Q_{m_s}(x_s)\) meets
\(\{-1,-p,-p^{-1}\}\). Thus conditions 2 and 3 are exactly the failures
of shifts 5 and 7. The reviewed exact shift-1 theorem says shift 1 succeeds
exactly when some prime factor of (x_1) is a nonresidue modulo 7;
because these factors are units modulo 7, its failure is exactly condition
1. Their conjunction is therefore equivalent to membership in
\(E_{\{1,5,7\}}\).

## Shift-5 branch restriction

Since (23=2\cdot11+1) is a safe prime, the reviewed safe-prime theorem
implies that shift-5 failure has one of two necessary forms:

- every prime factor of (x_5) is a quadratic residue modulo 23; or
- (x_5) has a nonresidue factor modulo 23 and
  \(\Omega_{23}(x_5)\le10\), with prime factors counted with
  multiplicity and \(\Omega_{23}\) counting factors not congruent to
  \(\pm1\pmod{23}\).

So condition 2 may equivalently be stated as this disjunction **together
with** exact quotient-target avoidance. The disjunction alone is only
necessary, not sufficient, for shift-5 failure.

Under condition 1, the reviewed \(\{1,5\}\) proposition also gives
\(\mathcal Q_7(x_1)=\langle2\rangle\), since (x_1) is even, and
\(\gcd(x_1,x_5)=\gcd(x_1,4)\in\{2,4\}\). These are consequences, not
additional hypotheses needed for the exact triple criterion.

## Local-family elimination: PROVED — REVIEWED

If additionally (p\equiv1\pmod{16}), write (p=16k+1). Then
\(x_7=4(k+2)\), so (v_2(x_7)\ge2\). Modulo 31, 2 has order 5 and
\(H=\langle2\rangle=\{1,2,4,8,16\}\). The symmetric ratio progression
\(\{2^j:-v_2(x_7)\le j\le v_2(x_7)\}\) therefore contains (H).
Choosing exponent zero from all other prime-factor progressions shows
\(H\subseteq\mathcal Q_{31}(x_7)\). If (p\bmod31\in-H), then
\(-p\in H\), so the exact criterion gives shift-7 success. Hence no such
(p) belongs to (E_{\{1,5,7\}}). In residue notation,
\(-H=\{30,29,27,23,15\}\pmod{31}\).

This eliminates one local family only; it does not classify the remaining
triple failures or prove that shifts 1, 5, and 7 are incompatible.
