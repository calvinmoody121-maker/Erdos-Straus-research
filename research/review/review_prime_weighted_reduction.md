# Independent review: prime-weighted reduction for $E_{\{1,5\}}$

## Verdict

The reduction from the all-residue branch is exact with the normalization below. If
\[
C(T)\ll \frac{T}{(\log T)^{3/2+\delta}},
\]
then that branch contributes
\[
N_A(X)\ll \frac{X}{(\log X)^{5/2+\delta}}.
\]
The reviewed exceptional-branch bound $N_B(X)\ll X/(\log X)^{8/3}$ gives the same exponent for $0<\delta\le 1/6$, and in general gives exponent $5/2+\min(\delta,1/6)$. The specialized Theorem 6 calculation gives $N_B(X)\ll_\epsilon X/(\log X)^{32/11-\epsilon}$, enough for every $\delta<9/22$.

The number-field identities, local roots and norm fibers below are exact. Their dimensions are local calculations; they do not prove the global estimate for $C(T)$. In norm coordinates the raw unweighted pair sieve has dimension $2$, while using the reciprocal primitive-representation multiplicity analytically remains unproved.

## Exact normalization and prime powers

For $m\in\{3,7,23\}$, let $M_m(n)$ mean every prime $q\mid n$ has Kronecker symbol $(q/m)=1$, vacuously for $n=1$. In particular $M_3(n)$ says all prime factors are $1\bmod 3$. Define
\[
C(T)=\sum_{2\le x\le T}\Lambda(4x-7)\,
1_{M_3}(x-1)1_{M_7}(x)1_{M_{23}}(x+4).
\]
The lower limit avoids the negative argument at $x=1$.

Put $Y=(X+7)/4$. For a prime term $p=4x-7$, one has
\[
x-1=(p+3)/4,\qquad x+4=(p+23)/4.
\]
If $M_3(x-1)$ holds, then $x-1$ is odd and $1\bmod3$, so $p\equiv1\bmod24$ and $p$ is residual. The shift-1 criterion identifies $M_7(x)$ exactly with shift-1 failure. The all-residue shift-5 branch is exactly $M_{23}(x+4)$; its Jacobi obstruction forces shift-5 failure. Conversely, every prime in that branch supplies these indicators. Thus the prime terms of $C(Y)$ are exactly the all-residue branch, weighted by $\log p$.

Writing their total prime-power contribution as $P_A(Y)$ gives
\[
C(Y)=W_A(X)+P_A(Y),\qquad
0\le P_A(Y)\le \sum_{\substack{q^k\le4Y\\k\ge2}}\log q
\ll \sqrt{Y}(\log Y)^2.
\]
This is negligible at every fixed logarithmic scale. For an upper bound on $W_A$, it suffices that $C(Y)\ge W_A(X)$.

To remove the prime weight, split at $p=\sqrt X$. There are at most $\sqrt X$ primes below that threshold, and above it $\log p\ge\frac12\log X$. Hence
\[
N_A(X)\le \sqrt X+\frac{2W_A(X)}{\log X}
\ll \frac{X}{(\log X)^{5/2+\delta}}.
\]
The small-prime split is needed before dividing by $\log X$.

## The nonresidue/exponent branch

In the complement of the all-residue shift-5 branch, shift 1 still requires $M_7(x_1)$. The reviewed pair proposition and Theorem 5 give a nonresidue factor modulo $23$ and $\Omega_{23}(x_5)\le10$. This is contained in the Theorem 6 assignment with shift 1 of type (A) and shift 5 of type (B). Its reviewed bound is
\[
N_B(X)\ll X/(\log X)^{8/3}.
\]
Thus this bound alone supports the same target exponent $5/2+\delta$ when $\delta\le1/6$; for all $\delta>0$ it supports $5/2+\min(\delta,1/6)$.

For this assignment the sharper sieve calculation has
\[
\kappa=1+\tfrac12+\tfrac12+\left(1-\frac2{23-1}\right)=\frac{32}{11}
\]
and a factor at most $(\log\log X)^{11}$. Absorbing that factor gives
$N_B(X)\ll_\epsilon X/(\log X)^{32/11-\epsilon}$ for every fixed $\epsilon>0$. This supports the target for $\delta<9/22$; it does not give the endpoint from this bound alone.

## Theorem 6: retained and discarded information

The proof retains the simultaneous local forbidden residues from the prime form, residuality and every shift. It counts their joint intersection by CRT, rather than multiplying single-shift estimates. In the exceptional branch it records each exceptional sieve prime, its CRT class, and the bounded number of such primes. It also uses that no sieve prime $\ell>L>4\max m_s$ can divide two distinct forms; for shifts 1 and 5, the fixed difference gives $\gcd(x_1,x_5)\mid4$.

The proof coarsens other information. It sieves only through $z=X^\eta$, counts a superset in the exceptional branch without requiring the exact nonresidue or quotient-target avoidance, and does not use quotient orders, stabilizers, target cosets, or compatibility between the factor progressions of $x_1$ and $x_5=x_1+4$. The cutoff also leaves the small shared factors and exact 2-adic data unused. It is therefore inaccurate to say the proof forgets all cross-shift information: it retains the joint local conditions and large-prime disjointness, but not the global quotient compatibility.

## Number-field and norm-form correction

### Reciprocity and splitting field — exact

