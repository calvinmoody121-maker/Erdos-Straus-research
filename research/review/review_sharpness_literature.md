# Referee report: sharpness of $N_{\{1,5\}}(X)\asymp X/(\log X)^{5/2}$ and the prime-weighted shifted-support literature

Scope: the four tasks in the sharpness brief. Hughes (arXiv:2612.15815), FHRSS (arXiv:2504.20289), Iwaniec (Acta Arith. 21, 1972), Elsholtz–Tao, Nath–Xie, Freiberg–Kurlberg–Rosenzweig, Matomäki–Radziwiłł–Tao, Jiang–Lau–Lü, Lü–Wang–Wu and Kimmel–Kuperberg were read from the PDFs or abstract pages named below. Anything not read directly is marked **COULD NOT ACCESS** or "cited via …". This report changes no other repository file.

Notation, as in `erdos_straus.md` §"Prime-weighted correlation behind the pair bound". $M_d$ is the set of $n\ge1$ all of whose prime factors $q$ satisfy $(q/d)=1$, for $d=3,7,23$. In particular the ramified prime $d$ is excluded. The pair target is
$$
C(T)=\sum_{2\le x\le T}\Lambda(4x-7)\,1_{M_3}(x-1)\,1_{M_7}(x)\,1_{M_{23}}(x+4),
$$
equivalently $\Lambda(p)\,f_0(p+3)f_1(p+7)f_2(p+23)$ in the variable $p=4x-7$. Here $L=\log x$.

## Summary

| # | Finding | Status |
|---|---|---|
| S1 | Hughes's prime-weighted theorems (Thms 3, 5, 7) treat **one** multiplicative function at **one** affine shift of the prime. The step that fails for our product is the bilinear (amplifier + Cauchy) step. After the amplifier factors one form as $a\cdot h$, every further multiplicative factor depends on $a$ and does not drop out under Cauchy's inequality. Hughes says this himself in Remark 43: "three or more correlated factors remain out of reach, because after Cauchy's inequality a further factor depends on $a$." The obstruction is a **genuinely higher-order correlation of several multiplicative functions** (parallel linear forms). It is not parity, uniformity, level of distribution or pretentiousness. | PROVED — REVIEWED (reading of the source) |
| S2 | Hughes Theorem 7 (with $\delta=1/2$) plus a routine analogue of his Lemma 18 gives an **asymptotic for the residual-prime count**: $R(X)\sim c_R\,X/(\log X)^{3/2}$, with $c_R=\tfrac34K_3\prod_{q\equiv2(3),q\ge5}\bigl(1-(q-1)^{-2}\bigr)\approx0.2075$. Numerically $R(X)/(c_R\int\cdots)=1.02$–$1.04$ for $X=10^5$–$10^8$. The same normalization reproduces Hughes's own Corollary 8 constant (Jiang–Lau–Lü and Iwaniec's corrected Motohashi constant). | CONDITIONAL (unrefereed preprint; Lemma 18 analogue sketched, not written out) |
| S3 | FHRSS Proposition 3.8: **VALID AS FAR AS CHECKED.** No gap found. There is one notational overload, and the $Z$-dependence of the constants is left implicit; I checked that it works. | VALID AS FAR AS CHECKED |
| S4 | **New sourcing observation.** For our parameters ($D=-3$, $B=4$, $A=-3$, class number 1), the lower bound $R(X)\gg X/(\log X)^{3/2}$ already follows from **Iwaniec 1972, Theorem 1, (1.1)**. Its $S_1$ counts primes $p=B\varphi(\xi,\eta)+A$ with $(\xi,\eta)=1$, $\varphi$ in the genus. The constant $\Omega_{A,B,D}$ of (4.8) is positive because the pair $d=1$, $L=1$ is admissible. Corollary 3 could therefore rest on a refereed 1972 theorem rather than on the unrefereed FHRSS preprint. | PROVED in a refereed source; specialization checked here; Iwaniec's proof not reconstructed |
| S5 | Singular-series test for the triple. A positive-singular-series model gives $C(T)\sim\mathfrak S K_3K_7K_{23}\,T/(\log T)^{3/2}$ with $\mathfrak S K_3K_7K_{23}\approx0.6965$. Integrated against $1/\log(4x)$ it predicts 369, 2332 and 15891 all-residue (Jacobi-forced) pair failures below $10^6,10^7,10^8$. The direct counts are 335, 2256 and 15936, ratios 0.907, 0.967 and 1.003. These match the repo's `jacobi-forced` count 15936. | HEURISTIC + COMPUTED |
| S6 | No published theorem gives an asymptotic, or even an order-of-magnitude lower bound, for primes $p$ with two or more shifted values in Frobenian multiplicative sets. The closest results are Nath–Xie (one sums-of-two-squares shift plus one almost-prime shift, lower bound $\gg x/(\log x)^{5/2}$) and Friedlander–Iwaniec's hyperbolic PNT ($r$-weights at two shifts, order of magnitude under EH). | OPEN (bounded search) |
| S7 | No standard named conjecture (Bateman–Horn, Dickson, Schinzel H, EH, GEH, Elliott, Chowla) is known to imply $C(T)\sim S\,T/(\log T)^{3/2}$. The minimal sufficient input is a prime-weighted Frobenian Hardy–Littlewood conjecture. Published conjectures of this shape cover only one shift with a prime weight (Motohashi/Iwaniec; MRT Conjecture 1.1(iii) for $d_k$), or several shifts **without** the prime weight (Freiberg–Kurlberg–Rosenzweig Conjecture 1.1). | OPEN / HEURISTIC |

## Task 1. Hughes, *Two-point Chowla and multiplicative functions at shifted primes* (arXiv:2612.15815v1)

**Access.** I read the full PDF (45 pp., v1 of 9 Dec 2026, unrefereed). Theorem and remark numbers below are from that PDF.

### 1.1 What is proved (exact statements)

In the paper's notation, $\Lambda_w(n)=\prod_{q\le w}\frac q{q-1}1_{q\nmid n}$ is the Cramér/presieved model. Here $\mathbb D$ is the closed unit disc.

