# Work log and working rules

This file is the running record of the Erdős–Straus work. Every step that changes a claim, a script, a data file, or a status gets an entry here. Entries are added at the bottom and never rewritten; a correction is a new entry that names the entry it corrects.

## Rules I set for myself

1. **One entry per step.** Each entry has a number, a date, what was done, which files changed, and the result.
2. **Label every claim by kind.** Each result is exactly one of:
   - **Known**: published or posted by someone else. Give the source.
   - **Proved here**: a complete proof is written in [erdos_straus.md](erdos_straus.md).
   - **Computed**: a finite computation. State the range. A computation never proves a statement about all integers.
   - **Heuristic / conjecture**: an expectation, not a proof.
3. **Reviewed or not.** A proof written here is marked *unreviewed* until a separate check (another agent, or a second independent program plus a line-by-line read) confirms it. Record who or what reviewed it.
4. **Cite sources with the date checked.** Forum posts, social media and unrefereed preprints are leads, not authorities, and are labelled as such.
5. **A failed construction is not a counterexample.** Only an $n$ with no representation at all would disprove the conjecture.
6. **Credit prior work.** Before calling something new, search for it (forum thread, arXiv, OEIS). If it turns up, say so and cite it.
7. **Reproducible.** Every computed number comes from a script in this repository, with the command that produces it.
8. **Status stays current.** When a step finishes, update [status.md](status.md) so that "done" and "not done" are always accurate.

## Files this log connects

| File | Role |
| --- | --- |
| [erdos_straus.md](erdos_straus.md) | The mathematics: statements and proofs. |
| [status.md](status.md) | What is complete and what is open, ours and others'. |
| [forum_review.md](forum_review.md) | What the erdosproblems.com thread for Problem #242 contains. |
| [literature_connections.md](literature_connections.md) | Papers and how each one connects to our results. |
| [researchers.md](researchers.md) | Researchers at MIT, Harvard, Yale, UCLA, Berkeley, Princeton, Brown and elsewhere working on this or nearby problems. |
| [visualization/index.html](visualization/index.html) | 3D picture of how the pieces fit together. |

## Log

### Entry 1 — 2026-12-13 — Picked up from the previous session