With Kronecker symbols, for every prime $q$,
\[
(q/7)=(-7/q),\qquad (q/23)=(-23/q),\qquad (q/3)=(-3/q).
\]
For odd primes away from the respective ramified prime these are quadratic reciprocity for fundamental discriminants $-7,-23,-3$. At $q=2$, both sides of the first two equalities are $+1$, and both sides of the equality for $3$ are $-1$; at each ramified prime both sides are zero. Thus $M_m$ requires every factor to split in $\mathbb Q(\sqrt{-m})$, excluding ramified factors.

The square classes $-3,-7,-23$ are independent: each nonempty product has odd valuation at at least one of $3,7,23$. Therefore
\[
K=\mathbb Q(\sqrt{-3},\sqrt{-7},\sqrt{-23})
\]
has degree $8$ and Galois group $(C_2)^3$. Chebotarev gives each of the eight sign patterns density $1/8$; each inertness indicator consequently has prime average $1/2$. These field and density statements are exact. Using them in an asymptotic sieve requires the relevant prime-distribution input.

### Local roots in $x=x_1$ — exact counts, formal dimensions

Write $p=4x-7$, so $x-1=(p+3)/4$ and $x+4=(p+23)/4$. At an unramified prime $\ell$, forbidden roots from the factor conditions are
\[
x=1\ \ (\chi_{-3}(\ell)=-1),\qquad
x=0\ \ (\chi_{-7}(\ell)=-1),\qquad
x=-4\ \ (\chi_{-23}(\ell)=-1).
\]
These are distinct for $\ell>5$. The prime root $x=7/4$ is distinct from them for $\ell>23$. Thus the unweighted prime sieve has local root count
\[
1+I_{-3}(\ell)+I_{-7}(\ell)+I_{-23}(\ell),
\]
with prime average $5/2$. In $C(T)$ the von Mangoldt weight already supplies primality, so the factor-sieve root count is just $I_{-3}+I_{-7}+I_{-23}$, with average $3/2$. These are local dimensions, not global estimates.

There is no local obstruction: $x=2$ gives $p=1$, $x-1=1$, $x=2$, and $x+4=6$. The factors $2$ and $3$ split in the fields where they are tested. This also checks positivity at the small and ramified primes. In norm coordinates the same witness is the primitive pair $(U,V)=(1,0)$ with $F=1$.

### Norm fibers, targets and dimension — exact local calculation

For residual primes put
\[
F(U,V)=U^2+UV+V^2=(p+3)/4.
\]
Then $p=4F-3$, $x_1=F+1$, and $x_5=F+5$. The forbidden norm targets are
\[
F=3/4\quad(p\equiv0),\qquad F=-1\quad(\ell\text{ inert in }\mathbb Q(\sqrt{-7})),\qquad
F=-5\quad(\ell\text{ inert in }\mathbb Q(\sqrt{-23})).
\]
For $\ell>23$ they are distinct and nonzero.

Let $\chi_{-3}(\ell)=(-3/\ell)$. For $t\ne0$, the fiber $F=t\bmod\ell$ has $\ell-1$ points when $\ell$ splits in $\mathbb Q(\sqrt{-3})$, and $\ell+1$ when it is inert. In the split case choose coordinates with $F=XY$; in the inert case use the norm map $\mathbb F_{\ell^2}^{*}\to\mathbb F_\ell^{*}$, whose kernel has size $\ell+1$. The zero fiber has $2\ell-1$ points in the split case and one in the inert case. Equivalently, the nonzero fiber size is $\ell-\chi_{-3}(\ell)$.

For $\ell>23$, the active forbidden fibers are disjoint and avoid $(0,0)$. Their union has size
\[
\rho(\ell)=\bigl(1+I_{-7}(\ell)+I_{-23}(\ell)\bigr)
\bigl(\ell-\chi_{-3}(\ell)\bigr).
\]
Among primitive pairs modulo $\ell$, the admissible count is $\ell^2-1-\rho(\ell)>0$; $F=1$ is a witness. Moreover,
\[
\frac{\rho(\ell)}{\ell^2}
=\frac{1+I_{-7}(\ell)+I_{-23}(\ell)}{\ell}+O(\ell^{-2}).
\]
Chebotarev makes the first coefficient average $2$. Hence the unweighted pair sieve, including the prime form $4F-3$, has dimension $2$. If primality is supplied by a $\Lambda$ weight, only the two shifted splitting conditions remain as local sieve roots in pair coordinates. This does not by itself prove a bound for $C(T)$.

### Primitive representation multiplicity — exact identity, analytic use unproved

For a positive integer $F$ with $3\nmid F$, the number of coprime ordered integer pairs $(U,V)$ with norm $F$ is
\[
r_{\rm prim}(F)=
\begin{cases}
6\,2^{\omega(F)},&\text{if every }q\mid F\text{ satisfies }q\equiv1\pmod3,\\
0,&\text{otherwise.}
\end{cases}
\]
In the Eisenstein integers, each such prime splits as $q=\pi\bar\pi$. Primitivity forces its full exponent onto exactly one of $\pi,\bar\pi$, giving two choices per distinct prime; the six units give the factor $6$. An inert prime cannot divide a primitive norm, and $3$ is excluded here. The formula includes $F=1$.

Thus counting each such $F$ once requires the exact weight $(6\,2^{\omega(F)})^{-1}$. The identity is proved, but any claim that this reciprocal weight supplies an additional half-power of $\log T$ in the simultaneous prime/splitting sieve is heuristic absent a weighted distribution or equivalent estimate. The local calculations above establish admissibility and dimensions; they do not establish
$C(T)\ll T/(\log T)^{3/2+\delta}$. That remains the analytic input to prove.