- **Theorem 1** (unweighted two-point). Fix $0<\eta<1/2$ and integers $a_1,a_2\ge1$, $b_1,b_2$ with $a_1b_2\ne a_2b_1$. Let $f,g:\mathbb N\to\mathbb D$ be multiplicative with $g(p)=-1$ for all $p>\exp(L^{1-\eta})$. Then $\sum_{n\le x}g(a_1n+b_1)f(a_2n+b_2)\ll xL^{-1/2+\eta}$.
- **Theorem 2.** The same bound with $xL^{-1+\eta}$, when **both** $f,g$ equal $-1$ on large primes.
- **Theorem 3** (prime-weighted, one shift). There is an absolute $B_0$ such that, for $0<\eta<1/2$, $a\ge1$, $\nu\ne0$, every multiplicative $f:\mathbb N\to\mathbb D$, and $L^{B_0}\le w\le\exp(L^{1/2})$,
$$\sum_{p\le x}(\log p)f(ap+\nu)=\sum_{n\le x}\Lambda_w(n)f(an+\nu)+O_{\eta,a,\nu}(xL^{-1/2+\eta}).$$
- **Proposition 4.** The error in Theorem 3 cannot be $o(x/L)$ uniformly in $f$. Some $f=f_{x,w}$ gives a discrepancy $\gg x(\log L)/L$; the paper calls this "a uniform form of the parity obstruction". It does not limit the error for a specified $f$.
- **Theorem 5.** The same as Theorems 1 and 3 for $|f|\le d_C$, with exponent $C(1/2+\eta)-1$.
- **Theorem 7** (sparse majorant). Let $0\le F\le d_C$ be multiplicative, and let $0\le\delta\le C$ satisfy (1.1): $\sum_{y<q\le y'}F(q)/q\ge\delta\log\frac{\log y'}{\log y}-E_0$ for all $2\le y<y'\le x$. Then Theorems 1 and 3 hold for every multiplicative $|f|\le F$, with error $xL^{-1-\delta/2+\eta}\exp\bigl(\sum_{q\le x}F(q)/q\bigr)$.
- **Corollary 8.** For fixed $\nu\ne0$: $\#\{p\le x: p+\nu=\square+\square\}=C_\nu x(\log x)^{-3/2}\bigl(1+O((\log x)^{-1/4+\eta})\bigr)$, where
$$C_\nu=\tfrac1{\sqrt2}\prod_{q\equiv3(4)}(1-q^{-2})^{-1/2}\prod_{q\equiv3(4),q\nmid\nu}\Bigl(1-\tfrac1{q(q-1)}\Bigr)\prod_{q\equiv3(4),q\mid\nu}\Bigl(1+\tfrac1q\Bigr).$$
- **Theorem 12** (the form in which the method actually works). For the band sets $A_T$, $\sum_h\bigl|\sum_{a\in A_T}\xi(a)(\Lambda-\Lambda_w)(ah-\nu)\bigr|\ll xL^{-A}$, and the same for $g$ of Möbius type.

**Proof architecture** (§§2–10). Lemma 14 is the band/amplifier identity. On $N$ with $\varpi(N)\ge K_0$ marked bands, it writes $f(N)F_T(N)=\sum_{ah=N,\,a\in A_T}f(a)\,f(h)\rho_T(h)$, which is the bilinear form (2.1) with $\xi=f|_{A_T}$ and $\gamma=f\rho_T$. Estimate (2.2), $\sum_{x<n\le2x}(\Lambda-\Lambda_w)(n)\mathcal F(an+\nu)\ll xL^{-A}$ uniformly in $\xi,\gamma$, is proved in §3 (Type I sums; only conductors $\le L^{O(1)}$ survive and are matched by $\Lambda_w$) and §8 (bilinear estimate, Theorem 28, via the Lü–Wang–Wu determinant/moment method of §§4–7). The cofactor coefficient $\gamma(h)$ is arbitrary and disappears under Cauchy's inequality in $h$; this is listed among the new points (4) and (7) on p. 6. Integers with $\varpi(N)<K_0$ are bounded absolutely by a sieve (Lemma 16, Pollack's bound). This is the source of the $L^{-1/2}$ (Remark 41) and, for sparse $F$, of the $L^{-\delta/2}$ saving in Theorem 7. Lemma 18 evaluates the model $\sum\Lambda_w(n)f(n+\nu)$ for $f\in\{z^\Omega,\mu,\mu1_{P^->Z_0},b\}$ by Selberg–Delange with characters of conductor $\le L^{O(1)}$ and Siegel's theorem, so the constants are ineffective (Remark 46).

### 1.2 Translation into our notation

| Hughes | Ours (one shift) | Ours (pair target) |
|---|---|---|
| prime variable $p$, weight $\log p$ | $p=4x-7$, weight $\Lambda(4x-7)$ | same |
| $a=1$, $\nu$ | $\nu=3$ (shift-0 / residual), $\nu=7$ (shift 1), $\nu=23$ (shift 5) | three shifts $\nu\in\{3,7,23\}$ at once |
| $f$ multiplicative, $\lvert f\rvert\le F$ | $f_0(n)=1[v_2(n)=2]\cdot1_{M_3}(n/4)$; $f_1(n)=1[v_2(n)\ge2]\,1_{M_7}(n/2^{v_2(n)})$; $f_2(n)=1[v_2(n)\ge2]\,1_{M_{23}}(\cdot)$ with 3 allowed (each is multiplicative, $0\le f_i\le1$) | product $f_0(p+3)f_1(p+7)f_2(p+23)$: **not** of the form $f(ap+\nu)$ |
| $F$, $\delta$ in (1.1) | $F=$ indicator of the semigroup generated by $2$ and the primes with $(q/d)=1$; $\delta=1/2$ (Mertens in progressions mod $d$, absolute $E_0$) | — |
| $\Lambda_w$ | presieved prime model with $w\in[L^{B_0},\exp L^{1/2}]$ | — |

The $x$-variable support $x-1\in M_3$ is exactly $f_0(p+3)=1$. Indeed $M_3$ consists of odd numbers $\equiv1\pmod3$, which forces $p\equiv1\pmod{24}$, so $\sum_{p\le X}f_0(p+3)=R(X)$, the residual-prime count. Note that $1_{M_d}(x)$ with $x=(p+\nu)/4$ needs the 2-adic factor inside $f$. This is legitimate because $f$ may be any multiplicative function, but it means the one-shift theorem is applied to $f(p+\nu)$ with $a=1$, not to $(p+\nu)/4$.

### 1.3 Exactly which step fails for $\Lambda(L(n))f_1(n-1)f_2(n)f_3(n+4)$

