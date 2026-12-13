# Referee report: "Is the 5/2 exponent sharp? Singular series for simultaneous failures"

**Date:** 2026-12-13
**Referee:** independent referee subagent. I did not write any part of the section or of its scripts.
**Scope:** `research/erdos_straus.md`, lines 1074–1296, as committed in 1997232. This includes the addendum paragraph "Out-of-sample test: the ten sets of the Theorem 6 table" and the edited 7 | x_3 remark in the Theorem 6 section (line 694).
**Status of this report:** complete, except item 13. I could not obtain Iwaniec 1972 (see §13).

**Method.** I re-derived every formula by hand; the derivations are below. I then wrote my own program, [`check_sharpness_singular_series_independent.py`](check_sharpness_singular_series_independent.py), which imports nothing from the repository. It reads `research/data/*.json` only at the end, to compare numbers. Output: [`data/check_sharpness_singular_series_independent_1e8.json`](data/check_sharpness_singular_series_independent_1e8.json). The run took 37 s with `python3 -B ... --limit 100000000` (Python 3.14, NumPy 2.5.5, mpmath 1.3.0).

My code shares no code path with the repository's scripts:
- the conductor blocks are done by brute force over a mod ∏C and also by the character expansion;
- class numbers come from reduced forms;
- L(1,χ) is computed two ways: from the digamma formula and from 2πh/(w√d);
- L′(1,χ) comes from a central difference of mpmath's Hurwitz-zeta L-function, not from Stieltjes constants;
- shift tests use the residue-set form of Bradford's criterion, cross-checked against divisor enumeration with an explicit Fraction identity.

As the project rules require, agreement between the two programs is recorded as a check. It is not the review.

---

## Summary of verdicts

| # | Item | Verdict | Status label |
|---|---|---|---|
| 1 | Lemma 4 | CORRECT | → PROVED — REVIEWED |
| 2 | Theorem 7, its proof, and the square-class remark | CORRECT WITH FIXES (F1, F2; F3 optional) | → PROVED — REVIEWED once F1–F2 are applied |
| 3 | Singular-series definition, marginals, C^ψ_S, c_ψ, and the 5/7 versus 3/7 claim | CORRECT (F7 cosmetic) | Constants are exact values; their use stays HEURISTIC |
| 4 | Convergence and positivity | CORRECT WITH FIX (F4: ℓ = 2 omitted) | → PROVED — REVIEWED once F4 is applied |
| 5 | Pair constants | CORRECT (F6, F7: last-digit and cosmetic) | unchanged |
| 6 | Triple {1,5,7} | CORRECT | unchanged |
| 7 | Rank law, exponent, S = {6} | CORRECT WITH FIX (F5) | Algebra → PROVED — REVIEWED; constants stay HEURISTIC |
| 8 | Quotient paragraph; 622-case paragraph | CORRECT; labels adequate | unchanged |
| 9 | Proposition: pair sharpness ⇔ FHL_Λ | CORRECT | Equivalence → PROVED — REVIEWED; asymptotic stays CONDITIONAL |
| 10 | Residue classes and the second-order claim | CORRECT; all numbers reproduced (F15 optional caveat) | COMPUTED ONLY, unchanged |
| 11 | Zero search, dead branches, next-shift ranking | CORRECT WITH FIXES (F11: the t = 8 example; F12: −0.12 should be −0.31) | COMPUTED ONLY, unchanged |
| 12 | Labels; no implied infinitude | No infinitude is implied anywhere. Four statements say more than the data or the literature support (F8, F9, F10, F13) | see fixes |
| 13 | Iwaniec 1972, Ω > 0 for (−3,−3,4) | NOT CHECKED: the source was not accessible | Corollary 3 keeps its FHRSS label |
| Add. | Out-of-sample table; L_S equals the Jacobi-branch count, including m = 15 | CORRECT WITH FIX (F10) | COMPUTED ONLY, unchanged |

The mathematics of the section is sound. Every displayed constant, count and ratio that I recomputed agrees with the text, with two exceptions: C(T) ≈ 0.69648 should read 0.69647, and the class-number Spearman correlation −0.12 should read −0.31.

The substantive fixes are:
- **F10:** the out-of-sample bullet compares the model with the wrong correlation numbers.
- **F2:** Theorem 7's last sentence should say that the statement is local.
- **F4:** the positivity proof skips the prime 2.
- **F8, F9:** the data commentary contains two overstatements.

---

## 1. Lemma 4 (lines 1109–1115): CORRECT

