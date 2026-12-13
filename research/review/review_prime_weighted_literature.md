# Literature review: the prime-weighted triple support correlation

## Scope and verdict

Let

\[
C(X)=\sum_{2\le x\le X}\Lambda(4x-7)\,
  1_{M_3}(x-1)1_{M_7}(x)1_{M_{23}}(x+4),
\]

where every prime factor of an integer in \(M_3\) is \(1\bmod 3\), every prime factor of an integer in \(M_7\) has Legendre symbol \((q/7)=1\), and every prime factor of an integer in \(M_{23}\) has \((q/23)=1\). The relevant terms have \(p=4x-7>31\); ramified and small primes are finite local factors.

**The sieve gives the reviewed baseline, not the requested improvement.** A one-variable upper-bound sieve of dimension \(5/2\) gives

\[
\#\{x\le X:4x-7\text{ prime},\ x-1\in M_3,\ x\in M_7,\ x+4\in M_{23}\}
 \ll \frac{X}{(\log X)^{5/2}},
\qquad
C(X)\ll \frac{X}{(\log X)^{3/2}}.
\]

These are exactly the existing \(5/2\) pair exponent and its weighted normalization. They give no \(\delta>0\), no smaller-order estimate, and no verified \(\log\log X\) saving. If FHRSS Proposition 3.8 is assumed, the residual-prime lower bound \(R(X)\gg X/(\log X)^{3/2}\) makes the simultaneous-failure proportion \(O(1/\log X)\); that is a relative-density consequence of the baseline, not an improved pair count. Proposition 3.8 does not impose either translated support condition \(M_7(F+1)\) or \(M_{23}(F+5)\).

I found no theorem in the sources checked that states an asymptotic or a strict improvement for this exact prime-weighted correlation. That is a bounded literature-search finding, not proof that no such result exists or that the correlation is open. The sieve below verifies the baseline and its local dimension; it does not settle the requested improvement.

## Exact sieve majorant

For a prime \(q>23\), the four linear forms

\[
4x-7,\quad x-1,\quad x,\quad x+4
\]

have distinct roots modulo \(q\). Remove the following residue classes:

\[
\Omega(q)=\{7\cdot 4^{-1}\}\ \cup\
 \begin{cases}\{1\},&q\equiv2\pmod3,\\\varnothing,&q\equiv1\pmod3,\end{cases}
 \cup\begin{cases}\{0\},&(q/7)=-1,\\\varnothing,&(q/7)=1,\end{cases}
 \cup\begin{cases}\{-4\},&(q/23)=-1,\\\varnothing,&(q/23)=1.\end{cases}
\]

The first class removes a small prime divisor of \(4x-7\); the other classes remove a forbidden prime divisor of one of the three shifted factors. For \(q>23\), \(|\Omega(q)|=1+1_{q\equiv2(3)}+1_{(q/7)=-1}+1_{(q/23)=-1}\). The prime number theorem in the fixed progressions modulo \(3,7,23\) gives

\[
\sum_{q\le z}\frac{|\Omega(q)|}{q}
 =\left(1+\frac12+\frac12+\frac12\right)\log\log z+O(1)
 =\frac52\log\log z+O(1),
\]

so the sieve product is \(V(z)=\prod_{23<q\le z}(1-|\Omega(q)|/q)\asymp(\log z)^{-5/2}\). The classes at \(q\le23\) are handled separately; omitting their restrictions only enlarges the sifted set and changes constants, not the logarithmic exponent.

For squarefree \(d\), the number of \(x\le X\) in the removed classes modulo \(d\) is \(X\omega(d)/d+O(\omega(d))\), with \(\omega(q)=|\Omega(q)|\). The beta/upper-bound sieve (for example, Friedlander–Iwaniec, *Opera de Cribro*, Theorem 11.13) applies with sieve dimension \(\kappa=5/2\); take sieve level \(D=X^\theta\) and \(z=D^{1/s}\), with fixed sufficiently large \(s\). The progression-counting remainders are negligible, giving at most \(X V(z)\ll X/(\log X)^{5/2}\) sifted integers.

Every relevant prime value larger than \(z\) belongs to this sifted set. Prime powers in \(\Lambda(4x-7)\) contribute \(O(\sqrt X\log X)\). Bounding each remaining von Mangoldt weight by \(O(\log X)\) proves the displayed bound for \(C(X)\). This argument is a direct upper majorant: it does not assume independence of the three support events and does not try to sieve from below.

## Nair–Tenenbaum and Henriot