Proof of Theorem 3 (pp. 8–9) applies the amplifier to the single form $N=ap+\nu$ and obtains
$$\sum_p(\Lambda-\Lambda_w)(p)\sum_{ah=ap+\nu}\xi(a)\gamma(h),$$
which is (2.2), a Type I/bilinear sum in $(a,h)$ with $\gamma$ free. Try the same with three forms: amplify $p+3=ah$. The other two factors become $f_1(ah+4)f_2(ah+20)$. These depend jointly on $a$ and $h$, so they cannot be absorbed into the free cofactor coefficient $\gamma(h)$. After Cauchy–Schwarz in $h$ they survive as an $a$-dependent weight inside the $a$-sum. The determinant/moment method of §§4–8 (Theorem 28) is built for coefficients $\xi(a)$ multiplicative on the band primes and an arbitrary $\gamma(h)$. It has no slot for a factor $\Phi(a,h)$. Hughes states this limit verbatim in **Remark 43**: "Also, three or more correlated factors remain out of reach, because after Cauchy's inequality a further factor depends on $a$."

The prime weight counts as one of the correlated factors. So even the **two-function** prime sums needed for single shifts *within the residual set*, $\sum_p\log p\,f_0(p+3)f_1(p+7)$ (that is, $N_{\{1\}}$ among residual primes), are already out of reach. Only $f_0$ alone ($R(X)$) or $f_1$ alone (primes with $(p+7)/4\in M_7$, without residuality) fit Theorem 7.

A second point: Theorem 2 does apply the amplifier at two forms in sequence, but only for the **unweighted** sum, and only because the function at the other form is of Möbius type ($g(p)=-1$ on large primes; see new point (6), p. 6). Our supports are $\{0,1\}$-valued and vanish on half the primes. So Theorems 1 and 2 do not even give the unweighted two-point support correlation $\sum_n1_{M_7}(n)1_{M_{23}}(n+4)$, nor the classical $\sum_n b(n)b(n+1)$.

**Classification.**

| Candidate | Verdict |
|---|---|
| technical | No. It is structural: it is the shape of the bilinear form. |
| uniformity | No. Theorem 3 is already uniform in $f$. |
| distribution level | No. Only conductors $\le L^{O(1)}$ enter the model (point (4), p. 6). |
| **genuinely higher-order correlation / multiple multiplicative functions** | **Yes.** Four parallel affine forms ($p$, $p+3$, $p+7$, $p+23$) carry four correlated non-trivial factors. In Green–Tao terms, parallel forms have infinite Cauchy–Schwarz complexity; that is also why Loughran–Matthiesen Theorem 1.9 needs pairwise non-parallel forms. |
| parity | Not the binding obstruction here. Proposition 4's uniform parity barrier is at scale $x(\log L)/L$ uniformly over **all** $f$. For a specified sparse $F$, Theorem 7 beats it (Corollary 8 has main term $xL^{-1/2}$ and error $xL^{-3/4+\eta}$). Parity would re-enter for a lower-bound *sieve* approach (Task 4). |
| pretentiousness | No. Hughes needs no non-pretentiousness hypothesis, unlike Klurman and Tao–Teräväinen. Our indicators have divergent pretentious distance, which would rule out those other frameworks anyway. |

**What an extension would need.** I see no plausible modification of the amplifier argument. Two theorems would be needed, and both are open as far as I found.

* **(T1) Multi-shift transfer.** For fixed distinct $h_1,h_2,h_3$ and multiplicative $0\le f_i\le F_i$ with $F_i$ Frobenian of prime density $\delta_i$:
$$\sum_{p\le x}\log p\prod_{i=1}^3f_i(p+h_i)=\sum_{n\le x}\Lambda_w(n)\prod_{i=1}^3f_i(n+h_i)+o\bigl(x\,L^{\sum_i(\delta_i-1)}\bigr).$$
The size required is $o(xL^{-3/2})$ for $\delta_i=1/2$. Size is not the issue: by analogy with Theorem 7, an amplifier on one form would save $L^{-1/4}$ relative to the trivial majorant. The issue is the $a$-dependence.
* **(T2) Model evaluation.** $\sum_{n\le x}\Lambda_w(n)\prod f_i(n+h_i)=(\mathfrak S+o(1))\,x\prod_iK_iL^{\delta_i-1}$. This is a presieved **unweighted** three-point Frobenian correlation at parallel forms. Even its $k=2$ indicator case (e.g. $n,n+1$ both sums of two squares) has, in the sources checked, only order-of-magnitude results and conjectures (Task 3). Hughes's Lemma 18 handles one function only.

Status: **OPEN**. (T1) alone, with (T2) replaced by an upper bound, would recover the existing order but would not decide sharpness.

### 1.4 One-shift asymptotic: the residual-prime constant

**Hughes gives an explicit Cramér-model constant for one shift, Corollary 8.** In our setting, take $f=f_0$, $\nu=3$, $a=1$, and $F=1_{\langle2,\;q\equiv1(3)\rangle}$. Then (1.1) holds with $\delta=1/2$ and an absolute $E_0$, and $\exp(\sum_{q\le x}F(q)/q)\asymp L^{1/2}$. Theorem 7 gives
$$\sum_{p\le x}(\log p)f_0(p+3)=\sum_{n\le x}\Lambda_w(n)f_0(n+3)+O(xL^{-3/4+\eta}).$$
The main term is of size $xL^{-1/2}$. To evaluate the model one needs the analogue of Lemma 18 for $f_0$. In that proof the Dirichlet series $L(s,\psi\chi)^{1/2}L(s,\psi\chi\chi_{-4})^{1/2}\times(\text{holomorphic in }\Re s\ge3/4)$ becomes $L(s,\psi\chi)^{1/2}L(s,\psi\chi\chi_{-3})^{1/2}\times(\text{holomorphic})$. The non-principality argument goes through because $\mathfrak r=\operatorname{rad}(2\nu)=6$ contains the conductor 3 of $\chi_{-3}$. I checked this structurally; it is not written out in Hughes. The local computation in the proof of Corollary 8 then gives the constant below.

**Constant.** For residual primes,
$$
R(X)\sim c_R\frac{X}{(\log X)^{3/2}},\qquad
c_R=\frac34\,K_3\prod_{\substack{q\equiv2\ (3)\\ q\ge5}}\Bigl(1-\frac1{(q-1)^2}\Bigr),
$$
$$
K_3=\frac1{\sqrt\pi}\Bigl[\tfrac23\,L(1,\chi_{-3})\prod_{q\equiv2\ (3)}(1-q^{-2})\Bigr]^{1/2},\qquad L(1,\chi_{-3})=\frac{\pi}{3\sqrt3}.
$$
Here $K_3\approx0.30122$ is the Selberg–Delange constant: $\#\{m\le Y:m\in M_3\}\sim K_3Y/\sqrt{\log Y}$. The local factors are:

