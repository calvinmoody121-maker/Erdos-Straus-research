# Literature check: the openai/math manuscript collection (2026-12-13)

**Question.** Does the public collection at [github.com/openai/math](https://github.com/openai/math) contain the Erdős–Straus conjecture, any result of this project, or a tool that settles one of our open questions? The open questions are the pair lower bound, FHL$_\Lambda$, and the $R(X)$ asymptotic.

**Answer.** No to all three. No manuscript is about Erdős–Straus or three-term representations of $4/n$. Four families are adjacent, and none applies to our setting as stated. No status or priority entry in [claims_ledger.md](../worklog/claims_ledger.md) changes.

**One link to this project.** Hughes's preprint (arXiv:2612.15815) cites four manuscripts from this collection. Our conditional $R(X)$ asymptotic rests on its Theorem 7. That theorem uses the determinant method of Lü–Wang–Wu, whose construction, Hughes writes, "follows" one of the four, [25]. He uses nothing from either as an unproved input. Details are in Finding 3.

## What the collection is

The repository was checked at commit `0a7d702` (12 Dec 2026), under the Apache-2.0 licence. Its README describes about 748 manuscripts in 379 families, "produced by an unnamed internal OpenAI model". It also says:
- about 42% of the top-line results are formalized in Lean;
- "some of the unformalized results could have issues";
- the manuscripts are "raw research data, rather than polished academic papers".

`history.md` records that three manuscripts were withdrawn after a sign error, and that 14 others were revised. Treat every manuscript as an unrefereed preprint. A Lean statement checked against a solution module is strong evidence for the statement formalized. It is evidence only for that statement, and the `lean/docs/*.md` files say which statements are covered.

## How it was checked

- **Catalogue.** I read `README.md`, `CONTENTS.md` (the manuscript map: family summaries and every abstract) and `history.md` in full.
- **Sources.** I fetched only the LaTeX sources and the Lean scope notes, `preprints/**/*.tex`, `preprints/**/*.md` and `lean/docs/*.md`, by a sparse, blob-filtered clone into a scratch folder. That is 8,332 `.tex` files from 779 manuscript folders, including superseded versions. Nothing from the clone was executed.
- **Full-text search for Erdős–Straus terms.** The search terms were:
  - Straus, Erdős–Straus;
  - `4/n`, `\frac{4}{n}`, `\frac{4}{p}`;
  - Bradford, Elsholtz, Dahan, Yamamoto, Webb;
  - "three unit fractions";
  - Mordell together with identities or congruences;
  - Schinzel–Sierpiński.
- **Full-text search for the tools our open questions need.** The search terms were:
  - Selberg–Delange;
  - half-dimensional or semi-linear sieve;
  - sums of two squares, shifted primes;
  - the parity problem or barrier;
  - Elliott–Halberstam, Hardy–Littlewood or Bateman–Horn;
  - Matomäki–Radziwiłł, logarithmic averaging, Kneser, Landau–Ramanujan.
- **Citation links, both directions.**
  - *Collection → literature.* I searched the collection for citations of Hughes (arXiv:2612.15815), Lü–Wang–Wu (arXiv:2610.20242) and Hu–Lü–Wang–Wu (arXiv:2611.12756). None appears. The manuscripts concerned are dated September–October 2026, before Hughes's preprint.
  - *Literature → collection.* I extracted the text of Hughes's PDF (45 pages) and listed every in-text citation of its references [23]–[26]. All four are manuscripts from this collection, cited by the repository URL. A first draft of this note said that "neither cites the other". That was wrong: it rested on the first direction alone.
- **What was not done.** I did not read any of these manuscripts' proofs, and this note is not a review of them.

## Findings

**1. Nothing on Erdős–Straus.**
- All 13 files that match "Straus" cite other work: Motzkin–Straus, Euclidean Ramsey theory (Erdős–Graham–Montgomery–Rothschild–Spencer–Straus), halving lines (Erdős–Lovász–Simmons–Straus) and Cantor–Straus. Other matches are Glassey–Strauss and Hindman–Strauss.
- The eight matches for "4/n" are unrelated exponents and bounds.
- No statement of ours appears: Lemma 4, Theorems 1–7, the singular series and Conjecture B.

**2. Adjacent families.** Each claim below is quoted from `CONTENTS.md` and `lean/docs`.

| Family | Claim | Lean scope | Bearing on this project |
|---|---|---|---|
| 025, *Short Egyptian fractions* | Every $a/b$ with $1\le a\lt b$ is a sum of $O(\log\log b)$ distinct unit fractions, and this order is optimal. The family also counts expansions of $1$ and treats missing denominators. | Formalized: `lean/docs/025.md` and the `EgyptianFractions` comparator challenge. | A different problem: the worst-case *number* of terms. It says nothing about three-term representations of $4/n$. It cites Konyagin, Elsholtz and Elsholtz–Planitzer, not Erdős–Straus work. |
| 007, *Ordinary two-point correlations* | Two-point Chowla for $\lambda$ with a saving $O(X/(\log X)^c)$, $c>0$ absolute. Binary corrected Elliott: $\frac1N\sum f_1(n+h_1)f_2(n+h_2)\to0$ when one factor is uniformly non-pretentious. | Formalized: `lean/docs/007.md`. | **Not applicable.** It has two factors and no prime weight. Our pair needs a prime-weighted product of three indicators, each of density about $(\log X)^{-1/2}$, with main term $X/(\log X)^{5/2}$. An $o(X)$ statement, or a saving $(\log X)^{-c}$ with small $c$, cannot detect that main term. It does not give FHL$_\Lambda$, which Hughes's Remark 43 calls out of reach. Hughes cites it as [24] only for comparison: its saving $(\log X)^{-c}$ in Theorem 1.1, and its Theorem 1.2, which has no rate. |
| 011, *Prime-factor statistics of $p-1$* | The Poisson–Dirichlet law PD(1) for the prime factors of $p-1$; $\mu(p-1)=1$ infinitely often; $x^{1-o(1)}$ smooth shifted primes. | No `lean/docs/011.md`. | The family is about $p-1$: the sizes of its prime factors, the Möbius function and smoothness. It does not treat the residue classes of the prime factors of $(p+m)/4$. Its "twisted prime-slot correlation" is binary. At most it could be a source of technique for one-condition questions such as $R(X)$. It does not cover three correlated conditions. Hughes cites three manuscripts of this family: [25] (the PD(1) law), [23] ($\mu(p-1)=1$ infinitely often) and [26] (smooth shifted primes and totient fibers). See Finding 3. |
| 003, *Quasi-Riemann hypothesis* | Zero-free half-plane $\Re s\gt7/8$ for every Dirichlet $L$-function. A companion paper excludes real zeros in $1-c/\log q\lt\beta\lt1$, with $c$ absolute but not explicit. | Formalized: `lean/docs/003.md`. The paper's later applications are not formalized. | The family also claims the same half-plane for finite-order Hecke $L$-functions over $\mathbb Q(\sqrt{-3})$, the field of our norm form $U^2+UV+V^2$. These are still statements about single $L$-functions. It does not touch the obstruction to our pair asymptotic, which is a correlation of three factors (Hughes, Remark 43). It also gives neither a level of distribution beyond $1/2$ nor a way past parity, which is what the lower-bound question would need. |

**3. Hughes's preprint cites four manuscripts from the collection.** Our conditional $R(X)$ asymptotic rests on Theorem 7 of Hughes, *Two-point Chowla and multiplicative functions at shifted primes* (arXiv:2612.15815). His references [23]–[26] are manuscripts from this collection. The quotations below are from the text I extracted from his PDF.

| Hughes ref. | Manuscript | Family | How Hughes uses it |
|---|---|---|---|
| [23] | *Prime predecessors with an even number of prime factors* (17 Sep 2026) | 011 | Once, as background: "A common sign that cancels on a shared dilation occurs in [23]." |
| [24] | *Ordinary two-point correlations of multiplicative functions* (24 Sep 2026) | 007 | Twice, for comparison only. His bounds "compare with the saving $(\log X)^{-c}$, for an unspecified absolute $c>0$" of [24, Theorem 1.1], and with [24, Theorem 1.2], "which has no rate". |
| [25] | *The Poisson–Dirichlet law for prime predecessors* (24 Sep 2026) | 011 | Eleven times. The key one is in the "Status and sources" paragraph: "The method is the determinant method of [15], whose construction follows [25]; neither is refereed." Here [15] is Lü–Wang–Wu. His Lemma 35 "is [25, Lemma 3.3] with an explicit error term", and he proves it there. Three citations describe other preprints that use "the method of [25, 15]" (Lichtman; Jiang, Lau and Lü). Two say that his formal proofs assume no statement of [15] or [25]. The rest are a comparison ([25, Theorem 1.1]), background ([25, Theorem 3.1]) and two remarks on what his version no longer needs ([25, (4.37)]). |
| [26] | *Weighted dilation graphs, smooth shifted primes and totient fibers* (24 Sep 2026) | 011 | Once, as background: a decomposition "appears … in a different role, in [26, §4]". |

Hughes's own account of the dependence, from the end of his §1:
- "Nothing from them is used as a black box: every step of the method that we need is proved below… The formal proofs described at the end of this section likewise have no statement of [15] or [25] as a hypothesis."
- Formal statements of Theorems 1, 2, 3, 5 and 7, among others, are proved in Lean 4 (4.35.0) with Mathlib. He reports that each proof was checked by the Lean kernel and by a second, independent kernel.
- The formal proof of Theorem 7 takes four results from the literature as hypotheses:
  - Ford, [1, Theorem 1];
  - Khale's Vinogradov–Korobov zero-free region, [13, Theorem 1.1];
  - Iwaniec–Kowalski, [11, (5.80)];
  - Pollack, [28, Theorem 1.1].
- "the text of the proofs below was not itself formalized". Whether the formal statements match the printed ones "was checked by reading".

**4. Effect on this project.**
- The priority searches recorded in the ledger now also cover this collection, as of commit `0a7d702`.
- No result here was found elsewhere, so no priority entry changes.
- The dependency is unchanged, but where it comes from is now recorded. Our conditional $R(X)$ asymptotic rests on Hughes's Theorem 7. That theorem uses the determinant method of Lü–Wang–Wu, whose construction follows manuscript [25]. Both are unrefereed, and the collection's README attributes its manuscripts to an unnamed internal OpenAI model. Hughes proves the steps he needs himself, and his formal proof assumes neither. So [25] is where the method comes from, not a hypothesis of our result.
- The status of the $R(X)$ asymptotic stays **Conditional**, on an unrefereed preprint. The [claims_ledger.md](../worklog/claims_ledger.md) row now records this.

## Caveats and possible use

- The collection grows: the 12 December update added 12 manuscripts. Re-check it before any priority claim.
- Hughes writes that the Siegel–Walfisz theorem, used in his Lemma 29, makes his implied constants ineffective. Family 003 claims a zero-free half-plane $\Re s>7/8$ for every Dirichlet $L$-function, which would rule out Siegel zeros. A companion paper claims to exclude them directly, with an absolute constant $c$ whose value it does not give. These manuscripts are unrefereed. I have not checked whether either result would make the constants in our conditional $R(X)$ asymptotic effective.
- Its Lean "comparator challenge" format is worth copying for our most elementary statements. In that format, a statement file contains `sorry` and is checked against a separate solution module. Lemma 4 and Theorem 7 need only quadratic reciprocity, so a formal statement and proof of them is a feasible, independent check. That is a suggestion only; nothing has been formalized here.
- Hughes's Lean development is archived at github.com/scottdhughes/chowla-shifted-primes-lean (release v1.0.0). Its statement of his Theorem 7 has since been compared with the printed one, in [review_hughes_lean_theorem7.md](review_hughes_lean_theorem7.md). They match, and our use is an instance of it. The audit record lists five literature hypotheses, not four as this note first said. The kernel check was read in the author's record, not reproduced. Our own deduction, the analogue of Hughes's Lemma 18, is only sketched at present, so it still needs to be written out and reviewed.