1. For an odd prime ℓ ∤ m, Jacobi reciprocity gives (ℓ/m)(m/ℓ) = (−1)^{(ℓ−1)/2·(m−1)/2}. Since (m−1)/2 = 2t+1 is odd, this equals (−1/ℓ). Hence (ℓ/m) = (m/ℓ)(−1/ℓ) = (−m/ℓ). ✓
2. 4x_t = p + m_t, and 4 is invertible mod an odd ℓ. ✓
3. x_t ≡ p·4^{-1} (mod ℓ), and 4^{-1} is a square. ℓ ∤ x_t because ℓ | m_t, p ∤ m_t and p is prime, so ℓ ≠ p. ✓
4. m_t ≡ 3 (mod 8) exactly when t is even, and (2/n) = −1 exactly when n ≡ 3, 5 (mod 8). ✓

Machine check: for t ≤ 300 and odd ℓ < 1000, all four parts hold with no exceptions.

## 2. Theorem 7 (lines 1117–1121): CORRECT WITH FIXES

**Proof.** Every step is right. For an odd forbidden ℓ ∤ m_t, Lemma 4(1) makes −m_t a nonresidue mod ℓ, so −m_t ≢ 1 ≡ p and ℓ ∤ x_t. For ℓ | m_t, Lemma 4(3) applies. At ℓ = 2, a is odd, and 2 is forbidden only at even t, where x_t = a + t is odd. Finally, (x_t/m_t) = ∏(p/ℓ)^{v_ℓ(m_t)} = 1; this also covers non-squarefree m_t such as 27, 63 and 75.

**Machine check.** The class a ≡ 1 (equivalently a = 1) passed every conclusion for:
- all 2324 sets S ⊆ {1..24} with |S| ≤ 3;
- 300 random sets with |S| ∈ {5, 6, 8} and t ≤ 200.

L ran over the primes dividing ∏m_t together with all odd primes up to 60. There were 0 violations. The square-class remark (QR classes of p mod ℓ pass at ℓ, for ℓ ≤ 173) also had 0 violations.

**F1 (line 1117, wording).** "equivalently p = 4a−3 ≡ 1 (mod 8ℓ)" is right one ℓ at a time, but the hypothesis holds jointly. Replace it with:
> (equivalently $p=4a-3\equiv1\pmod{8\prod_{\ell\in L}\ell}$)

**F2 (line 1117, last sentence).** "In particular no congruence condition on p, modulo any modulus, excludes simultaneous Jacobi failure at every shift of S." is true, but only as a local statement. It can be misread as saying that such primes exist. Replace it with:
> In particular, for every modulus $M$ the reduced class $p\equiv1\pmod{\operatorname{lcm}(M,\,8\prod_{t\in S_0}m_t)}$ meets every local condition of simultaneous Jacobi failure at the primes dividing $M$ (no forbidden prime divides any $x_t$, and $(x_t/m_t)=1$), so no congruence condition on $p$ excludes simultaneous Jacobi failure at every shift of $S$. This is a statement about local conditions only; it does not show that any prime fails every shift of $S$.

These two conditions are the only congruence consequences of x ∈ 𝓜_ψ modulo M:
- allowed primes may divide x to any power;
- by Dirichlet's theorem and CRT, the primes q ∤ m with ψ(q) = 1 occupy every unit class modulo lcm(M, m) on which ψ = 1.

So the sentence is justified once it is read locally.