| Prime | Factor | Reason |
|---|---|---|
| $q=2$ | $2$ | $P(v_2(p+3)=2\mid p\text{ odd})=1/4$ against $1/8$ for random $n$ |
| $q=3$ | $3/2$ | |
| $q\equiv2\pmod3$, $q\ge5$ | $q(q-2)/(q-1)^2$ | |
| $q\equiv1\pmod3$ | $1$ | |

The $1/4$ comes from $p+3=4m$. Numerically $c_R\approx0.20749$.

The same local-ratio recipe reproduces Hughes's $C_\nu$ exactly. Taking $\nu=-1$ gives $\kappa_{\rm LR}\prod_{q\equiv3(4)}(1-\frac1{q(q-1)})$, Jiang–Lau–Lü's constant (arXiv:2611.12467, abstract). It also matches Iwaniec 1972, p. 204: "the factor 3/2 occurring in [Motohashi's conjectured] asymptotic formula should be replaced by $1/\sqrt2$."

**Numerical check (COMPUTED, not a proof).** Use the repo counts $R(X)=606,4540,35750,289372$ for $X=10^5,\dots,10^8$. Let $I_1=\int_3^X(\log t)^{-3/2}dt$ and $I_2=\int_3^X[(\log t)^{-3/2}-\tfrac12(\log t)^{-5/2}]dt$; the latter is the partial summation of $c_RX/\sqrt{\log X}$.

| $X$ | $R/(c_RI_1)$ | $R/(c_RI_2)$ |
|---|---|---|
| $10^5$ | 0.972 | 1.022 |
| $10^6$ | 0.989 | 1.030 |
| $10^7$ | 1.003 | 1.037 |
| $10^8$ | 1.007 | 1.037 |

For comparison, Hughes's $C_{\pm1}$ against $\#\{p:p\pm1=\square+\square\}$ with the same $I_2$ normalization gives ratios 1.098, 1.085 and 1.073 at $10^6$, $10^7$ and $10^8$ (my computation). Iwaniec/Motohashi's original $3/2$ gives about 0.51. Both families therefore show the same $O(1/\log X)$-type drift. The one-shift singular-series normalization used in the repo's heuristics is consistent.

Status of $R(X)\sim c_RX/(\log X)^{3/2}$: **CONDITIONAL** on Hughes Theorem 7 (unrefereed; its determinant-method sources [15], [25] are also unrefereed. [15] is Lü–Wang–Wu, arXiv:2610.20242. [25] is *The Poisson–Dirichlet law for prime predecessors*, a manuscript from the openai/math collection; see [review_openai_math_collection.md](review_openai_math_collection.md). Even so, Hughes reproves the steps he uses and reports Lean-checked formal statements under listed literature hypotheses) and on the Lemma 18 analogue above.

## Task 2. FHRSS Proposition 3.8 (arXiv:2504.20289v1, 28 Apr 2025)

**Citation.** E. Fuchs, C. Hsu, J. Rickards, D. Schindler, K. E. Stange, *Primes represented by shifted quadratic forms: on primitivity and congruence classes*, arXiv:2504.20289. I read the full PDF (18 pp.). I also read parts of Iwaniec, *Primes of the type $\varphi(x,y)+A$ where $\varphi$ is a quadratic form*, Acta Arith. 21 (1972) 203–234, DOI 10.4064/aa-21-1-203-234, from the scanned PDF at matwbn.icm.edu.pl: pp. 203–205 and 228–231 only.

**Statement.** Proposition 3.8 assumes $\gcd(A,B)=1$, $\gcd(l,m)=1$, $\gcd(m,2DB)=1$, $\gcd(l-A,m)=1$, and $2\mid AB$ or $D\not\equiv5\pmod8$. It concludes $S_{\rm sq}(N)\gg N/(\log N)^{3/2}$. Here $S_{\rm sq}$ counts primes $p\le N$, $p\equiv l\ (m)$, such that $(p-A)/B$ is squarefree outside $\{2,3\}$, $2^5\nmid$, $3^3\nmid$, and $(p-A)/B$ is primitively represented by the genus $R_f$.

### Proof trace

