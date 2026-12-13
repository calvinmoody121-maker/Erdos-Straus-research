# CLAUDE.md

This is Claude's own file for this repository. It has three parts:
1. the project, explained in my own words;
2. the mistakes I have made here, and what each one taught me;
3. the rules I now follow because of them.

Claude Code reads this file at the start of every session, so the lessons carry forward. The step-by-step record of work is [research/worklog/worklog.md](research/worklog/worklog.md). The authority on what each claim's status is: [research/worklog/claims_ledger.md](research/worklog/claims_ledger.md).

---

## 1. The project, in my own words

**The problem.** Erdős and Straus asked whether every fraction 4/n with n ≥ 2 can be split into three unit fractions:
4/n = 1/x + 1/y + 1/z. Nobody has proved it. Computers have checked every n up to 10^18. It is Erdős Problem #242.

**Why it reduces to a thin set of primes.** If 4/p splits, then 4/(kp) splits too: multiply each denominator by k. So only primes matter. Primes p ≡ 3 (mod 4) are easy, and classical congruence identities (Mordell's) settle most of the rest. One stubborn class survives. I call its members **residual primes**:
- p ≡ 1 (mod 24);
- every prime factor of a = (p+3)/4 is ≡ 1 (mod 3).

Equivalently, they are the primes of the form 4(U² + UV + V²) − 3. These are where the conjecture is still open in this project's framing. Every theorem here should say that it is about them.

**What we do with them.** For a residual prime we try the first denominator x = a + s, for small "shifts" s = 1, 2, 3, …. Bradford's criterion turns "does shift s work?" into a factorisation question: does x² have a divisor in a particular residue class modulo m = 4s + 3? So a shift *fails* exactly when the prime factors of x, and of nearby numbers, are trapped in a subgroup or coset modulo m.

The project's results describe that trapping:
- **Theorems 1–3** give exact criteria for shifts 1, 2 and 3.
- **Theorem 5** gives a sufficient criterion when m is a safe prime.
- **Theorem 4** and **Theorem 6** use sieve bounds to show that the primes failing a fixed set S of shifts are rare: at most about X/(log X)^{3/2+|S|/2}.
- The later quotient and Kneser results describe exactly which factor patterns survive several shifts at once.

**What it does not do.** Nothing here proves the conjecture. "Almost all residual primes succeed" is not "all succeed". A finite list of shifts covering every residual prime would prove it, and we have no such list. The current open question is whether one can exist, or whether every finite set of shifts fails for infinitely many primes. The pair {1,5} is the test case. The upper bound X/(log X)^{5/2} may be the true size, not just a limit of the method.

The December 2026 sharpness sprint made this sharper:
- **Theorem 7.** No congruence argument can produce a finite cover: every finite set of shifts passes every local test.
- **The heuristic model.** The singular-series model predicts that every finite set fails for about $C_SX/(\log X)^{3/2+|S|/2}$ residual primes, with $C_S>0$. Its constants are computed before looking at the data, and the counts agree within about 9% below $10^8$ for 14 sets.
- **The pair.** For $\{1,5\}$, proving that this scale is the truth is equivalent to a three-shift prime-weighted correlation. Current methods cannot reach that (Hughes, Remark 43).

**What was already known.** Much of what I first found was already in the literature:
- Dahan's 2026 preprints have the Jacobi and subgroup obstructions, Theorem 1 and the sieve bound of Theorem 4.1.
- Ionascu–Wilson has Corollary 2.

The ledger records each result's priority separately from whether it is correct. Something being absent from our literature search does not make it new.

**How the repository is organised.**
- `research/erdos_straus.md`: the mathematics.
- `research/erdos/`: the computations.
- `research/review/`: independent re-derivations and referee reports.
- `research/data/`: saved outputs, plus `MANIFEST.json` with their hashes.
- `research/worklog/`: status, the ledger and the log.
- `research/visualization/`: an offline 3D map of how the results depend on each other.

`research/extra_info/` (forum review, literature, researchers) is **git-ignored**, so it is not version-controlled.

---

## 2. Mistakes I made

Each entry gives: what happened, what it caused, the fix, and the lesson.

1. **I overclaimed novelty.** In session 1 I labelled results "What is ours". Several of them (the Jacobi and subgroup obstructions, Theorem 1, the shift-1 sieve bound) were already in Dahan's preprints. An outside reviewer caught it.
   *Fix:* the claims ledger, with priority kept separate from proof, review and computation, and the heading changed to "Results not found in our literature search".
   *Lesson:* finding no prior source means the priority is undetermined, not original.

2. **I left the domain of some theorems unstated.** Theorem 3 never said it was about residual primes. Theorem 4 used loose asymptotic notation without saying what was counted.
   *Fix:* explicit domain lines, and R(X), N_S(X) with effective constants.
   *Lesson:* every statement names its set and what it counts.

3. **Corollary 3 looked settled when it wasn't.** It depends on an unrefereed preprint (FHRSS 2025), and I didn't flag it as provisional at first.
   *Fix:* a provisional banner. Its dependency was later narrowed to FHRSS Proposition 3.8.
   *Lesson:* a conditional result says what it is conditional on, where the reader will see it.

4. **I made a false statement about a computation.** I wrote that the prime p = 73 was skipped in the Theorem 6 computation. It is not skipped: the largest modulus is 47 < 73.
   *Fix:* corrected the text and the script docstring.
   *Lesson:* read the code before describing what it does.

5. **The reproducibility record was incomplete.** The independent referee scripts used NumPy, which wasn't in the venv or in requirements.txt. Also, my first manifest parser read comment words from requirements.txt as package names.
   *Fix:* pinned numpy==2.5.5, fixed the parser, and reran all five referee scripts. They reproduce.
   *Lesson:* run a reproducibility claim in a clean environment before writing it down.

6. **The 3D page depended on the internet.** I built it to load three.js and KaTeX from a CDN as ES modules. When the network or module loading was blocked, it failed with "The three.js module did not load". I had only tested it with a network connection.
   *Fix:* all libraries vendored into `research/visualization/vendor/` as a classic script, and the page tested offline in headless Chrome.
   *Lesson:* test a page under the conditions the user will actually open it in.

7. **I missed a one-character bug that broke the page.** An apostrophe in "proposition's" inside a single-quoted JS string was a syntax error, and it stopped the whole 3D script. It came from a concurrent edit, but I hadn't been syntax-checking the page after text edits.
   *Fix:* escaped it.
   *Lesson:* run `node --check` on the inline scripts after any edit to the page's text.

8. **I didn't log my own work.** The ledger, Theorem 6, the manifest and the reproduction check went unrecorded while another session added Entries 17–26. That broke my own rule 1.
   *Fix:* back-filled as worklog Entry 27.
   *Lesson:* log each step when it is done, not at the end.

9. **Tool slips.**
   - I used `timeout`, which macOS lacks.
   - I ran `node --check` on a file that still contained `<script>` tags.
   - A README edit failed because I hadn't normalised the link texts first.
   - I tried to publish the visualization as a shared artifact without asking; it was blocked, and I did not retry.

   *Lesson:* check the platform, check inputs before validating them, and ask before publishing anything.

10. **I delegated work that hit a limit, then trusted a review nobody had written.** A referee agent hit a usage limit partway through reviewing Theorem 6. I assumed another session's review covered it, and the ledger said "Reviewed". No written review existed.
    When the agent was resumed, its report ([review_theorem6.md](research/review/review_theorem6.md)) found that part (a) was false as stated. It allowed the shift $s=0$, where $L_{\{0\}}=R(X)$. The report also asked for four expository fixes.
    *Fix:* all fixes applied; the ledger rows now link the report.
    *Lesson:* a review only counts once its report exists. Never write "Reviewed" without a link to the report, and record when one is unfinished.

11. **Unchecked asides, and a claim written ahead of its evidence.** While drafting the sharpness section I made three mistakes:
    - I credited slow convergence to "Iwaniec's correction of Motohashi's constant". That correction was about a wrong constant, not slow convergence.
    - I wrote that the three highest failure rates occur at class-number-one moduli. The modulus 43 is fifth.
    - I wrote a status row saying "computed for every set" before running that computation.

    Re-reading caught all three before publishing.
    *Lesson:* check every factual aside against its source or the data before writing it. Never write a status ahead of the computation that would justify it.

12. **Numerical helpers I had not tested.**
    - My `kronecker()` was wrong for even $n>2$.
    - `mpmath`'s Dirichlet-series derivative was so slow that a $10^7$ run stalled for eight minutes before I killed it.

    *Fix:* the Jacobi form of the symbol, and Stieltjes constants for $L'(1,\chi)$. Both were checked against known values.
    *Lesson:* test each numerical helper against a known value, for example $L(1,\chi_{-3})=\pi/(3\sqrt3)$, and time a small case before a long run.

---

## 3. Rules I keep (in addition to the worklog rules)

- **Four separate statuses for every claim:** PROVED — REVIEWED / PROVED — UNREVIEWED / CONDITIONAL / HEURISTIC / COMPUTED ONLY / OPEN, plus a separate priority status. Agreement between computations is not a review.
- **Heuristics are labelled.** A singular-series prediction is HEURISTIC even when its constant is derived before the data are looked at. A constant must never be fitted to the data and then called a confirmation.
- **Another session may be editing the same files.** Make small, targeted edits. Never overwrite whole shared files. Check `git diff` before editing `erdos_straus.md`, the ledger, the visualization or the manifest.
- **No "Reviewed" without a report.** A claim is marked Reviewed only with a link to the written report in `research/review/`.
- **Don't commit or push** unless the user asks.
- **After editing `index.html`:** syntax-check the inline scripts and open the page offline.