- **State found.** [erdos_straus.md](erdos_straus.md) contains: an exact construction for $p\equiv1\pmod4$ with first denominator $(p+3)/4$; the reduction to *residual* primes; Lemma 0, Lemma 1 (Bradford's criterion, known), Lemma 2 (Jacobi obstruction); Theorem 1 (shift 1), Theorem 2 (shift 3), and the Mordell corollary; searches to $10^8$ reproducing OEIS A400619/A400620 records.
- **Review state.** Lemmas 0–2: reviewed in the previous session. Theorems 1, 2 and the corollary: proved here, **unreviewed**, computed to $10^8$ with no mismatch.
- **Open items carried over.** (a) exact condition for shift 2; (b) other shifts; (c) density of shift-1 failures; (d) combining shifts inside Mordell's classes.
- **Plan for this session.**
  1. Read the erdosproblems.com thread for #242 and record what has been done there → [forum_review.md](forum_review.md).
  2. Compare it with our work → [status.md](status.md).
  3. Independent review of Theorems 1 and 2 (separate agent).
  4. Survey of researchers and papers (separate agents) → [researchers.md](researchers.md), [literature_connections.md](literature_connections.md).
  5. 3D visualization (separate agent) → [visualization/index.html](visualization/index.html).
  6. Work on shift 2 myself.
- **Files changed.** Created this file.

### Entry 2 — 2026-12-13 — Environment

- **Did.** SymPy was not installed for any system Python. Created a project virtual environment `.venv` at the repository root and installed [requirements.txt](../requirements.txt) (SymPy 1.14.0). Added `.venv/` to [.gitignore](../.gitignore).
- **Command.** `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`. All later commands use `.venv/bin/python`.

### Entry 3 — 2026-12-13 — Agents launched

Five separate agents, each with one job and one output file:

| Agent | Job | Output |
| --- | --- | --- |
| Forum reviewer | Read erdosproblems.com Problem #242 and its forum thread; compare with our notes | [forum_review.md](forum_review.md) |
| Researcher survey | Who works on Erdős–Straus, unit fractions and Erdős problems at MIT, Harvard, Yale, UCLA, Berkeley, Princeton, Brown and elsewhere | [researchers.md](researchers.md) |
| Literature | Paper-by-paper map, a priority check on our results, and the 2026 claimed proof | [literature_connections.md](literature_connections.md) |
| Referee | Independent review of Theorems 1, 2 and the corollary, with its own code | [review/review_theorems_1_2.md](review/review_theorems_1_2.md) |
| Visualization | 3D proof map and a 3D scatter of residual primes | [visualization/index.html](visualization/index.html) |

### Entry 4 — 2026-12-13 — Theorem 3: exact condition for shift 2 (proved here)

- **Result.** For a residual prime $p$ and $x=(p+11)/4$: $x$ is odd and $3\mid x$. Shift 2 fails iff (a) every prime factor of $x$ is a quadratic residue mod 11, or (b) $x=3uw$ with $u\in\{q,q',qq'\}$, $q\equiv2$, $q'\equiv6\pmod{11}$, and every prime factor of $w$ $\equiv1\pmod{11}$. Shift 2 always succeeds for $p\equiv7,10\pmod{11}$.
- **Key idea.** $a\equiv1\pmod3$ forces $3\mid x$, and $3$ generates the quadratic residues mod 11. Discrete logs turn the question into a sumset problem in $\mathbb Z/2\times\mathbb Z/5$. Case (b) is where $x$ has too few prime factors.
- **Kind.** Proved here. **Unreviewed** (sent to the referee agent, Entry 7).
- **Computed.** [erdos_shift2_check.py](erdos_shift2_check.py) `--limit 100000000 --brute 1000000`: 289372 residual primes, 0 mismatches against Lemma 1 and 0 against the brute-force divisor search below $10^6$. Failures: 76220 by (a), 12351 by (b). Runtime 48 s. Output in [data/erdos_shift2_check_1e8.json](data/erdos_shift2_check_1e8.json).
- **Side fact.** Residual primes are never $\equiv8\pmod{11}$, nor $\equiv2\pmod5$. More generally, $p\not\equiv-3\pmod\ell$ for every prime $\ell\equiv2\pmod3$.
- **Corollary 2.** Minimal shift $>3$ forces $p$ into Mordell's six classes mod 840 and $p\equiv1,2,3,4,5,6,9\pmod{11}$. This is likely known as a congruence statement; we said so in the notes.
- **Files.** [erdos_straus.md](erdos_straus.md) (new section "Theorem for shift 2"), [erdos_shift2_check.py](erdos_shift2_check.py), [data/erdos_shift2_check_1e8.json](data/erdos_shift2_check_1e8.json).

### Entry 5 — 2026-12-13 — Lemma 3: subgroup obstruction, and failure types for shifts 1–12

- **Result.** If shift $s$ works, a target lies in the subgroup $G_x$ generated by the prime factors of $x$ mod $m$. For prime-power $m$ this says nothing beyond Lemma 2, because a subgroup with a nonresidue contains $-1$. So every other failure is an *exponent failure*.
- **Kind.** Proved here. **Unreviewed.**
- **Computed.** [erdos_density_counts.py](erdos_density_counts.py) classifies the failures of shifts 1–12 for the 12105 residual primes below $3\cdot10^6$. Exponent failures occur for $s=2,4,5,\dots,12$; Lemma-3-only failures occur only at $m=51$.
- **Files.** [erdos_straus.md](erdos_straus.md) (new section "The subgroup obstruction, and what fails at other shifts"), [erdos_density_counts.py](erdos_density_counts.py), [data/erdos_density_counts_1e8.json](data/erdos_density_counts_1e8.json).

### Entry 6 — 2026-12-13 — Theorem 4: sieve upper bounds (proved here, using a standard sieve)

- **Result.** Residual primes $\le X$: $\ll X/(\log X)^{3/2}$. Those failing shift 1: $\ll X/(\log X)^2$. Those failing shifts 1 and 3: $\ll X/(\log X)^{5/2}$.
- **Kind.** Proved here, relying on the standard upper-bound sieve (Halberstam–Richert). **Unreviewed.**
- **Not proved.** That almost all residual primes succeed at shift 1. That needs a matching *lower* bound for the number of residual primes, which we do not have.
- **Computed.** The ratios to these orders are stable from $10^5$ to $10^8$: 0.237→0.229, 0.174→0.184, 0.405→0.425.

### Entry 7 — 2026-12-13 — Referee report on Theorems 1, 2 and the corollary

- **Verdict (referee agent, [review/review_theorems_1_2.md](review/review_theorems_1_2.md)).** Theorem 1 correct. Corollary correct. Theorem 2 correct with fixes: one compressed step in the last case. Every table was recomputed.
- **Its computation.** It wrote its own program (NumPy sieve, no SymPy, no repo code, full divisor enumeration). Below $10^8$: 289372 residual primes, 54226 shift-1 and 87425 shift-3 failures, the same counts as ours, with 0 mismatches. It also ran to $5\cdot10^8$ (1265577 residual primes), with 0 mismatches.
- **Applied.** The referee's exact replacement text for Theorem 2's last bullet, using Lemma 0, $(2/15)=+1$ and the divisor $t=2q_1^2q_2$. Also its remark that residual primes are never $\equiv2\pmod5$, and its scope note: the proofs need $p\equiv1\pmod8$, and $p=29$ shows this is necessary.
- **Status change.** Theorems 1 and 2 and the corollary go from *unreviewed* to **reviewed**.
- **Next.** The same referee was asked to review Theorem 3, Lemma 3, Theorem 4 and Corollary 2.

### Entry 8 — 2026-12-13 — Researcher survey received

- **Output.** [researchers.md](researchers.md), written by the survey agent.
- **Direct work found.** UCLA (Tao: Elsholtz–Tao counts; runs the erdosproblems GitHub database) and Dartmouth (Pomerance, with Weingartner). **Adjacent work:** Columbia, Stanford, Princeton. **Harvard:** only unrelated work found. **No confirmed work:** MIT, Yale, Berkeley, Brown, Cornell, Penn.
- **New leads not in our notes.** Trybushnyi arXiv:2611.14167, Dahan arXiv:2611.08717, Xu arXiv:2605.23601 and 2609.29250, Pomerance–Weingartner (2025/26). Xu's first denominator $6m+k$ is our $a+s$, a possible **priority issue** for Theorems 1–3. These were forwarded to the literature agent for its priority check.
- **Caveat.** The agent could not load erdosproblems.com, Bloom's Manchester page or the Lean repository, and used secondary pages for those.

### Entry 9 — 2026-12-13 — Theorem 5: safe-prime shifts (proved here)

- **Result.** If $m=4s+3=2r+1$ with $r$ prime, $x$ has a nonresidue prime factor, and $x$ has at least $r$ prime factors $\not\equiv\pm1\pmod m$ (with multiplicity), then shift $s$ succeeds. Proof: Cauchy–Davenport in $\mathbb Z/r$, as in Theorem 3.
- **Kind.** Proved here. **Unreviewed.**
- **Computed.** [erdos_safe_prime_check.py](erdos_safe_prime_check.py) `--limit 30000000 --smax 30`: 96724 residual primes, no counterexample for $m=7,11,23,47,59,83,107$.
- **Negative result (computed, exact).** The hypothesis "safe prime" cannot be dropped. For $m=31$, $p=11730913$ ($x=2^{14}\cdot179$) and $p=22740961$ ($x=2^{14}\cdot347$) fail shift 7 although $\Omega_{31}(x)=15=r$, because 2 has order 5 mod 31.
- **Heuristic (labelled as such).** For safe-prime shifts, exponent failures are asymptotically negligible next to Lemma 2 failures.
- **Files.** [erdos_straus.md](erdos_straus.md) (subsection "Safe-prime shifts"), [erdos_safe_prime_check.py](erdos_safe_prime_check.py), [data/erdos_safe_prime_check_3e7.json](data/erdos_safe_prime_check_3e7.json).

### Entry 10 — 2026-12-13 — Forum review received

- **Output.** [forum_review.md](forum_review.md), written by the forum agent.
- **The site.** Erdős Problem #242 is open. The site stopped showing statuses on 6 Oct 2026 and froze comments; contributions now go through expositions and Lean formalisations.
- **The thread.** 18 comments. Claimed proofs were dismissed or doubted, a Lean repository was judged "not actually a proof", and one AI-assisted partial claim has had no response. No discussion of fixed shifts.
- **Credit problem found.** While checking credit, the agent found 2026 arXiv preprints by Dahan, and Jiang's withdrawn v1, that already state Lemma 2, Lemma 3, Theorem 1 and Theorem 4 item 1.

### Entry 11 — 2026-12-13 — Literature map and priority check received; credit corrected

- **Output.** [literature_connections.md](literature_connections.md), written by the literature agent.
- **Cross-check.** The literature agent reached the same credit findings independently. A third, separate fetch of Dahan's papers confirmed Thm 2.9 (shift 1) and Thm 4.7 (Lemma 2) from partial text; the other theorem numbers rest on the two full readings. That fetch also found **no** safe-prime statement like Theorem 5, and no joint bound like Theorem 4.2.
- **Corrections made in [erdos_straus.md](erdos_straus.md)** (this corrects the claim in the old review-status paragraph that Lemma 2 and Theorem 1 were not found in the literature):
  - Lemma 2 → Known: Dahan 2026a; Jiang v1, withdrawn; Yamamoto 1965 for the Type II half.
  - Lemma 3 → Known: Dahan 2026a, Prop 4.9.
  - Theorem 1 → Known: Dahan 2026b, Thm 2.9(b),(c), posted 5 Nov 2026, before our derivation.
  - Corollary 2 → Known: Ionascu–Wilson 2011.
  - Theorem 4 item 1 → Known: Dahan 2026a, Prop 4.14. His counts 84, 606, 4540, 35750 match ours exactly.
  - Lemma 1 also credited to Dahan 2026a, Thm 2.6.
  - References added: Dahan ×2, Jiang, Ionascu–Wilson, Yamamoto, FHRSS, Pomerance–Weingartner, Trybushnyi.
- **Not found elsewhere.** Theorem 2 (shift 3), the exact Theorem 3 (shift 2), Theorem 4 items 2–3, and Theorem 5.
- **The claimed 2026 proof (Bradford).** Its covering step is asserted, not proved. No finite subfamily can cover, because each family misses the class $1$ modulo its modulus. No published response exists. Status: unverified.

### Entry 12 — 2026-12-13 — Corollary 3: almost all residual primes succeed at shift 1 (conditional)

- **Lead (literature agent).** Residual primes are exactly the primes $4(U^2+UV+V^2)-3$ with $\gcd(U,V)=1$. I proved this by hand (proof in the notes) and checked it by computation: [erdos_residual_form_check.py](erdos_residual_form_check.py) `--limit 10000000` gives 35750 primes both ways, with 0 differences. Output: [data/erdos_residual_form_check_1e7.json](data/erdos_residual_form_check_1e7.json).
- **Result.** FHRSS 2025 (arXiv:2504.20289), Thm 1.1, gives $\gg X/(\log X)^{3/2}$ such primes. With Theorem 4, the share of residual primes failing shift 1 is $O((\log X)^{-1/2})$, which tends to 0.
- **Kind.** **Conditional**: we have read only the statement of FHRSS Thm 1.1 as quoted, and have not checked its hypotheses against the paper. Recorded in the notes as Corollary 3, under "A matching lower bound".

### Entry 13 — 2026-12-13 — Status file and visualization update

- **Status file.** [status.md](status.md) rewritten with the corrected credits: done by others / done here / open.
- **Visualization.** The visualization agent delivered [visualization/index.html](visualization/index.html): a 3D proof map with 24 nodes, and a 3D scatter of all 35750 residual primes below $10^7$. Each point carries a representation checked with exact arithmetic in the browser. Checks: `node --check` passed, a headless-browser render showed no console errors, and the browser agrees with the Python data on all 35750 primes. The agent was then asked to update the proof map to today's credit changes and new results.

### Entry 14 — 2026-12-13 — Second referee report (Theorem 3, Lemma 3, Theorem 4, Theorem 5, Corollary 2)

- **Output.** [review/review_theorem3_lemma3_theorem4.md](review/review_theorem3_lemma3_theorem4.md), with two new standalone programs that use no repo code and no SymPy.
- **Verdicts.**
  - Correct: Theorem 3, Lemma 3, the Type II reformulation, Theorem 5.
  - Correct with fixes: Corollary 2, Theorem 4.
  - The remark after Lemma 3 was misleading.
- **The referee's computation.** To $10^8$ in 23 s: 289372 residual primes; shift 2 fails 88571 times (76220 by (a), 12351 by (b)), with 0 mismatches. Every proof witness was verified. Corollary 2 holds for all 11250 primes with minimal shift $>3$. The density and Lemma-3 tables match exactly. Theorem 5 was checked to $10^8$, and both $m=31$ counterexamples were confirmed (11 such failures below $10^8$).
- **Fixes applied to [erdos_straus.md](erdos_straus.md).**
  - Corollary 2: the proof now cites "never $\equiv8\pmod{11}$" and $p\ne11$.
  - Lemma 3 remark: for residual primes, $m=15,35,39$ give nothing beyond Lemma 2, because a forced factor 2, 3, 2 generates the Jacobi kernel. Only $m=51$ does.
  - Theorem 5 computation: the hypothesis is met only for $m=7,11,23$ in range, so the larger safe primes were not really tested.
  - Theorem 4: sieve form and hypotheses $(\Omega_1)$, $(\Omega_2(\kappa))$, $(R)$ written out; "$\ell$ odd" added. No theorem number is cited, because neither of us could check one against the book.
  - (b) in words: "at least one of the two present".
- **Status change.** Theorem 3, Lemma 3, Theorem 4 and Theorem 5 → **reviewed**. Corollary 2 → reviewed (and known: Ionascu–Wilson).

### Entry 15 — 2026-12-13 — FHRSS hypotheses checked; Corollary 3 upgraded

- **Did.** A separate fetch agent read the statement of Theorem 1.1 of arXiv:2504.20289 (v1).
- **Finding.** In part (1), $A$ is any nonzero integer and $B\in\mathbb N$ with $\gcd(A,B)=1$. The count is over primes, each once, and is $\asymp N/(\log N)^{3/2}$. The hypothesis "$2\mid AB$ or $D\not\equiv5\pmod8$" holds through $2\mid AB$ ($AB=-12$). No exclusion of $D=-3$ is stated. Verdict: **applies as stated**.
- **Caveat.** Its §4 on local admissibility could not be read, and FHRSS is a preprint.
- **Status change.** Corollary 3 goes from "conditional (hypotheses unchecked)" to **"proved modulo the FHRSS preprint"**. It is still unreviewed.
- **Correction to Entry 12.** Dahan uses FHRSS with discriminant $-7$, not $-3$.

### Entry 16 — 2026-12-13 — Visualization finished; session summary

- **Visualization.** [visualization/index.html](visualization/index.html) now has two views:
  - **Proof map:** 32 nodes, with statuses that match this log. Known, known/re-derived, ours-reviewed, conditional, computed, open, and unverified are each shown by both shape and colour.
  - **Residual-primes scatter:** all 35750 residual primes below $10^7$, with Theorem 3 re-asserted on every point.
  - **Checks:** `node --check` passes, and a headless-browser render shows no console errors.
- **To view it,** open the file in a browser; three.js and KaTeX load from a CDN. Links to the notes open the Markdown file.
- **Hosting.** An attempt to publish it as a private hosted page was blocked by the permission system; it was not retried. Hosting is left to the user.
- **What this session completed:**
  1. Forum review.
  2. Researcher survey.
  3. Literature map and priority check.
  4. Credit corrections: Lemma 2, Lemma 3, Theorem 1, Theorem 4.1 and Corollary 2 are known from earlier work.
  5. New results: Theorem 3 (shift 2), Theorem 4.2–4.3, Theorem 5 (safe primes), Corollary 3 (modulo the FHRSS preprint).
  6. Two independent referee reports, with all fixes applied.
  7. Visualization.
- **Next steps.** See [status.md](status.md), section C. In order:
  1. read FHRSS §4 and its proof;
  2. get Corollary 3 independently reviewed;
  3. exact exceptional shapes for shifts 4, 6, 7, 10;
  4. a Kneser-type Theorem 5 for prime $m$ that are not safe primes;
  5. a sieve bound for shifts 1–3 failing together;
  6. Lean formalisation of Theorems 2 and 3.