| Step | Content | Inputs | Check |
|---|---|---|---|
| 1 | Lemma 3.1: $S_{\rm sq}(N)\ge S_1(N,Z)-\sum_{Z\le d\ll N^{1/2}}S_2(N,d)-O(1)$ | Theorem 2.4 (= Iwaniec Thm 3, local criterion) | **Checked.** If $n$ is counted by $S_1$ but not $S_{\rm sq}$, some $q^2\mid n$ with $q\ge Z$. Primes $q<Z$ dividing $A$ force $p\mid A$; those dividing $m$ are excluded by $\gcd(l-A,m)=1$; all others lie in $\Pi_{Z,D,A}$, whose prime factors include those of $B$. Then $n/q^2$ is still genus-representable because $\bar q^2\equiv1\ (8)$ and the admissible sets are stable under unit squares. |
| 2 | Lemma 3.2: $\sum_{Z\le d}S_2(N,d)\ll N(\log N)^{-3/2}Z^{-1+\epsilon}+N(\log N)^{-2}$ | Iwaniec Thm 1, (1.3) (upper bound for $S_2(N,\varphi,Bd^2,A)$) | **Checked against Iwaniec p. 204.** (1.3) is $\ll N/(\varphi(B)(\log N)^{3/2})+O(N\log^{-5}N)$, and "the constants implicit in the symbols $O$, $\ll$ depend only on $\varphi$ and $A$", so it is uniform in $B$, as FHRSS need. Applying it with $B\to Bd^2$ needs $\gcd(A,Bd^2)=1$, which FHRSS secure by treating $\gcd(d,A)>1$ trivially. The tail $d>(\log N)^3$ uses the trivial $N/d^2$. |
| 3 | §3.3, (3.2): rewrite $S_1$ as $\sum_{d,L}\#\{m\in\mathcal M:q\mid m\Rightarrow q\in P\}$ over admissible $(d,L)$ with $2\mid ABd$ and $\gcd(QBd,BdL+A)=1$ | Theorem 2.4; Lemma 4.1 (existence of such $(d,L)$) | **Checked.** Excluded pairs force $p\mid2D$ (or $p=2$ when $2\nmid ABd$), so $O(1)$ primes. The decomposition $n=dm$ is unique. |
| 4 | §3.4: level of distribution, $\lvert\mathcal M_\varrho\rvert=\operatorname{Li}N\cdot\frac{1}{\varphi(QBdm)\varphi_{QBdm}(\varrho)}\prod(\dots)+R_\varrho$ via Möbius over $\varrho_1\mid D_1$ | prime counts in progressions to moduli $QBd\varrho m\cdot O(1)$ | **Checked** (the algebra of the product, including $(1-\frac1{p-1})=(1-\frac1{(p-1)^2})(1-\frac1p)$). The remainder is summed with Bombieri–Vinogradov at level $y=\sqrt N/(\lvert QBdD\Pi m\rvert(\log N)^U)$. This is standard. |
| 5 | §3.5: Iwaniec Thm 5 (half-dimensional lower sieve), sifting by inert primes $P$, $(k(D)/p)=-1$, with dimension condition (3.4) | Iwaniec 1972 Thm 5, Lemmata 4.1–4.3 "in the exact same form" | **Not reconstructed** (external). The form of the main term matches Iwaniec (4.7), p. 229. |
| 6 | (3.5): $A(\mathcal M,y^{1/s})=\#\{m:\text{no inert factor}\}+\#\{p_1p_2m\}$ for $1<s<4/3$ | Iwaniec's genus-character parity argument | **Checked in outline.** At most two inert primes $\ge y^{1/s}>N^{3/8}$. Exactly one is impossible because $m\equiv L\ (Q)$ fixes the Kronecker character value. For our $D=-3$ this is elementary: $m\equiv1\ (3)$ forces an even number of factors $\equiv2\ (3)$. |
| 7 | Lemma 3.4 (bound for the $p_1p_2m$ terms) | "inspection of the proof of Lemma 4.4 in [Iwa72a]", plus Remark 3.5 (typo in Iwaniec's statement) | **Partly checked.** I located Iwaniec's (4.6)–(4.7) on p. 229. In (4.7) the subtracted $8s^2\sqrt{2(s-1)/s}\log(2s-1)$ term carries the same product factors, consistent with Remark 3.5. Not re-derived. |
| 8 | Lemma 3.6 / Prop. 3.7: $S_1\gg C_0\prod_{p\le Z}(1-\frac1p)\frac{N}{\varphi(B)(\log N)^{3/2}}$ | $s\to1^+$: $\int_1^s\frac{dt}{\sqrt{t(t-1)}}\sim2\sqrt{s-1}$, while the Lemma 3.4 term is $O((s-1)^{3/2})$ | **Checked.** |
| 9 | Prop. 3.8: choose $Z$ a large constant | combine steps 1, 2, 8 | **Checked, with an implicit step made explicit.** $C_0$ contains $\prod_{p\mid\Pi_Z}(1-\frac1p)^{-1/2}\asymp(\log Z)^{1/2}$; its other factors are bounded above and below uniformly in $Z$. So the main term is $\asymp(\log Z)^{-1/2}N(\log N)^{-3/2}$ with an explicit leading constant and $o(1)$ as $N\to\infty$ at fixed $Z$. That beats Lemma 3.2's $Z^{-1+\epsilon}$ (whose constant is $Z$-free) for large $Z$. FHRSS do not spell this out. The constant $C_1$ in (3.4) may depend on $Z$, but it enters only the $o(1)$. |

**Issues found (none fatal).**
1. **Notational overload.** $P$ means the **split** primes, $(k(D)/p)=1$, in §2 and in (3.2): "$q\mid m\Rightarrow q\in P$". In §3.5 it is redefined as the **inert** primes, the sifting set, and Lemma 3.4 uses both meanings in one display. The mathematics is consistent once this is read correctly, but it is a trap for readers.
2. **$Z$-dependence** is left implicit; see step 9.
3. Steps 5 and 7 rest on Iwaniec's half-dimensional sieve, which I did not re-verify. It is a refereed 1972 result, cited and reused for 50 years.

**Verdict: VALID AS FAR AS CHECKED.** No gap was found in the specialization used by the repo ($D=-3$, $a=1$, $A=-3$, $B=4$, $m=1$, $d=1$, $Q=3$, $L=1$).

**Stronger sourcing (S4).** Iwaniec's own Theorem 1 defines (p. 203)
$$S_1(N,\varphi_0,B,A)=\sum_{\substack{p\le N,\ p=B\varphi(\xi,\eta)+A\\ (\xi,\eta)=1,\ \varphi\in R_{\varphi_0}}}1,$$
so primitivity is built in. Its (1.1), proved on p. 230, is $S_1\ge\theta\Psi_{A,B,D}\Omega_{A,B,D}N(\log N)^{-3/2}(1+o(1))+O(N\log^{-5}N)$. Here $\Omega_{A,B,D}$ ((4.8), p. 229) is a sum of positive terms over pairs $(d,L)$ with $2\mid ABd$ and $(BdL+A,QBd)=1$. For $D=-3$, $B=4$, $A=-3$ the pair $d=1$, $L=1$ qualifies: the repo checked admissibility via FHRSS's corrected Tables 1–2, and I did not re-read Iwaniec's own tables. So $\Omega>0$. Since $h(-3)=1$, the genus is just $u^2+uv+v^2$. Hence, by the reviewed residual/norm-form equivalence, **$R(X)\gg X/(\log X)^{3/2}$ follows from Iwaniec 1972, Theorem 1, (1.1)**.

What FHRSS add is primitivity when passing from the genus to a single form for $h>1$, congruence conditions, and the correction (their Correction 3.3) that $\Omega$ can vanish when $2\nmid AB$ and $D\equiv5\ (8)$. None of these matters for our parameters. *Recommendation, not applied:* `erdos_straus.md` Corollary 3 could cite Iwaniec 1972 Thm 1 (1.1) as its primary source, with FHRSS as a cross-check. That would remove the "unrefereed preprint" caveat, after a second reviewer confirms the Ω positivity check against Iwaniec's own tables.

**Do the FHRSS ingredients extend to several shifted support conditions?**
- The local machinery does extend form by form: the genus criterion (Theorem 2.4), admissible $(d,L)$ (Lemma 4.1), and the parity trick. The squarefree reduction (Lemmas 3.1–3.2) also extends, as an upper-bound removal.
- The analytic core does **not** extend. Iwaniec's half-dimensional lower sieve works with Bombieri–Vinogradov because the sieving limit for $\kappa=1/2$ is $\beta=1$, so level $\sqrt N$ suffices to sift up to about $\sqrt N$. With two or three simultaneous half-dimensional conditions on shifts of the same prime, the sieve dimension is $\kappa=1$ or $3/2$. Each form must still be sifted to about $N^{1/2}$ to use the parity trick, which needs level $N^{\beta_\kappa/2}$ with $\beta_\kappa\ge\beta_1=2$; that is level $\ge N$. This is my analysis; the monotonicity of $\beta_\kappa$ and its value for $\kappa=3/2$ are recalled from the β-sieve theory (Friedlander–Iwaniec, *Opera de Cribro*, Ch. 11) and not rechecked here.
- No FHRSS ingredient addresses prime-weighted correlations of several shifted supports. The closest extension in print is Nath–Xie's mixed-dimension vector sieve (Task 3), whose second condition is almost-primality, not a Frobenian support.

## Task 3. Literature table (bounded search)

Legend: **U** upper bound, **L** lower bound, **A** asymptotic, **C** conjecture; **1** one shift, **M** several shifts; **Λ** prime-weighted, **–** not prime-weighted.

| Reference | Statement (as read, or as cited) | Type | Shifts | Weight | Access / status |
|---|---|---|---|---|---|
| Landau; Selberg–Delange (Tenenbaum, *Intro. to analytic & probabilistic NT*, 3rd ed., Ch. II.5) | $\#\{n\le Y:n\in M\}\sim KY(\log Y)^{\delta-1}$ for Frobenian multiplicative sets of prime density $\delta$, with error term | A | none | – | standard; used via Hughes [30] |
| Bredihin (1965); Bredihin–Linnik | Per Iwaniec 1972 p. 203: Bredihin proved infinitely many primes $\varphi(\xi,\eta)+A$; "Bredihin and Linnik introduced a method of deriving the asymptotic formula for the number of solutions of $\varphi(\xi,\eta)+A=p$" (counts **representations**, i.e. $r$-weighted) | L; A for the $r$-weighted count | 1 | Λ | cited via Iwaniec; originals not consulted |
| Linnik, Izv. Akad. Nauk SSSR 24 (1960) 629–706, "An asymptotic formula in an additive problem of Hardy–Littlewood" | dispersion method; infinitude of primes $m^2+n^2+1$ (per Nath–Xie §1) | A ($r$-weighted) | 1 | Λ | COULD NOT ACCESS; cited via Nath–Xie [12] |
| Motohashi, Acta Arith. 16 (1969/70) 351–363 | $\#\{p\le N:p=\xi^2+\eta^2+1\}\gg N(\log N)^{-2}$, plus a conjectured asymptotic with factor $3/2$ | L, C | 1 | Λ | via Iwaniec p. 203 and Nath–Xie |
| **Iwaniec, Acta Arith. 21 (1972) 203–234, Thm 1** | $S_1$ (primitive, genus) $\asymp N(\log N)^{-3/2}$ when $\Omega>0$; upper bounds uniform in $B$; Corollary with explicit constants for $p=\xi^2+\eta^2+1$; p. 204: Motohashi's $3/2$ "should be replaced by $1/\sqrt2$" | U+L | 1 | Λ | READ (pp. 203–205, 228–231) |
| Iwaniec, *The half dimensional sieve*, Acta Arith. 29 (1976) 69–95, Cor. 2 | conditional asymptotic for $p=m^2+n^2+1$ (per Nath–Xie) | A (conditional) | 1 | Λ | COULD NOT ACCESS |
| FHRSS, arXiv:2504.20289, Thm 1.1 / Prop. 3.8 | primitive + congruence version, $\gg N(\log N)^{-3/2}$ | L (U via Iwaniec) | 1 | Λ | READ (Task 2) |
| Jiang–Lau–Lü, arXiv:2611.12467 (v2, Nov 2026) | $\sum_{p\le x}b(p-1)=\kappa S_{\rm pr}x(\log x)^{-3/2}+O(x(\log x)^{-3/2}(\log\log x)^{-1/2})$ | A | 1 | Λ | abstract read; unrefereed |
| **Hughes, arXiv:2612.15815, Thms 3, 5, 7; Cor. 6, 8** | Task 1 | A | 1 | Λ | READ; unrefereed |
| Hughes, Thms 1, 2; Cor. 9 | two-point $g(a_1n+b_1)f(a_2n+b_2)\ll xL^{-1/2+\eta}$ (one function Möbius-type) | U (cancellation) | 2 | – | READ |
| Lü–Wang–Wu, arXiv:2610.20242 | $\sum_{p\le x}\mu(p+2)=o(\pi(x))$ | U (cancellation) | 1 | Λ | abstract read; unrefereed |
| Hu–Lü–Wang–Wu, arXiv:2611.12756 | leading term of $\sum_{p\le x}d_k(p+h)$, no rate | A | 1 | Λ | cited via Hughes [8]; not consulted |
| Matomäki–Radziwiłł–Tao, Proc. LMS 118 (2019) 284–350, arXiv:1707.01315, Conj. 1.1 and **Thm 1.3** | Conj. 1.1: (i) Hardy–Littlewood for $\Lambda(n)\Lambda(n+h)$; (ii) $d_kd_l$; (iii) $\Lambda(n)d_k(n+h)=Q_{k,h}(\log X)X+O(X^{1/2+o(1)})$. Thm 1.3: these hold for almost all $h$ in ranges $X^{\sigma+\epsilon}\le H$ | C; A on average over $h$ | 1 (two-point) | Λ (i, iii) | READ (statements) |
| Tao–Teräväinen, Duke Math. J. 168 (2019), arXiv:1708.02610 | log-averaged correlations of 1-bounded multiplicative functions are uniform limits of periodic sequences; odd-order log-Chowla | structure / A (log-averaged) | M | – | abstract read. Gives $o(1)$-type information only; vacuous at our density $L^{-3/2}$ |
| Klurman, Compositio 153 (2017), Thm 1.3 | correlations under finite pretentious distance | A | M | – | via `review_prime_weighted_literature.md`; hypotheses fail for our indicators |
| Nair–Tenenbaum, Acta Math. 180 (1998); Henriot, Math. Proc. Camb. 152 (2012), Thms 5, 7 | upper bounds for $\prod f_j(Q_j(n))$; Henriot Thm 7 is the prime-variable version | U | M | – / Λ (Henriot Thm 7) | via repo review; gives exactly the $5/2$ baseline |
| Loughran–Matthiesen, JEMS 26 (2024), arXiv:1904.12845, Thm 1.9 | asymptotic for products of Frobenian functions at **pairwise non-parallel** linear forms | A | M | – | via repo review; our forms are parallel |
| Hooley, *On the intervals between numbers that are sums of two squares II*, J. Number Theory 5 (1973) 215–217 | $\sum_n1_E(n+h_1)1_E(n+h_2)1_E(n+h_3)=\infty$ (qualitative, via quadratic forms / $r$-weights) | L (qualitative) | M (3) | – | cited via Kimmel–Kuperberg, arXiv:2306.12855v4 §1; original not consulted |
| Indlekofer, Acta Arith. 26 (1974) 207–212, "Scharfe untere Abschätzung für die Anzahlfunktion der B-Zwillinge" | (title: sharp lower bound for "B-twins", i.e. $n,n+1$ both sums of two squares) | L (presumably order) | 2 | – | **COULD NOT ACCESS** (bibliographic data only) |
| Cochrane–Dressler, Arch. Math. 49 (1987) 301–304, DOI 10.1007/BF01210713, "Consecutive triples of sums of two squares" | — | — | 3 | – | **COULD NOT ACCESS** (bibliographic data only) |
| Freiberg–Kurlberg–Rosenzweig, Commun. Number Theory Phys. 11 (2017) 837–877, arXiv:1701.01157, **Conj. 1.1** | $R_k(\mathbf h;x)\sim\mathfrak S_{\mathbf h}(R_1(x))^k$ for $k$-tuples of sums of two squares (Connors–Keating did $k=2$) | C | M | – | READ (statement) |
| Smilansky, arXiv:1208.2419 | pair-correlation conjecture for sums of two squares with explicit Euler product | C | 2 | – | search summary only; not consulted |
| **Nath–Xie, Acta Arith. 223 (2026) 51–82, arXiv:2501.16723, Thm 1.1** | $\#\{p\le x:p-1=\square+\square,\ \Omega(p+2)\le9\}\gg x(\log x)^{-5/2}$ (vector sieve: semi-linear × linear). §1.1: "it is expected" that with $p+2$ prime the count is $\sim Cx(\log x)^{-5/2}$ | L | 2 (support + almost-prime) | Λ | READ. **Closest multi-condition prime-weighted lower bound found** |
| Friedlander–Iwaniec, *Hyperbolic prime number theorem*, Acta Math. 202 (2009) 1–19 | under EH, $x\ll\sum_{n\le x}\Lambda(n)r(n-2)r(n+2)\ll x$ (upper bound unconditional) | U+L (conditional) | 2 | Λ, $r$-weights | cited via Nath–Xie [3]; not consulted. **Closest multi-shift prime-weighted result found**, but with $r$-weights, not indicators, and order of magnitude only |
| Mordell, *Diophantine Equations* (1969); Oblath, Mathesis 59 (1950) | per Elsholtz–Tao §1: every primitive class $r\bmod840$ is solvable by polynomial identities unless $r$ is a perfect square | — | — | — | via Elsholtz–Tao |
| Schinzel, Funct. Approx. 28 (2000) 187–194; Yamamoto, Mem. Fac. Sci. Kyushu Univ. A 19 (1965) 37–47 | a primitive class that is a perfect square cannot be solved by polynomials | — | — | — | via **Elsholtz–Tao, J. Aust. Math. Soc. 94 (2013) 50–105, arXiv:1107.1010, Prop. 1.6** (vanishing $f_I(n)=f_{II}(n)=0$ at odd squares, by quadratic reciprocity) and the discussion before **Prop. 1.9** |

**Relevance of the classical Erdős–Straus obstruction.** Elsholtz–Tao note after Proposition 1.6 that any method proving solvability for a prime $p$ "must necessarily fail when $p$ is replaced by an odd square such as $p^2$". This rules out finite covering-congruence and circle-method strategies. Our Jacobi branch is the same quadratic-reciprocity mechanism made shift-by-shift: shift $t$ fails when every prime of $x_t$ has $(q/m_t)=1$, which no congruence condition on $p$ can exclude. This is consistent with Conjecture A in `erdos_straus.md` (no finite shift set covers). It is a heuristic consistency check, not a proof.

**Main gap identified.** Every prime-weighted asymptotic found is **one-shift**. Every multi-shift asymptotic or conjecture is **unweighted**, or concerns non-parallel forms, or uses $r$-weights. The two multi-condition prime-weighted results (Nath–Xie; Friedlander–Iwaniec) give lower bounds or orders of magnitude with an almost-prime or $r$-weight second condition. Within this bounded search, no source treats $\Lambda(p)\prod_{i\ge2}1_{\mathcal M_i}(p+h_i)$ with two or more Frobenian indicator supports. Status: **OPEN**.

## Task 4. The conjecture that would give $C(T)\sim S\,T/(\log T)^{3/2}$

### 4.1 Minimal sufficient hypothesis

**Prime-weighted Frobenian Hardy–Littlewood conjecture (FHL$_\Lambda$).** This is my formulation, not a published name. Let $f_1,\dots,f_k$ be indicators of Frobenian multiplicative sets with prime densities $\delta_i$ and Selberg–Delange constants $K_i$. Let $h_i$ be distinct and $a,b$ fixed. Then
$$
\sum_{n\le x}\Lambda(an+b)\prod_{i=1}^kf_i(n+h_i)=(\mathfrak S+o(1))\,x\prod_{i=1}^kK_i(\log x)^{\delta_i-1},
$$
with the singular series
$$
\mathfrak S=\prod_\ell E_\ell,\qquad E_\ell=\mathbb E_{x\bmod\ell^\infty}\Bigl[\tfrac{\ell}{\ell-1}1_{\ell\nmid ax+b}\prod_iw_{i,\ell}(x+h_i)\Bigr].
$$
Here $w_{i,\ell}=1$ if $\ell$ is allowed in $f_i$. It equals $1_{\ell\nmid\cdot}/(1-1/\ell)$ if $\ell$ is forbidden. At a ramified prime $\ell$ of $f_i$ it equals $\frac{2\ell}{\ell-1}$ on the residue classes that the genus character permits and $0$ elsewhere (for $M_d$, the quadratic residues mod $d$). It is the conjunction of (T1) and (T2) of §1.3.

For $k=1$ it reduces to the Motohashi/Iwaniec constant and to Hughes's $C_\nu$, which I checked by computation in §1.4. Without the $\Lambda$ factor it is FHL in the sense of Freiberg–Kurlberg–Rosenzweig Conj. 1.1.

**Our instance.** For $\ell>23$ the four roots are distinct, so $E_\ell=(\ell-1-j_\ell)\ell^{j_\ell}/(\ell-1)^{j_\ell+1}=1+O(\ell^{-2})$. Here $j_\ell=\#\{d\in\{3,7,23\}:(\ell/d)\ne1\}$. The small primes give
$$E_2=2,\ E_3=\tfrac94,\ E_5=\tfrac{250}{256},\ E_7=\tfrac{49}{36},\ E_{11}=0.968,\ E_{13}=0.99306,\ E_{17}=0.97456,\ E_{19}=0.99040,\ E_{23}=1.09298.$$
At 5 the roots of $x-1$ and $x+4$ coincide. With $K_3\approx0.30122$, $K_7\approx0.52153$ ($L(1,\chi_{-7})=\pi/\sqrt7$) and $K_{23}\approx0.74336$ ($L(1,\chi_{-23})=3\pi/\sqrt{23}$), and the product over $\ell\le2\cdot10^6$:
$$\mathfrak S\approx5.964,\qquad S=\mathfrak SK_3K_7K_{23}\approx0.6965,\qquad C(T)\sim S\,T/(\log T)^{3/2}.$$
Every $E_\ell>0$, so FHL$_\Lambda$ would make the pair exponent $5/2$ **sharp** for the all-residue branch, and (PW) with any $\delta>0$ false.

**Finite test (COMPUTED).** Take $N_A(P)\approx S\int_2^{(P+7)/4}\frac{dx}{(\log x)^{3/2}\log 4x}$, against direct counts of $p=4x-7\le P$ prime with $x-1\in M_3$, $x\in M_7$, $x+4\in M_{23}$:

| $P$ | count | predicted | ratio |
|---|---|---|---|
| $10^6$ | 335 | 369.2 | 0.907 |
| $10^7$ | 2256 | 2332.4 | 0.967 |
| $10^8$ | 15936 | 15891.4 | 1.003 |

The count 15936 equals the repo's `jacobi-forced` count in `review/data/pair_obstructions_15_1e8.json`. A true extra saving $(\log)^{-\delta}$ would push the ratio *down* by about $(18.4/13.8)^{-\delta}$ over this range: for example 7% for $\delta=1/4$. The observed ratio rises by 10%. This is weak, finite-range evidence for sharpness, consistent with the heuristic; it is not a proof. Scripts are in the session scratchpad only and are not part of the repo.

### 4.2 Why the standard conjectures do not suffice

- **Bateman–Horn / Dickson / Schinzel H** concern prime values of fixed polynomials. Membership $n\in M_d$ is a condition on **all** prime factors of a composite value and has no finite polynomial encoding. The norm-form route parametrizes each support by a binary quadratic form, using $h(-3)=h(-7)=1$ and a single genus for $-23$. It turns $C(T)$ into prime values of $4F(U,V)-3$ on the variety $\{F+1=N_{-7}(W,Z),\ F+5=g_{-23}(S,T)\}\subset\mathbb A^6$. But (i) this counts **representations**, i.e. $\sum\Lambda\,r_{-3}r_{-7}r_{-23}$, and converting to indicators needs the multiplicative weight $2^{-\omega}$, which is again a multiplicative-function correlation (the repo's norm-form section reaches the same conclusion). (ii) A multivariable Bateman–Horn on such affine varieties is not a standard conjecture I can cite.
- **EH / GEH** give level of distribution $x^{1-\epsilon}$ for primes or for Dirichlet convolutions. For upper bounds they improve only constants; the exponent $5/2$ is already the local sieve dimension. For lower bounds, three half-dimensional supports on shifts of a prime give sieve dimension $3/2$. Sifting each form to about $x^{1/2}$, as the genus-parity trick requires, needs level beyond $x$ (see Task 2). The parity phenomenon blocks the remaining configurations. The only multi-shift prime-weighted conditional result found, Friedlander–Iwaniec under EH, uses $r$-weights, whose divisor-convolution structure allows dispersion, and gives order of magnitude only.
- **Elliott / Chowla (and Tao–Teräväinen)** predict $o(x)$ cancellation for non-pretentious 1-bounded functions. Our indicators are nonnegative with density $\to0$, so every such sum is trivially $o(x)$. These conjectures carry no information at scale $x(\log x)^{-3/2}$. They also have no prime weight.
- **MRT Conjecture 1.1(iii)** is a prime-weighted Hardy–Littlewood conjecture for multiplicative functions, but for one shift and $d_k$ only.

### 4.3 Published conjectures covering "prime $p$ with several $p+h_i$ in Frobenian multiplicative sets"

**None found.** The nearest are:
- Freiberg–Kurlberg–Rosenzweig Conj. 1.1: several shifts, sums of two squares, no prime;
- Motohashi's conjecture with Iwaniec's correction: prime, one shift;
- MRT Conj. 1.1(iii): prime, one shift, $d_k$;
- Nath–Xie's informal "it is expected … $\sim Cx/(\log x)^{5/2}$" for $p=m^2+n^2+1$ with $p+2$ prime: a prime plus one support plus one prime condition, constant unspecified.

FHL$_\Lambda$ above is the natural common generalization. It should be cited in the repo as a **heuristic hypothesis formulated here**, not as a literature conjecture. Status: **HEURISTIC**.

## Sources consulted

| Source | Access |
|---|---|
| Hughes, arXiv:2612.15815v1 | full PDF |
| FHRSS, arXiv:2504.20289v1 | full PDF |
| Iwaniec, Acta Arith. 21 (1972), scanned PDF at matwbn.icm.edu.pl/ksiazki/aa/aa21/aa21118.pdf | pp. 203–205, 228–231 |
| Elsholtz–Tao, arXiv:1107.1010 | full PDF, §1 |
| Nath–Xie, arXiv:2501.16723v3 | §1 |
| Freiberg–Kurlberg–Rosenzweig, arXiv:1701.01157 | §1 |
| Matomäki–Radziwiłł–Tao, arXiv:1707.01315 | §1 |
| Kimmel–Kuperberg, arXiv:2306.12855v4 | §1 and references |
| Jiang–Lau–Lü, arXiv:2611.12467 | abstract |
| Lü–Wang–Wu, arXiv:2610.20242 | abstract |
| Tao–Teräväinen, arXiv:1708.02610 | abstract, via search |
| Indlekofer (1974) | bibliographic record only |
| Cochrane–Dressler (1987) | bibliographic record only |
| Linnik (1960), Bredihin, Motohashi originals | cited only via Iwaniec 1972 / Nath–Xie |
| Iwaniec (1976), Smilansky, Hu–Lü–Wang–Wu | cited only via Iwaniec 1972 / Nath–Xie / Hughes, or a search summary (Smilansky) |
