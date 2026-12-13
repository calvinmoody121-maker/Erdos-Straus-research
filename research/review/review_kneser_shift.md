# Independent review: Kneser shift criterion

**Reviewed:** 2026-12-13  
**Scope:** the Kneser sufficient condition in `erdos_straus.md`, its reduction of Theorem 5, and the two \(m=31\) examples. This review does not audit Theorem 6 or claim priority for the criterion.

## Verdict

The criterion is valid on the stated domain: \(p\) residual prime, \(s\ge1\), \(m=4s+3<p\), \(x=(p+m)/4\), and a prime factor \(q_0\mid x\) with Jacobi symbol \(-1\). The test is sufficient, not necessary. In particular, failure of a Kneser inequality does not prove shift failure.

## Proof checks

- The Jacobi character is nonprincipal because \(m\equiv3\pmod4\) is not a square; its kernel \(K\) has index two. The Type I target \(-1/4\) has Jacobi symbol \(-1\), so \(q_0^{-1}(-1/4)\in K\).
- The allowed exponents for \(q_0\), other Jacobi-nonresidue factors, and Jacobi-residue factors are respectively odd, even, and unrestricted. Factoring out \(q_0\) leaves exactly the stated product set \(B\subseteq K\).
- If \(B=K\), the Type I target is attained and Lemma 1 gives a solution.
- If \(H\) is the stabilizer of \(B\ne K\), then \(H<K\). Kneser's theorem gives
  \[
  |B|\ge |H|+\sum_q(|B_qH|-|H|).
  \]
  Thus condition (K) would force \(|B|\ge|K|\), a contradiction. For a progression of length \(n_q\) and ratio \(g_q\), \(|B_qH|/|H|=\min(n_q,\operatorname{ord}_{K/H}(g_qH))\), proving the equivalent quotient test (K').
- For safe-prime \(m=2r+1\), \(K\) has prime order \(r\); the only proper subgroup is trivial. The \(\Omega_m(x)\ge r\) hypothesis forces the resulting sum to be at least \(r-1\), including the distinguished-factor exception described in the proof. Therefore Theorem 5 follows.

## \(m=31\) examples

For both \(x=2^{14}q_0\), with \(q_0=179\) or \(347\), \(K\) has order \(15\) and \(H=\langle2\rangle=\{1,2,4,8,16\}\) has order \(5\). The restricted product set is \(B=H\). At this subgroup the left side of (K) is \(0\), below \(|K|-|H|=10\) (equivalently, the quotient test has left side \(0<3-1\)).

The residues of all divisors of \(x^2\) are
\[
\{1,2,3,4,5,6,8,9,10,12,16,17,18,20,24\}.
\]
The Type I target is \(23\); the Type II targets are \(19\) and \(28\), respectively. All are absent, so both shifts fail. The independent standard-library checker is `check_kneser_shift.py`; through \(p<10^6\) and \(s\le20\), it checked 85,765 nonresidue-factor cases and 3,296 cases meeting the safe-prime threshold, with no assertion failures. Its output is `data/check_kneser_shift_1e6.json`.

## Computational independence, priority, and limitations

The checker uses only the Python standard library and imports no repository code. It independently implements primality testing, factorization, Jacobi symbols, subgroup enumeration, and divisor-residue checks, but it necessarily encodes the same mathematical characterization and Kneser inequalities. It is an independent implementation, not a fully independent derivation of the criterion.

Kneser's addition theorem is classical. This original review did not establish whether Dahan 2026b, Theorem 2.10, contains or implies the present fixed-shift criterion. A later independent comparison is recorded in [review_ratio_quotient.md](review_ratio_quotient.md): (K) implies Dahan's exact success criterion, but the reverse fails at $(n,m)=(409,59)$. Priority for (K) remains **undetermined**, not a novelty claim. The condition provides a factorization-sensitive sufficient test but neither classifies all failures nor proves the all-shift density bound in Theorem 6(b).