The exact semigroup indicators are nonnegative multiplicative functions. Up to finite ramified-prime choices, their prime values are Frobenian: they select split primes in the quadratic fields \(\mathbb Q(\sqrt{-3})\), \(\mathbb Q(\sqrt{-7})\), and \(\mathbb Q(\sqrt{-23})\), respectively. Each allowed prime set has density \(1/2\). Selberg–Delange/Wirsing therefore gives

\[
\sum_{n\le Y}1_{M_j}(n)\asymp \frac{Y}{\sqrt{\log Y}},
\qquad
\sum_{n\le Y}\frac{1_{M_j}(n)}n\ll(\log Y)^{1/2},
\]

with local constants depending on the exceptional primes.

* **Nair–Tenenbaum (1998), Theorem 1 and Corollary 3.** Their short-sum majorant handles products \(\prod_j f_j(Q_j(n))\) for nonnegative multiplicative \(f_j\) in the stated growth class, with the logarithmic factor arising from the local root count of \(\prod_jQ_j\). Corollary 3 requires pairwise-coprime polynomial factors and no fixed prime divisor. It does not itself include a prime weight.

  There is a useful exact reduction for the unweighted support intersection. Since every prime factor of \(x-1\in M_3\) is 1 modulo 3, \(x-1\equiv1\pmod3\); and since 2 is forbidden in \(M_3\), \(x-1\) is odd. Hence \(x=6z+2\). The support product becomes

  \[
  f_3(6z+1)f_7(3z+1)f_{23}(z+1),
  \]

  because \(x=2(3z+1)\) and \(x+4=6(z+1)\), with 2 allowed in \(M_7,M_{23}\) and 3 allowed in \(M_{23}\). The linear polynomials \(6z+1,3z+1,z+1\) are pairwise coprime and their product has no fixed prime divisor. Nair–Tenenbaum Corollary 3, together with the three harmonic-sum bounds above and \(\prod_{q\le X}(1-\rho(q)/q)\asymp(\log X)^{-3}\), yields the support-only estimate \(\ll X/(\log X)^{3/2}\). Multiplying trivially by \(\log X\) gives only \(C(X)\ll X/(\log X)^{1/2}\); it does not exploit primality of \(4x-7\), so the joint sieve above is stronger.

* **Henriot (2012), Theorems 5 and 7.** Theorem 5 is the Nair–Tenenbaum multivariable upper bound with discriminant dependence made uniform; Theorem 7 is its prime-variable version, bounding \(\sum_{T<p\le T+Y}F(|Q_1(p)|,\ldots,|Q_k(p)|)\) by a prime-density factor, a polynomial-root product, and a weighted mean of \(F\). The three indicators here fit the multiplicative growth class. On the prime side, write \(p=4x-7=24z+1\). For such \(p\), support is equivalent, after the fixed 2- and 3-adic adjustments, to Frobenian multiplicative indicators at \(p+3,p+7,p+23\): \(p+3=4(6z+1)\), \(p+7=8(3z+1)\), and \(p+23=24(z+1)\). The factor 2 is harmless in the last two supports, the fixed factor 4 is removed from the first, and 3 is allowed in the third. The theorem’s shape is consistent with the same baseline exponent \(Y/(\log Y)^{5/2}\) for prime count, and hence \(C(X)\ll X/(\log X)^{3/2}\); this does not improve Theorem 6.

  This is a close fit, but the printed Theorem 7 is stated without the extra fixed progression \(p\equiv1\pmod{24}\). Applying it here requires the standard fixed-modulus progression/local-factor version; I treat that as an adaptation, not as a literal one-line substitution. The direct sieve derivation above avoids this qualification.

## Frobenian correlations and shifted-convolution methods

* **Loughran–Matthiesen (2022 preprint; published in JEMS 26 (2024)), Theorem 1.9.** This gives an asymptotic for products of Frobenian multiplicative functions evaluated at linear forms whose nonconstant parts are pairwise linearly independent. It is a strong result for intersections of Frobenian supports, but the forms \(x-1,x,x+4\) are parallel, so its independence hypothesis fails. It also has no \(\Lambda(4x-7)\) prime weight. It therefore does not evaluate \(C(X)\).

* **Klurman (2017), Theorem 1.3 and its multipoint extension.** These give correlation formulas under pretentiousness hypotheses (finite distance to suitable character/twist models). Our indicators are zero on a positive-density set of primes, so their pretentious distances diverge; the hypotheses do not fit. Again, there is no prime weight in the result.

