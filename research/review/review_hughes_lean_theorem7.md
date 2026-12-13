# Hughes's Lean statement of Theorem 7 against the printed statement (2026-12-13)

**Question.** Our conditional $R(X)$ asymptotic rests on Theorem 7 of Hughes, *Two-point Chowla and multiplicative functions at shifted primes* (arXiv:2612.15815v1). Hughes reports Lean 4 proofs of formal versions of it, under hypotheses taken from the literature. He also says that the formal statements match the printed ones "by reading". Two things are asked here:
- Does the formal statement say what the printed Theorem 7 says?
- Does it cover the way we use the theorem?

**Answer.** Yes to both, as far as reading can establish it. The formal statement matches the printed one clause by clause. I found no difference of substance. Our use of the theorem is an instance of it. I did not reproduce the kernel check. The model evaluation that our asymptotic also needs is not part of it.

## Sources

- **Repository.** [github.com/scottdhughes/chowla-shifted-primes-lean](https://github.com/scottdhughes/chowla-shifted-primes-lean), tag `v1.0.0` (commit `3bf815d9b2b0`, released 2026-12-09), Apache-2.0. Toolchain `leanprover/lean4:v4.35.0`. It has 2,169 Lean files.
- **Files read.**
  - `docs/STATEMENTS.md` and `docs/ERRATA-AND-DEVIATIONS.md`;
  - `scripts/AuditAll.lean` and the recorded output `scripts/AuditAll.out`;
  - in `src/`: `WeightedDefs.lean`, `CramerDefs.lean`, `MobDefs.lean`, `TruncDefs.lean`, `Cof2Defs.lean`, `TypeIDefs.lean`, `RoughDefs.lean`, `MsDefs.lean` and `ZsDefs.lean`.
- **How they were handled.** The files were downloaded into a scratch folder and only read. Nothing was built or executed. In particular `lake build` was not run, because it executes code from the repository.
- **Printed statements.** Hughes §1, from the text extracted from the arXiv PDF.

## The formal statement

Theorem 7 has two formal versions: one in the form of Theorem 1 (`Weighted.WMobBody`) and one in the form of Theorem 3 (`Weighted.WCramBody`). Our $R(X)$ needs the second. From `src/WeightedDefs.lean`:

```lean
def WCramBody : Prop :=
  ∀ C : ℕ, 1 ≤ C → ∃ B0 : ℝ, ∀ (E0 η : ℝ) (fa : ℕ) (ν : ℤ), 0 ≤ E0 → 0 < η → η < 1 / 2 → 1 ≤ fa → ν ≠ 0 →
    ∃ K x0 : ℝ, ∀ x : ℝ, x0 ≤ x → ∀ (F : ℕ → ℝ) (δ : ℝ) (f : ℕ → ℂ) (w : ℝ),
      Trunc.MultNN F → (∀ n : ℕ, 1 ≤ n → F n ≤ (TypeI.tau C n : ℝ)) → 0 ≤ δ → δ ≤ (C : ℝ) →
      Density F δ E0 x → MultC f → (∀ n : ℕ, 1 ≤ n → ‖f n‖ ≤ F n) →
      Real.log x ^ B0 ≤ w → w ≤ Real.exp (Real.log x ^ (1 / 2 : ℝ)) →
      ‖∑ p ∈ (Icc 1 ⌊x⌋₊).filter Nat.Prime,
            ((Real.log (p : ℝ) : ℝ) : ℂ) * Mob.atInt f ((fa : ℤ) * (p : ℤ) + ν) -
          ∑ n ∈ Icc 1 ⌊x⌋₊, ((Cof2.Lw w n : ℝ) : ℂ) * Mob.atInt f ((fa : ℤ) * (n : ℤ) + ν)‖ ≤
        K * x * Real.log x ^ (-1 - δ / 2 + η) *
          Real.exp (∑ q ∈ (Icc 1 ⌊x⌋₊).filter Nat.Prime, F q / (q : ℝ))
```

The recorded audit output gives the type of the headline term:
```
AuditWCramFinal.wCramBody : ArcsZS.FordZeta →
  ArcsMS.KhaleZF → ArcsMS.FordHurwitz → ArcsMS.SWIK → Trunc.Pollack11 → Weighted.WCramBody
'AuditWCramFinal.wCramBody' depends on axioms: [propext, Classical.choice, Quot.sound]
```
So the only assumptions are five statements from the literature and Lean's three standard axioms. This is the author's record; I did not rerun it. The repository also records a replay by a second, independent kernel (`docs/NANODA-REPLAY.md`). There, the 32 declarations of `scripts/AuditAll.lean`, `wCramBody` among them, were checked again by the Rust kernel `nanoda`, with the same three axioms and no others. I did not rerun that either.

## Clause-by-clause comparison

The printed side is Theorem 3, as modified by Theorem 7, together with the conventions of §1. The Lean side is `WCramBody` and every definition it uses. I read all of those definitions.

| Printed | Lean | Match |
|---|---|---|
| "Fix an integer $C\ge1$" | `∀ C : ℕ, 1 ≤ C` | ✓ |
| "There is an absolute $B_0$" (Theorem 3), "with $B_0$ depending on $C$" (Theorem 7) | `∃ B0` directly after `C`, before `E0, η, a, ν` | ✓ |
| "Fix $E_0\ge0$", "fix $0<\eta<1/2$ and integers $a\ge1$ and $\nu\ne0$" | `0 ≤ E0`, `0 < η < 1/2`, `1 ≤ fa`, `ν ≠ 0` | ✓ |
| Implied constants depend on $\eta,a,\nu$, "and also on $C$ and $E_0$"; $x$ is large in terms of the fixed parameters (§1) | `∃ K x0` after those parameters, then `∀ x ≥ x0`. So the bound is uniform in $F,\delta,f,w$ | ✓ |
| "$F\ge0$ multiplicative" | `Trunc.MultNN F`: $F(1)=1$, multiplicative on coprime pairs, $F\ge0$ | ✓ |
| "$F\le d_C$" | `F n ≤ TypeI.tau C n` for $n\ge1$. Here `tau C` is Mathlib's Dirichlet power $\zeta^{C}$, which is $d_C$. The file pins $d(12)=6$, $d_3(4)=6$, $d_3(8)=10$ | ✓ |
| "$0\le\delta\le C$" | `0 ≤ δ`, `δ ≤ C` | ✓ |
| (1.1): $\sum_{y<q\le y'}F(q)/q\ge\delta\log\frac{\log y'}{\log y}-E_0$ for $2\le y<y'\le x$, over primes | `Density F δ E0 x`: for real $2\le y<y'\le x$, `δ·log(log y'/log y) − E0 ≤` the sum of $F(q)/q$ over primes $y<q\le\lfloor y'\rfloor$ | ✓ |
| "every multiplicative $f$ with $\lvert f\rvert\le F$" ($f$ need not be bounded by 1) | `MultC f` (multiplicative, complex values, no bound), and `‖f n‖ ≤ F n` for $n\ge1$ | ✓ |
| "every $w$ with $L^{B_0}\le w\le\exp(L^{1/2})$" | `log x ^ B0 ≤ w ≤ exp(log x ^ (1/2))` | ✓ |
| $\sum_{p\le x}(\log p)f(ap+\nu)$ | sum over primes in $[1,\lfloor x\rfloor]$ of `log p · atInt f (fa·p + ν)` | ✓ |
| $\sum_{n\le x}\Lambda_w(n)f(an+\nu)$, where $\Lambda_w(n)=\prod_{q\le w}\frac q{q-1}1_{q\nmid n}$ | sum over $n\in[1,\lfloor x\rfloor]$ of `Lw w n · atInt f (fa·n + ν)`. Here `Lw w n = cZ w · RZ w n`, with `cZ w` $=\prod_{p\le w}\frac p{p-1}$, and `RZ w n` $=1$ exactly when every prime factor of $n$ exceeds $w$ | ✓ |
| "Terms in which a function is evaluated at a nonpositive integer are omitted" (§1) | `atInt f m = 0` for $m\le0$ | ✓ |
| "A function … may depend on $x$" (§1) | $F,\delta,f,w$ are quantified after $x$ | ✓ |
| Error "$xL^{-1/2+\eta}$ replaced by $xL^{-1-\delta/2+\eta}\exp\bigl(\sum_{q\le x}F(q)/q\bigr)$" | `≤ K · x · (log x)^(−1−δ/2+η) · exp(∑_{q≤x prime} F q / q)` | ✓ |

**Differences found: none of substance.**
- The formal statement writes out the conventions of §1, as the paper says it does.
- The bounds on $F$ and $f$ are required only for $n\ge1$; the values at $0$ are never used.
- The statement is not vacuous. With $\delta=0$, condition (1.1) holds automatically, and for large $x$ the range of $w$ is not empty.
- `WMobBody`, the Theorem 1 form, matches the printed statement in the same way: $g$ stays multiplicative, bounded by 1, and $g(p)=-1$ for $p>\exp(L^{1-\eta})$.

## Our use is an instance of the formal statement

Take $a=1$, $\nu=3$, $C=1$ and $f=F$. Here $F$ is the multiplicative function defined on prime powers ($k\ge1$) by
- $F(2)=0$, $F(4)=1$, and $F(2^k)=0$ for $k\ge3$;
- $F(3^k)=0$;
- $F(q^k)=1$ for $q\equiv1\pmod3$, and $F(q^k)=0$ for $q\equiv2\pmod3$.

For an odd prime $p$, $F(p+3)=1$ exactly when $(p+3)/4$ is an integer whose prime factors are all $\equiv1\pmod3$, that is, when $p$ is residual. For $p=2$, $F(5)=0$. So $\sum_{p\le x}(\log p)F(p+3)$ is the log-weighted count of residual primes up to $x$. The hypotheses hold:
- $0\le F\le1=d_1$, and $F$ is multiplicative.
- (1.1) holds with $\delta=\tfrac12$ and an absolute $E_0$, by Mertens' theorem for the primes $\equiv1\pmod3$: $\sum_{q\le t,\,q\equiv1(3)}1/q=\tfrac12\log\log t+M+O(1/\log t)$ for $t\ge2$.
- $\exp\bigl(\sum_{q\le x}F(q)/q\bigr)\asymp L^{1/2}$. So the error is $O(xL^{-3/4+\eta})$, against a main term of order $xL^{-1/2}$. That is a relative saving of $L^{-1/4+\eta}$, the same as in Hughes's Corollary 8.

**What the formal statement does not give us.**
- *The model evaluation.* This is $\sum_{n\le x}\Lambda_w(n)F(n+3)\sim c\,xL^{-1/2}$, our analogue of Hughes's Lemma 18, which is still only sketched. Hughes formalized an evaluation of this kind only for sums of two squares (`SqEval`, Corollary 8), and that one takes Landau's theorem as a further hypothesis.
- *The partial summation* from the log-weighted sum to $R(X)$.

## The five literature hypotheses

| Lean name | Source | What I checked |
|---|---|---|
| `ArcsZS.FordZeta` | Ford, Theorem 1, first inequality (arXiv:1910.08209) | **Verbatim.** I read Theorem 1 in the arXiv PDF. It has both inequalities with $A=76.2$, $B=4.45$, $t\ge3$, $\tfrac12\le\sigma\le1$, and the factor $\log^{2/3}t$. The arXiv abstract omits that factor; the theorem has it. |
| `ArcsMS.FordHurwitz` | Ford, Theorem 1, second inequality | **Verbatim**, from the same reading. It covers $0<u\le1$, with $\lvert\zeta(s,u)-u^{-s}\rvert$ on the left. |
| `ArcsMS.KhaleZF` | Khale, Theorem 1.1 (arXiv:2210.06457v1) | **Verbatim.** It holds for every character modulo $q\ge3$, in the region $\sigma\ge1-1/(10.5\log q+61.5(\log\lvert t\rvert)^{2/3}(\log\log\lvert t\rvert)^{1/3})$, $\lvert t\rvert\ge10$. One caveat: a footnote of Khale's says its results depend on the calculations in Ford's 2002 zero-free-region paper, of which a version with "minor numerical corrections" exists (arXiv:1910.08205). I did not check whether the published version (Q. J. Math. 75, 2024) changed the constants. |
| `ArcsMS.SWIK` | Iwaniec–Kowalski, Corollary 5.29, (5.80) | **Not checked against the book.** The Lean form says $\lvert\sum_{n\le x}\chi(n)\mu(n)\rvert\le C_A\sqrt q\,x(\log x)^{-A}$ for primitive $\chi$ modulo $q>2$ and $x\ge2$. That is the standard uniform Siegel–Walfisz bound: trivial when $q>(\log x)^{2A}$, and Siegel–Walfisz otherwise. It is why the constants are ineffective. |
| `Trunc.Pollack11` | Pollack, Glasgow Math. J. 62 (2020), Theorem 1.1 | **Not checked against Pollack's paper.** It matches Hughes's own description of the theorem. |

Each hypothesis is at most as strong as the published result it transcribes, as far as I checked. A hypothesis stronger than its source could make the formal theorem vacuous; I found no sign of that.

## What this changes for the project

- **Before.** The comparison step of our $R(X)$ asymptotic rested on the prose proof in a 45-page unrefereed preprint.
- **Now.** It rests on a formal statement whose wording matches the printed Theorem 7. I checked that by reading, here. Its proof is kernel-checked according to the author's record, under five hypotheses; three of them I confirmed word for word against their sources.
- **The status stays CONDITIONAL.** What remains:
  1. reproduce the kernel check. This means building the project, which runs its code, so it was not done here;
  2. write out our model evaluation, the Lemma 18 analogue, and have it reviewed;
  3. check `SWIK` and `Pollack11` against their sources, and Khale's published constants.

  If 1 and 2 were done, the $R(X)$ asymptotic would rest on a machine-checked statement under published theorems, plus our own reviewed deduction.

## What was not done

- No Lean code was built or run. The audit output was read, not reproduced.
- The prose proof of Theorem 7 was not read. Hughes says it was not formalized line by line, so the kernel check and the prose are separate pieces of evidence.
- Of the 2,169 Lean files, I read only the statement and definition files listed above. Those include every definition that occurs in `WCramBody`. The intermediate targets (`Trunc.Body2`, `Trunc.BrunBody` and others) are not hypotheses of the audit term, according to its recorded type.
