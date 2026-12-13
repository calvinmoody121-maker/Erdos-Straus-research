# Independent review: a shift-7 local success family

## Verdict: PROVED

For every residual prime (p>31) with (p\equiv1\pmod{16}) and
(p\bmod31\in-H), where
\(H=\langle2\rangle=\{1,2,4,8,16\}\subset(\mathbb Z/31\mathbb Z)^*\),
shift (7) succeeds.

## Proof

Set (x_7=(p+31)/4) and (m=31=4\cdot7+3). Since
(p\equiv1\pmod{16}), write (p=16k+1); then
(x_7=4(k+2)), so (e_2=v_2(x_7)\ge2). Also (m<p). The fixed-shift
criterion applies: (gcd(x_7,31)=1), since any common divisor divides
(4x_7-31=p), while (p) is a prime greater than (31).

The exact ratio set factors as
\[
\mathcal Q(x_7)=\prod_{q\mid x_7}\{q^j:-v_q(x_7)\le j\le v_q(x_7)\}
\subseteq(\mathbb Z/31\mathbb Z)^*.
\]
The element (2) has order (5) modulo (31). Since (e_2\ge2), its
factor progression contains (2^{-2},2^{-1},1,2,2^2), which is exactly
(H). Taking exponent zero from every other factor progression shows
(H\subseteq\mathcal Q(x_7)). The condition (p\bmod31\in-H) gives
(-p\bmod31\in H\subseteq\mathcal Q(x_7)). By the reviewed exact
fixed-shift criterion, meeting any one of ({-1,-p,-p^{-1}}) implies
success. Hence shift (7) succeeds.

No Jacobi-kernel assumption on (H) is needed: the criterion uses the full
unit group and full divisor-ratio set. The argument does not claim that
these congruence hypotheses are necessary for shift-7 success.