**F3 (line 1121, optional, attribution).** I checked the arXiv version of Elsholtz–Tao through ar5iv. Their Proposition 1.6 is "Vanishing: for any odd perfect square n, f_I(n) = f_II(n) = 0". They attribute it to Schinzel and Yamamoto; Mordell is not named there. The paragraph before their Proposition 1.9 says that a primitive class that is a perfect square "cannot be solved by polynomials". Suggested wording:
> This is a shift-by-shift analogue of the classical obstruction that polynomial identities cannot solve $4/n$ on square classes (Yamamoto 1965; Schinzel 2000; Mordell's identities settle every class modulo 840 except the six square classes; see Elsholtz–Tao 2013, Proposition 1.6 and the paragraph before Proposition 1.9).

**Label.** Once F1 and F2 are applied, Lemma 4 and Theorem 7 can be marked PROVED — REVIEWED.

## 3. The singular series (lines 1123–1139): CORRECT

**Derivation (mine).** Model a ∈ [A, 2A] as random. Give the event "4a−3 prime" density 1/log(4a). Give the event "a+t ∈ 𝓜_ψt" density c_t/√log a. The local corrections are as follows.

- *ℓ ∉ 𝒞.* Conditioning on a mod ℓ multiplies the prime density by (1−1/ℓ)^{-1}·1[ℓ ∤ 4a−3]. For ℓ = 2 there is no prime condition, because 4a−3 is always odd. It multiplies the support density by (1−1/ℓ)^{-1}·1[ℓ ∤ a+t] if ℓ is forbidden at t, and by 1 if ℓ is allowed. The value 1 is correct because the Euler factor (1−ℓ^{-s})^{-1} in F(s) = Σ_{𝓜_ψ} n^{-s} gives P(ℓ ∤ n | n ∈ 𝓜_ψ) → 1−1/ℓ. Averaging over a mod ℓ gives ρ_ℓ/μ_ℓ with μ_ℓ = (1−1/ℓ)^{1+f_ℓ}. ✓
- *The conductor.* 𝓜_ψ is asymptotically equidistributed on the classes of ker ψ ⊂ (ℤ/m)^×. For a character χ ∉ {χ₀, ψ}, Σ_{𝓜_ψ} χ(n) n^{-s} equals (L(s,χ)L(s,χψ))^{1/2} times a holomorphic factor, with no singularity at s = 1. So conditioning multiplies the support density by 2∏_{q|m}(1−1/q)^{-1}·1[ψ(n) = 1, (n,m) = 1]. Averaging jointly over a mod ∏_{𝒞}ℓ gives ρ_𝒞/μ_𝒞 with μ_𝒞 = 2^{−|S₀|}∏(1−1/ℓ)^{1+f_ℓ}. ✓ (Each ψ_t is odd, hence nontrivial.)
- *Factorisation.* The identity 1[ψ = 1] = (1+ψ)/2 is valid on admissible a: admissibility excludes q | a+t for q ∈ Q_t, because such q divides m_t and is therefore forbidden. ✓
- *c_ψ.* F(s)² = ζ(s) L(s,ψ) ∏_{ψ(q)=−1}(1−q^{−2s}) ∏_{q|m}(1−q^{−s}). By Selberg–Delange with z = 1/2, c_ψ = G(1)^{1/2}/Γ(1/2). This is the displayed formula, with L(s,ψ) taken mod m_t, so ψ(q) = 0 for q | m_t. ✓
- *The constant.* Summing over a ≤ X/4 gives N ≈ 𝔖∏c_t·(X/4)/(log X)^{1+|S₀|/2}. So C^ψ_S = 𝔖∏c/4 and α = 3/2 + |S|/2. ✓

**The ℓ = 7 claim for {1,5}.** The naive root count (previous section, x-variable roots {0, 3}) leaves 5/7 of the classes. With the character condition ((a+1)/7) = 1 only a ∈ {0, 1, 3} remain, which is 3/7. The marginal is (1/2)(6/7)³, so E₇ = 49/36. ✓ A naive factor without the character condition and its 1/2 would also be wrong at the other conductor primes: 9/8 instead of 9/4 at 3, and off by the ratio 22/21 at 23. The text claims only ℓ = 7, which is correct.

**Machine check.** For all 14 sets in the two tables:
- ρ_𝒞 by brute force over a mod ∏C equals the character-expansion value exactly;
- every 𝔖 agrees with the text to all printed digits;
- every C_S agrees with the text;
- every c_ψ (D = −3, −7, −11, −15, −23, −31, −47) agrees to about 10⁻¹⁵, and the two L(1,χ) formulas agree to about 10⁻¹⁵.

The class numbers are h = 1, 1, 1, 2, 3, 3, 5.

**F7 (line 1180, cosmetic).** C(T) is defined only in the previous section, and the letter C is also used for 𝒞 and for C_S. Add "(the Λ-weighted sum $C(T)$ of the previous section)". The value should be **0.69647**, not 0.69648: 5.9641331 × 0.11677683 = 0.6964726.

## 4. Convergence and positivity (line 1141): CORRECT WITH FIX

Let k = 1 + f. Then (1−k/ℓ)(1−1/ℓ)^{−k} = 1 − C(k,2)ℓ^{−2} + O(ℓ^{−3}). Numerically, ℓ³ × (value − approximation) is −2.0 for f = 1 and −112 for f = 6, at ℓ = 10⁴ and 10⁵. The roots are distinct for ℓ > max m_t, since ℓ ∤ m_t and ℓ ∤ t − t′. So absolute convergence holds. ✓

For odd ℓ ∉ 𝒞, the excluded p-classes are 0 and nonresidues, so ρ_ℓ ≥ (ℓ−1)/(2ℓ). By Theorem 7, ρ_𝒞 ≥ 1/∏ℓ. ✓

The argument does not mention ℓ = 2. There ρ₂ = 1/2 for every Jacobi choice, so the result is not affected.

**F4 (line 1141).** Replace "For the Jacobi branch every factor is positive: at ℓ∉𝒞 the excluded p-classes are 0 and nonresidues, so at least (ℓ−1)/2 classes remain;" with:
> For the Jacobi branch every factor is positive: $\rho_2=1/2$, since $a$ is odd and $2$ is forbidden only at even $t$ (Lemma 4(4)); at odd $\ell\notin\mathcal C$ the excluded $p$-classes are $0$ and nonresidues, so at least $(\ell-1)/2$ classes remain;

**Truncation tail.** The tail estimate "below 5·10⁻⁸" is conservative. The mean of C(1+f,2) is 9/4, which gives a tail of about 1.4·10⁻⁸ beyond 10⁷.

## 5. The pair {1,5} (lines 1165–1183): CORRECT

Exact local factors, computed by hand and by the program:
- E₂ = 2 (f₂ = 1);
- E₃ = 9/4, E₇ = 49/36, E₂₃ = 529/484 = (23/22)², each with f = 2;
- E₅ = 125/128 = 250/256; the roots a ≡ 0 for t = 0 and t = 5 coincide, so ρ₅ = 2/5 and f₅ = 3;
- E₁₁ = 121/125 = 0.968.

At ℓ = 23 the naive count gives 21/23 and the character count gives 11/23.

𝔖_{1,5} = 5.9641331. The truncations at 10², 10³, 10⁴, 10⁶ and 10⁷ are 5.988869, 5.965846, 5.964265, 5.9641339 and 5.9641331, matching the text. The other constants:
- c₋₃ = 0.301217, c₋₇ = 0.521532, c₋₂₃ = 0.743356;
- 𝔖∏c = 0.696473;
- C_{1,5} = 0.174118.

**The claim E_ℓ = (1−1/ℓ)^{−f_ℓ} at ℓ = m_s.** Take ℓ = m_s prime, ℓ ∤ m_t for t ≠ s, and all branches Jacobi. Then:
- the character condition is (p/ℓ) = 1 (Lemma 4(3));
- every forbidden class −m_t is a nonresidue (Lemma 4(1));
- so the admissible p are exactly the (ℓ−1)/2 residues, and E = ((ℓ−1)/2ℓ)/((1/2)(1−1/ℓ)^{1+f}) = (1−1/ℓ)^{−f}.

Proved, and confirmed exactly for every single-prime conductor in the 14 sets. Examples are 3 and 11 for {2}; 7 for {1,3}; 7, 11, 23 and 47 for {1,2,3,5,11}; and 31 for {1,5,7}.

**F6 (line 1173, cosmetic).** Write 250/256 in lowest terms as 125/128.

## 6. The triple {1,5,7} (line 1250): CORRECT

- 𝔖 = 9.192486; c₋₃₁ = 0.672667 with h(−31) = 3; C = 0.180522; rank 4; compositum degree 16. The four discriminants are independent modulo squares.
- "κ = 3 from the local roots": the Mertens-weighted mean of 1 + f_ℓ over 10³ < ℓ ≤ 10⁷ is 3.0025, and the mean of f_ℓ is 2.0008. This follows from Dirichlet's theorem by linearity; no independence is assumed. ✓
- Counts: 80, 1500 and 4125 Jacobi-triple primes below 10⁶, 3·10⁷ and 10⁸.
- My exact shift-7 test among the 16558 pair survivors gives **5483 = 4125 + 219 + 1139**:
  - 4125 Jacobi at 5 and at 7;
  - 219 in the shift-5 exponent branch;
  - 1139 Jacobi at 5 and non-Jacobi at 7.
- obs./1st = 0.993.
- obs./SD2 is 1.081 with the repository's normalisation and 1.075 with mine (see §10, note on SD2).
- The parenthetical "order-5 and order-3 subgroup traps, local dimension at least 5/6" is labelled HEURISTIC + COMPUTED. I did not classify the 1139 cases.

## 7. Rank law, exponent, S = {6} (lines 1143–1157): CORRECT WITH FIX

**Derivation.** For ℓ ∈ 𝒞 and t with ℓ ∈ Q_t, Lemma 4(3) gives ((a+t)/ℓ) = (p/ℓ), the same for every such t. Write n_ℓ(U) for the number of t ∈ U with ℓ ∈ Q_t.
- If n_ℓ(U) is even, the product is 1, so A_ℓ(U) = (ℓ−1−e_ℓ)/ℓ.
- If it is odd, A_ℓ(U) = (1/ℓ)Σ_{admissible p}(p/ℓ) = −(1/ℓ)Σ_{excluded}(p/ℓ) = e_ℓ/ℓ, since all excluded classes are nonresidues.

The set of U with ∏_{t∈U}ψ_t = 1 is the kernel of a linear map F₂^{S₀} → F₂^{𝒞}, of order 2^{|S₀|−r}. This gives the inequality. When every e_ℓ = 0, each U outside the kernel has some ℓ with n_ℓ odd and A_ℓ = 0, so equality holds. ✓

**Machine check over all 2324 sets S ⊆ {1..24} with |S| ≤ 3:**
- the A_ℓ(U) formula has 0 violations;
- the inequality has 0 violations;
- the equality case has 0 violations;
- 888 sets were brute-forced, with 0 mismatches.

Dependent sets with S ⊆ {1..20}, |S| ≤ 3: **383**. ✓ For S = {6}: ρ_𝒞 = 1/3, μ_𝒞 = 2/27, conductor factor **9/2**, rank 1. ✓

**F5 (line 1151).** "Each dependency among the characters multiplies the conductor factor by 2" is exact only in the equality case. In general it doubles the lower bound. Replace with:
> In the equality case each dependency among the characters doubles the conductor factor (in general it doubles the lower bound); the exponent stays $1+\lvert S_0\rvert/2$.

**The exponent.** κ(S) = 1 + |S₀|/2, independent of the rank: linearity plus Dirichlet's theorem. ✓

**Label.** The identity and the inequality can be marked PROVED — REVIEWED. Their use as asymptotic constants stays HEURISTIC, as the heading already says.

## 8. Quotient paragraph and the 622 cases (lines 1159–1163): CORRECT; labels adequate

- The index-2 subgroups avoiding −1 are exactly the kernels of odd quadratic characters. ✓
- A subgroup of index at least 3 forbids a prime density of at least 2/3. ✓
- The bounded-factor branch for a safe prime has local dimension 1 − 2/(m−1). ✓

The general dichotomy ("every other failure either…") is not proved outside Theorems 5 and 6(b), and the paragraph says so. Label HEURISTIC: correct.

622-case arithmetic:
- growth: 97/15 = 6.47, 622/97 = 6.41, 2256/335 = 6.73, 15936/2256 = 7.06;
- predictions: 10·(0.857143)^α and 10·(0.875)^α give 6.80, 7.16 for α = 5/2 and 6.39, 6.78 for α = 32/11;
- shares: 15/350 = 4.3% and 622/16558 = 3.8%.

All ✓. My exact recount gives E_{1,5} = 16558 = 15936 + 622.

Two remarks, no fix required:
- The lower-order nature of this branch is already *proved*: N_B ≪ X/(log X)^{32/11−ε}. The data are consistent with a theorem.
- With 15 cases at 10⁶, the first growth factor is uncertain by about ±30%.

## 9. Proposition: pair sharpness ⇔ FHL_Λ (lines 1235–1242): CORRECT

**E_{1,5} = N_A ⊔ N_B exactly**, for p > 23. Shift-1 failure is equivalent to x₁ ∈ 𝓜₇ (Theorem 1). By Theorem 5 for m = 23, shift-5 failure means either:
- x₅ ∈ 𝓜₂₃ (this is N_A, the all-Jacobi branch), or
- x₅ has a nonresidue factor and Ω₂₃(x₅) ≤ 10.

The second set is N_B := E_{1,5} \ N_A, which lies inside the Theorem 6(b) set for τ = (A, B). Its proof gives κ_τ = 3/2 + 1/2 + (1 − 2/22) = 32/11, with a (log log)^{11} factor. Since 32/11 > 5/2, N_B = o(X/(log X)^{5/2}). The m_t < p clause is vacuous, because residual primes start at 73.

**Prime powers.** O(√X log² X) is a valid bound.

**Partial summation, both directions.** Let θ^J(u) = Σ_{p≤u, p∈N_A} log p.
- If θ^J(u) ~ K u/(log u)^{3/2}, then N^J(X) = θ^J(X)/log X + ∫θ^J/(u log²u) = K X/(log X)^{5/2}(1+o(1)).
- Conversely, θ^J(X) = N^J(X)·log X − ∫N^J(u)/u du, and the integral is O(X/(log X)^{5/2}).

**Normalisation.** The FHL_Λ right side is 𝔖∏c ∫₂^A (log u)^{−3/2} du ~ 𝔖∏c A/(log A)^{3/2}, with A = (X+3)/4. So K = 𝔖∏c/4 = C_{1,5}. ✓ Sanity check: with no support conditions, 𝔖 = 2 and Σ_{a≤A} Λ(4a−3) ~ 2A. ✓

**Label (line 1240).** The equivalence is a theorem and does not depend on FHL_Λ. Replace "(pair sharpness ⇔ FHL_Λ; CONDITIONAL, proof routine, review pending)" with:
> (pair sharpness ⇔ FHL$_\Lambda$; the equivalence is PROVED — REVIEWED in [review_sharpness_singular_series.md](review/review_sharpness_singular_series.md); the asymptotic itself is CONDITIONAL on FHL$_\Lambda$)

The status-table row (line 1084) can stay CONDITIONAL.

## 10. Residue classes (lines 1223–1231): CORRECT; numbers reproduced

**The second-order claim (derivation).** For an allowed ℓ, #{n ∈ 𝓜_ψ, n ≤ y, ℓ | n} = M(y/ℓ). In the two-term Selberg–Delange expansion the λ₁ terms cancel to first order, so M(y/ℓ) = (1/ℓ)M(y)(1 + ½ log ℓ/log y + O(log⁻² y)). The relative excess is ε = ½ log ℓ/log Y. ✓

Relative to the other classes, the weight of the class ℓ | x_t is (1+ε)/(1−ε/(ℓ−1)) ≈ 1 + (ℓ/(ℓ−1))ε. ✓ Factors from other allowed t' are common to both kinds of class and cancel.

**Data (my recount).**

| Quantity | Value | Text |
|---|---|---|
| Admissible classes for ℓ = 5..31 | all occupied; min/mean 0.925; no prime in an inadmissible class | ✓ |
| Divisibility classes | 10, max \|z\| = 1.86 | "within \|z\| ≤ 2.2" ✓ |
| 7 \| a | 1.0552 ± 0.0176 vs 1.0721 | 1.055 ± 0.017 vs 1.072 ✓ |
| Remaining classes, χ² | 118.3 on 101 dof, p = 0.115 | ✓ |
| ℓ = 17 | χ² = 29.1 on 12 dof, p = 0.0038 (×9 = 0.034) | ✓ |
| ℓ = 17, nonresidue-class mean / overall | 1.047 | "excess in nonresidue classes" ✓ |
| ℓ = 17, correlation of deviations between halves | 0.713 split at X = 5·10⁷; 0.552 for equal-count halves | 0.71 ✓; "halves of the range" is the right description |
| Control 7 \| a | 1.0725 ± 0.0052 vs 1.0717; all four control classes \|z\| ≤ 0.74 | ✓ |
| Residual remaining-class χ² | 53.2 on 128 | ✓ |

**F15 (line 1231, optional caveat).** "A hidden global constraint ... would show up as an empty or strongly depleted admissible class" was tested only on single-prime classes with ℓ ≤ 31. A constraint that couples several primes, or the archimedean place, could leave every single-prime class undepleted. Add:
> (only classes modulo single primes $\ell\le31$ were tested)

**Note on SD2.** My λ₁ agrees with the repository's to about 10⁻¹⁵ for all seven characters, from a different method. My two-term density is (1 + (λ₁/λ₀ − ½)/log y), truncated at first order in 1/log y. The repository evidently differentiates the two-term counting function exactly. The difference is a third-order term: ≤ 0.8% at 10⁸, with my SD2 predictions slightly higher. Every range quoted in the text holds under both normalisations. The first-order predictions agree to 0.1 count for all 14 sets.

## 11. Zero search and next-shift ranking (lines 1252–1283): CORRECT WITH FIXES

**Zero search.** The text is reproduced exactly:
- 78 leading branches for single shifts t ≤ 50, of which 16 are dead;
- 6801 branch choices over 2324 sets;
- 0 Jacobi choices with a zero factor;
- 0 sets whose branches are all dead;
- 383 dependent sets;
- the shared-character lists, matching lines 1253–1257.

All 16 dead branches die at 2 or at 3, because residuality forces a odd and a ≡ 1 (mod 3):
- t odd forces 2 | x_t, which kills ψ when ψ(2) = −1: t = 3, 9, 13, 15, 21, 23, 27, 33, 35, 39, 43, 45;
- t ≡ 2 (mod 3) forces 3 | x_t, which kills ψ when ψ(3) = −1: t = 8, 29, 38, 50, and also 23.

For the Jacobi branch these primes are always allowed (Lemma 4(1),(4)).

**F11 (line 1261).** Replace "Others die in the conductor block: t = 8 (m = 35) with ψ = (·/7) dies modulo 3·5·7." The death happens at the single prime 3 = m₀. Replace it with:
> Others die at the conductor prime $3$: residuality forces $a\equiv1\pmod3$, so $3\mid x_t$ whenever $t\equiv2\pmod3$, and a branch with $\psi(3)=-1$ is dead; for example $t=8$ ($m=35$) with $\psi=(\cdot/7)$, since $3\mid x_8$ and $(3/7)=-1$. All 16 dead single-shift branches die at $2$ or at $3$ in this way.

**Ranking.** All 48 rows match the repository exactly:
- my ϱ_t, computed from my own singular series, c_ψ and imprimitive L-values, agrees to 5 decimals;
- my exact failure counts (residue-set test) and leading-branch counts agree.

Further checks:
- Spearman correlations: 0.583 (exact rates) and 0.953 (leading counts). ✓
- 38 single-branch shifts have obs/pred 1.032–1.142 with my SD2. ✓
- 10 multi-branch shifts (t = 12, 18, 22, 24, 28, 30, 36, 42, 46, 48) have obs/pred 0.568–0.913, and the predicted rate for t = 48 is 1.37. ✓
- Non-leading shares: 7.9% at m = 71 and 70.7% at m = 163. ✓
- The leading share for prime m_t lies in 21.9–34.7%. ✓
- 163 and 67 are first and second, and 43 is fifth. ✓
- The heuristic explanation is labelled "*Heuristic explanation.*" ✓

**F12 (line 1281).** I could not reproduce "−0.12". Over the 21 prime m_t, the Spearman correlation between h(−m_t) and the exact rate is **−0.305**. The Pearson correlation is −0.318 and Kendall's τ_b is −0.24, so no standard rank statistic gives −0.12. The class numbers are the standard values (h(−71) = 7, h(−167) = 11, h(−191) = 13, …). The repository's JSON does not record this statistic. Replace "is −0.12" with "is $-0.31$". The conclusion "the class number does not explain the rates in general" still stands.

An observation for the authors, COMPUTED ONLY and unexplained: h/√m_t, which is proportional to L(1, χ_{−m_t}), has Spearman correlation −0.64 with the exact rate over the same 21 moduli.

Optional softening (line 1279): "not visible at any computable X" → "not visible at $10^8$, and plausibly not at any feasible $X$".

## 12. Labels and infinitude

No sentence in the section implies that any failure set is infinite:
- line 1246 says explicitly that even infinitude is open;
- line 1293 is conditional on Conjecture B;
- line 1295 says "the model predicts".

Nothing HEURISTIC is labelled PROVED. Four statements say more than the data or the literature support.

**F8 (line 1196).** "The two finite-X normalizations bracket the data within 8% at 10⁸ for every set." For {5} (obs./1st = 1.013) and {1,5} (1.003), both predictions lie below the data, and {1,5,7} is 8.1% from SD2. Replace with:
> At $10^8$ the observed counts lie between $0.96$ and $1.02$ times the first-order prediction and between $1.00$ and $1.09$ times the SD2 prediction for every set. The two normalizations bracket the data except for $\{5\}$ and $\{1,5\}$, which lie $1.3\%$ and $0.3\%$ above the first-order prediction.

In the same line, "off by 10–40%" should read "off by 10–43%"; obs./pure is 1.428 for {1,5,7}.

**F9 (line 1198).** "The residual and single-shift sets, for which no saving is in question" is an overstatement. No lower bound or asymptotic is proved for any single-shift set: each is a prime-plus-two-supports correlation. For the residual set the asymptotic rests on Hughes's unrefereed Theorem 7. Replace with:
> The residual and single-shift sets, for which the model predicts no saving (their asymptotics are also unproved, apart from Hughes's unrefereed Theorem 7 for the residual set), drift upward by 2–6% over the same range.

**F10 (line 1218).** "The model reproduces the correlations measured in the Theorem 6 section to within 1% for {1,2}, {1,3}, {2,3} and {1,2,3}." This compares with the wrong numbers. The Theorem 6 section (line 692) measures ratios of **all** failures N_S. Recomputed from `erdos_joint_failures_1e8.json`, these are 1.137, 1.781, 1.040 and 2.244 at 10⁸. Against them the model is off by 3.8%, 0.2%, 2.8% and 4.4%. The table instead uses Jacobi-branch ratios (1.177, 1.781, 1.076, 2.319), and the within-1% statement is true for those (1.0099 for {1,2,3}). Replace with:
> **Correlations.** The model reproduces the observed Jacobi-branch correlation ratios to within 1% for $\{1,2\}$, $\{1,3\}$, $\{2,3\}$ and $\{1,2,3\}$. These are not the ratios quoted in the Theorem 6 section, which use all failures $N_S$ ($1.137$, $1.781$, $1.040$, $2.244$ at $10^8$); the two coincide only for $\{1,3\}$, where $N_S=L_S$.

**F13 (line 1293).** Two fixes:
- "a positive proportion ≍ (log X)^{−|S|/2}" uses "positive proportion" for a proportion that tends to 0. Replace with "a proportion $\asymp(\log X)^{-\lvert S\rvert/2}$".
- Optional clarity: replace "no covering argument built from congruences and Jacobi or subgroup obstructions alone can succeed for any finite S" with "no argument that uses only congruence conditions on $p$ can show that a finite $S$ covers every residual prime".

**F16 (line 1246, optional).** "Iwaniec's half-dimensional lower sieve, which proves the case S = ∅" sits beside "appears to follow" in the next sentence. Use "which would give the case $S=\varnothing$" until §13 is settled.

**Labels after this report.** These changes take effect once the stated fixes are applied:

| Line | Change |
|---|---|
| 1080 | Lemma 4 and Theorem 7 → PROVED — REVIEWED (after F1–F2) |
| 1081 | positivity and convergence → PROVED — REVIEWED (after F4) |
| 1082 | local dimension → PROVED — REVIEWED |
| 1240 | proposition: as in §9 |
| 1089 | replace "Until its report is in review/…" with a link to this report |

Everything labelled HEURISTIC, CONDITIONAL, COMPUTED ONLY or OPEN keeps its label.

## 13. Iwaniec 1972: NOT CHECKED

The IMPAN page for Acta Arith. 21 (1972) 203–234 links a "Free download". That link redirects to `matwbn.icm.edu.pl/ksiazki/aa/aa21/aa21118.pdf`, which returned **HTTP 403 Forbidden** to my requests. I have not seen Iwaniec's own statement or tables. The claim Ω_{A,B,D} > 0 for (D, A, B) = (−3, −3, 4) therefore remains unverified against the primary source. The text's current handling is correct: Corollary 3 keeps its FHRSS label. Someone with library access should check Theorem 1, (1.1) and the definition of Ω directly.

## Addendum: the out-of-sample table (lines 1200–1221) and the 7 | x_3 remark (line 694)

**1. L_S is the all-Jacobi-branch count, for every set.** This holds by definition:
- L_S requires (q/m_s) = 1 for every prime q | x_s, so q | m_s is excluded, because the Jacobi symbol is 0 there. That is x_s ∈ 𝓜_{(·/m_s)}.
- Residuality is equivalent to a ∈ 𝓜_{(·/3)}. Membership forces a odd and a ≡ 1 (mod 3), hence p ≡ 1 (mod 24).
- The clause m_t < p is vacuous, since max m = 47 < 73.

For m = 15 the odd characters are (·/3) and (·/15). The (·/3) branch is dead at 2, since x₃ = a + 3 is even and (2/3) = −1. So the union of the leading branches is the (·/15) branch. Theorem 2 makes shift-3 failure exactly that branch, so N_{3} = L_{3}.

My recount reproduces all 40 values of L_S (10 sets × 10⁵, 10⁶, 10⁷, 10⁸) exactly. Git history supports "chosen before this model existed":
- the {1,2,3,5,11} table was committed in 0db3027 at 01:13;
- the model's data files are timestamped 07:23–07:43;
- the model was first committed in 1997232 at 11:32. The constants contain no fitted parameter.

**2. Claims.** The table and its labels claim only finite-range agreement:
- the heading says "COMPUTED ONLY; nothing fitted";
- the closing sentence says agreement "supports the model but does not prove it";
- the "Still drifting" numbers are reproduced: 2.49, 2.78, 2.89 and 0.94, 1.09, 1.19;
- "obs./SD2 between 1.02 and 1.09" holds: 1.024–1.088 by the repository, 1.023–1.085 by mine.

The exception is the Correlations bullet, which cites the wrong comparison numbers (F10).

The "model" column is the ratio of first-order predictions at 10⁸; the line 1215 says so. For reference, the asymptotic model ratios 𝔖_S𝔖_∅^{|S|−1}/∏𝔖_s are:

| Set | Ratio |
|---|---|
| {1,2} | 1.178 |
| {1,3} | 1.782 |
| {2,3} | 1.067 |
| {1,2,3} | 2.329 |
| {1,2,3,5} | 3.071 |
| {1,5} | 1.188 |
| {1,5,7} | 1.241 |

**3. The 7 | x_3 remark (line 694).** Every step is correct:
- 7 | x₃ ⇔ p ≡ −15 ≡ 6 (mod 7);
- then x₁ ≡ 6·4⁻¹ ≡ 5 (mod 7), a nonresidue;
- (7/15) = (7/3)(7/5) = −1.

The numbers are right: observed 1.781 (here N_S = L_S), model 1.785 (first order at 10⁸; asymptotically 1.782). The label "HEURISTIC prediction checked by computation" is correct.

---

## What I did not check

- Iwaniec 1972 (§13).
- Hughes 2026: Theorem 7, the c_R recipe, the Remark 43 quotation, and the one-shift drift ratios 1.098, 1.085, 1.073. My C_∅ = 0.207491 agrees with the quoted c_R only as a model value.
- Nath–Xie and Friedlander–Iwaniec as described in the lower-bounds paragraph.
- The heuristic remarks "level of distribution beyond X", "parity blocks…", and the norm-form route.
- The classification of the 1139 non-Jacobi shift-7 failures into subgroup traps and few-factor failures. Only their number is verified.
- The repository's exact SD2 formula. I used my own two-term normalisation (§10).
- Conjecture B itself, which is a heuristic and cannot be checked.
