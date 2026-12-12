# Copilot handoff: audit of the exact small orders

GitHub Copilot is not connected to this workspace: no Copilot tool or `gh` executable was available when this note was written. The note is a ready-to-paste task for Copilot Chat in this repository.

## Current problem

Audit the min–max sequence

$$
F(n)=\min_{a_{ij}\in\{-1,1\}}\max_{x_i\in\{-1,1\}}
\left|\sum_{i<j}a_{ij}x_ix_j\right|.
$$

The open question is whether $F(n)/n^{3/2}$ converges. An exact reformulation is

$$
F(n)=\binom n2-2R(C_n^\pm),
$$

where $C_n$ is the binary cut space of $K_n$, $C_n^\pm=C_n\cup(\mathbf1+C_n)$, and $R$ is the binary covering radius.

## Paste this task into Copilot Chat

> Independently audit `research/exact_small/exact_small_orders.py` and `research/exact_small/check_cut_code_radius.py`, plus the proof in `research/exact_small/small_orders.md`. Check the switching reduction, the global-spin reduction, the coding-theory identity, and each reported value for $2\le n\le7$; compare both output files. Then investigate exact $F(8)$: exploit symmetry or coding structure so the search is feasible, and report the proof that the search is exhaustive. Save reproducible code and output separately. Do not infer asymptotic convergence from finite values. After the exact audit, search for established results on covering radii of antipodal cut codes or cut discrepancy that relate $R(C_n^\pm)$ across different $n$; cite primary sources and separate published results from conjectures and new observations.

## Claim discipline

- Treat the social-media thread and AI-assisted GitHub repositories as leads, not authorities.
- Label exhaustive finite computations separately from asymptotic theorems.
- Do not present a finite sequence pattern as evidence of a limit without a proved bridge.
- For any claim about convergence, identify the estimate that controls the change from order $n$ to larger orders.
