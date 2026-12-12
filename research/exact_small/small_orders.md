# Exact small orders and a coding-theory reformulation

**Current target:** the limit question on [MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones).  
**Reproducible artifacts:** [exact_small_orders.py](exact_small_orders.py), [exact_small_orders.json](exact_small_orders.json), [check_cut_code_radius.py](check_cut_code_radius.py), and [cut_code_radius_check.json](cut_code_radius_check.json).

## First exact values

For

$$
F(n)=\min_{a_{ij}\in\{-1,1\}}\max_{x_i\in\{-1,1\}}
\left|\sum_{1\le i<j\le n}a_{ij}x_ix_j\right|,
$$

exhaustive enumeration gives:

| $n$ | $m=\binom n2$ | $F(n)$ | antipodal cut-code radius $(m-F(n))/2$ | $F(n)/n^{3/2}$ |
|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 0 | 0.3536 |
| 3 | 3 | 3 | 0 | 0.5774 |
| 4 | 6 | 4 | 1 | 0.5000 |
| 5 | 10 | 4 | 3 | 0.3578 |
| 6 | 15 | 5 | 5 | 0.3402 |
| 7 | 21 | 9 | 6 | 0.4860 |

These values are finite data only. Their normalized values fluctuate substantially at these orders, so they do not by themselves indicate whether the limit exists.

A second bit-mask program computes the covering radius directly from Hamming distances in the antipodal cut code. It independently returns the same values $F(2),\ldots,F(7)$ through $F(n)=m-2R$.

## Why the enumeration is exhaustive

Switching a signing by vertex signs $g_i\in\{-1,1\}$, replacing $a_{ij}$ by $a_{ij}g_ig_j$, preserves the maximum: it is the same quadratic form after substituting $x_i\mapsto g_ix_i$. Choose $g_1=1$ and $g_j=a_{1j}$; every signing is therefore equivalent to one with all edges incident to vertex 1 positive. The program enumerates all $2^{\binom{n-1}{2}}$ remaining sign patterns.

The global spin flip $x\mapsto-x$ leaves every product $x_ix_j$ unchanged, so it is enough to enumerate the $2^{n-1}$ spin vectors with $x_1=1$. The program uses an early cutoff only after a signing has already reached the best known maximum, which cannot affect the minimum.

## Exact link to graph cuts and binary codes

Let $E$ be the edge set of $K_n$, with $m=|E|$. Encode each signing by a binary vector $w\in\mathbb F_2^E$, where $a_{ij}=(-1)^{w_{ij}}$. A spin vector defines a cut; let $c\in\mathbb F_2^E$ be its cut vector, with $c_{ij}=1$ exactly when $x_i\ne x_j$. Then $x_ix_j=(-1)^{c_{ij}}$, and

$$
\sum_{i<j}a_{ij}x_ix_j
=\sum_{e\in E}(-1)^{w_e+c_e}
=m-2\,d(w,c),
$$

where $d$ is Hamming distance.

There is also a direct signed-graph form. If $T=\sum_{e\in E}a_e$ is the total edge sign and $C(S)$ is the sum of signs crossing a cut $S\mid S^c$, then

$$
\sum_{i<j}a_{ij}x_ix_j=T-2C(S).
$$

Thus $F(n)=2\min_a\max_S|C(S)-T/2|$: choose signs on the edges of $K_n$ to minimize their largest cut discrepancy.

Let $C\subseteq\mathbb F_2^E$ be the binary cut space of $K_n$, and let $\mathbf1$ be the all-ones edge vector. Define the antipodal cut code $C^\pm=C\cup(\mathbf1+C)$. For each $w$,

$$
\operatorname{dist}(w,C^\pm)
=\frac{m-\max_{c\in C}|m-2d(w,c)|}{2}.
$$

Minimizing over signings $w$ gives the exact identity

$$
F(n)=m-2R(C^\pm),
$$

where $R(C^\pm)=\max_w\operatorname{dist}(w,C^\pm)$ is the covering radius. Thus the original min–max question is equivalent to asking whether

$$
\frac{\binom n2-2R(C^\pm)}{n^{3/2}}
$$

converges. This connects the problem to covering-radius questions in coding theory and to cut discrepancy in extremal graph theory.

Equivalently, convergence to $L$ would mean the covering-radius deficit has the asymptotic form

$$
R(C^\pm)=\frac{m}{2}-\frac{L}{2}n^{3/2}+o(n^{3/2}).
$$

The coding connection is not merely an analogy: it is an exact change of variables. A GitHub report linked from the X thread claims $F(11)=17$ and antipodal cut-code radius $19$; since $m=\binom{11}{2}=55$, these figures satisfy $17=55-2\cdot19$. This is a notation consistency check, not an independent verification of that finite result. A later research step can ask whether known bounds or recurrences for cut-code covering radii yield control across different $n$.

## Copilot handoff

See [copilot_handoff.md](copilot_handoff.md) for a ready-to-paste task that asks for an independent audit and the next exact computation.