* **Drappeau–Topacogullari (2018/2020), Theorem 1.1, and Fouvry–Tenenbaum (2021), Theorems 1.5/1.8.** Drappeau–Topacogullari obtain full expansions for \(\sum_{n\le x}f(n)\tau(n-1)\) when \(f\) is periodic on primes. Fouvry–Tenenbaum prove Bombieri–Vinogradov-type distribution for a single multiplicative function periodic on primes and use it for Titchmarsh-type divisor correlations and related applications. The three \(f_j\) here do satisfy the relevant prime-periodicity/growth conditions individually. These theorems do not give the joint correlation \(\Lambda(12y+1)f_3(3y+1)f_7(3y+2)f_{23}(y+2)\): that has a prime linear form and three shifted multiplicative factors. Adapting their dispersion/Type I–II machinery may be a route to sharper formulas, but no cited theorem provides that estimate as stated.

* **Hughes (2026 preprint), Theorems 1–3, 5, and 7.** The newly posted preprint [*Two-point Chowla and multiplicative functions at shifted primes*](https://arxiv.org/abs/2612.15815) is relevant to a one-shift prime-weight question. Its Theorem 3 states, for fixed \(a\ge1\), \(\nu\ne0\), \(0<\eta<1/2\), and multiplicative \(|f|\le1\),

  \[
  \sum_{p\le x}(\log p)f(ap+\nu)
  =\sum_{n\le x}\Lambda_w(n)f(an+\nu)
  +O_{\eta,a,\nu}(x(\log x)^{-1/2+\eta}),
  \]

  for \((\log x)^{B_0}\le w\le \exp((\log x)^{1/2})\), with absolute \(B_0\). Theorem 5 allows \(|f|\le d_C\) for fixed \(C\), replacing the error exponent by \(C(1/2+\eta)-1\). Theorem 7 gives a smaller multiplicative majorant \(F\le d_C\) version, subject to its explicit lower bound on prime-harmonic mass in every interval \((y,y']\). These results compare primes against a Cramér-model sifted-integer sum for **one** multiplicative function at **one** affine shift. In our variables, setting \(p=4x-7\) gives \(p\equiv1\pmod4\) and support conditions at \((p+3)/4,(p+7)/4,(p+23)/4\). Even after absorbing the fixed powers of 2 into the local definitions, the weight is a product of three different shifted multiplicative functions, together with a prime progression. Theorem 3 does not state this multi-shift or progression-weighted comparison, and Theorems 1–2 are unweighted integer correlations of two functions, with at least one function taking value \(-1\) on all sufficiently large primes. Thus no direct substitution proves an asymptotic or sharper estimate for \(C(X)\). Also, Theorem 3 is uniform over arbitrary multiplicative \(f\); its Proposition 4 shows that the comparison error can be at least of size \(x\log\log x/\log x\) for a function chosen adversarially, so the theorem alone does not imply a power-saving asymptotic for a specified shifted support correlation. The upper sieve above supplies only the existing baseline bound.

The standard Titchmarsh divisor problem and its bilinear/dispersion proofs treat divisor functions or coefficients with a usable convolution expansion. The indicators \(1_{M_j}\) have Euler products with square-root singularities and are not a fixed divisor-function coefficient. A decomposition and Type I/II estimates would be needed to pass from those results to this simultaneous shifted support weight. The upper sieve gives the baseline without that decomposition but does not deliver a saving beyond it.

## FHRSS Proposition 3.8: independent parameter and scope audit

The source is Fuchs–Hsu–Rickards–Schindler–Stange, [*Primes represented by shifted quadratic forms: on primitivity and congruence classes*](https://arxiv.org/abs/2504.20289), Proposition 3.8. In the paper’s notation, \(S_{\rm sq}(N)\) counts primes \(p\le N\) for which \(n=(p-A)/B\) is squarefree outside \(\{2,3\}\), avoids the specified large powers \(2^5\) and \(3^3\), is primitively represented by a form in the genus, and satisfies the chosen prime progression. Proposition 3.8 gives \(S_{\rm sq}(N)\gg N/(\log N)^{3/2}\) under its ambient primitive-form hypotheses and the stated arithmetic/local conditions.

For the residual-prime application, take

\[
f(U,V)=U^2+UV+V^2,\quad D=-3,\quad A=-3,\quad B=4,
\quad \bar m=1,\quad \ell=1.
\]

The form is primitive and positive definite, its leading coefficient is 1 and is coprime to \(2D\); \(\gcd(A,B)=1\); \(2\mid AB\); and all progression conditions are trivial for modulus 1. The local-admissibility exception in FHRSS Lemma 4.1 does not apply because \(2\mid AB\). For discriminant \(-3\), the class number is one, so the genus contains only \(f\). The already-reviewed Eisenstein-norm equivalence then places every counted prime \(p>3\) in the residual set: a primitive norm has no factor \(q\equiv2\pmod3\), and the prime relation rules out 3 in \((p+3)/4\). Thus this substitution supplies a valid lower bound for the residual-prime denominator, modulo the FHRSS proposition.

It supplies **no estimate** for the numerator \(C(X)\). Proposition 3.8 restricts the factorization of \(F=(p+3)/4\), but says nothing about simultaneous factor restrictions on \(F+1\) and \(F+5\). After the norm substitution \(F=U^2+UV+V^2\), these become the translated values \(F+1,F+5\); they are not conditions in Proposition 3.8. The proposition is useful only for the denominator in the ratio argument. This audits the substitution and inclusion in the counted residual set; it is not an independent reconstruction of FHRSS’s half-dimensional sieve proof.

## Conjectural threshold

For the existing baseline bound, no conjecture is needed: the standard upper-bound sieve and prime distribution in fixed residue classes reproduce it. They do not yield a strict saving beyond the baseline. With the FHRSS residual lower bound, the baseline gives the \(1/\log X\) simultaneous-failure proportion.

A sufficient conditional input for a positive saving is precisely \(C(X)\ll X/(\log X)^{3/2+\delta}\); together with the reviewed branch bound, it implies the improved pair estimate stated in the reduction report. This is the missing estimate itself, not a standard named conjecture. In the opposite direction, a natural multi-shift Frobenian-support Hardy–Littlewood conjecture predicts a positive local constant and order \(C(X)\asymp X/(\log X)^{3/2}\), equivalently pair count of order \(X/(\log X)^{5/2}\). Classical Bateman–Horn alone addresses prime values of fixed polynomials, not factorization restrictions on their translates; Elliott–Halberstam for primes alone also does not supply this three-shift correlation. No recognized standard assumption was found that implies a strict saving here.

## Primary references

1. M. Nair and G. Tenenbaum, “Short sums of certain arithmetic functions,” *Acta Mathematica* 180 (1998), 119–144, Theorem 1 and Corollary 3. [Author PDF](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf).
2. K. Henriot, “Nair–Tenenbaum bounds uniform with respect to the discriminant,” *Mathematical Proceedings of the Cambridge Philosophical Society* 152 (2012), 405–424, Theorems 5 and 7. [arXiv:1102.1643](https://arxiv.org/abs/1102.1643).
3. D. Loughran and L. Matthiesen, “Frobenian multiplicative functions and rational points in fibrations,” *Journal of the European Mathematical Society* 26 (2024), Theorem 1.9. [arXiv:1904.12845](https://arxiv.org/abs/1904.12845).
4. O. Klurman, “Correlations of multiplicative functions and applications,” *Compositio Mathematica* 153 (2017), Theorem 1.3. [arXiv:1603.08453](https://arxiv.org/abs/1603.08453).
5. S. Drappeau and B. Topacogullari, “Combinatorial identities and Titchmarsh’s divisor problem for multiplicative functions,” Theorem 1.1. [arXiv:1807.09569](https://arxiv.org/abs/1807.09569).
6. E. Fouvry and G. Tenenbaum, “Multiplicative functions in large arithmetic progressions and applications,” *Annals of Mathematics* 194 (2021), Theorems 1.5 and 1.8. [arXiv:2004.04766](https://arxiv.org/abs/2004.04766).
7. E. Fuchs, C. Hsu, J. Rickards, D. Schindler, and K. E. Stange, “Primes represented by shifted quadratic forms: on primitivity and congruence classes,” Proposition 3.8 and Lemma 4.1. [arXiv:2504.20289](https://arxiv.org/abs/2504.20289).
8. J. Friedlander and H. Iwaniec, *Opera de Cribro*, AMS Colloquium Publications 57 (2010), Chapter 11, especially Theorem 11.13 (dimension-\(\kappa\) upper-bound sieve).
9. S. D. Hughes, “Two-point Chowla and multiplicative functions at shifted primes,” arXiv:2612.15815v1 (submitted 9 December 2026), Theorems 1–3, 5, 7, Proposition 4. [arXiv](https://arxiv.org/abs/2612.15815).
