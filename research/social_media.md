# Social media lead: min–max sign quadratic limit

**Found:** 2026-12-12  
**Platform:** X, linking to a MathOverflow question  
**Type:** open limit-existence problem; not a named conjecture

## The problem

Paata Ivanisvili's [X post](https://x.com/PI010101/status/2081070728422752329) points to his [MathOverflow question](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones), which asks whether

\[
L_n=\frac{F(n)}{n^{3/2}}
\quad\text{converges, where}\quad
F(n)=\min_{a_{ij}\in\{-1,1\}}\ 
\max_{x_1,\ldots,x_n\in\{-1,1\}}
\left|\sum_{1\le i<j\le n}a_{ij}x_ix_j\right|.
\]

Choose a sign for every edge \(ij\) of the complete graph. Among all sign choices, minimize the largest absolute value of the associated quadratic form over all sign vectors \(x\). The question is whether this minimum grows like a fixed constant times \(n^{3/2}\), with a limiting constant.

The goal is to prove that \(L_n\) converges and identify its limit, or to give significant evidence that it does not. The original MathOverflow asker explicitly says that finite computations and one-sided bounds alone are not the desired answer unless they support nonexistence.

## What the social discussion says

The X thread records several AI and human attempts in July–August 2026. Replies report partial bounds and related finite computations, while acknowledging that they do not establish the requested limit. The original MathOverflow page currently has no answer posted. Treat social-thread claims as leads, not as established theorems.

One linked public research repository, [Extremal Seidel quadratic forms](https://github.com/marcus-miccelli/seidel-quadratic-extrema), reports the window

\[
0.336493364432\ldots\le\liminf L_n
\le\limsup L_n\le\frac12.
\]

Its README describes the report as independently reconstructed and not journal peer reviewed. This is a useful map of prior attempts, but its claims need proof-level review before relying on them.

A second X-linked repository, [Antipodal cut code of \(K_{11}\)](https://github.com/CurtisAccelerate/antipodal-cut-code-k11), claims an exact computer-assisted value \(F(11)=17\). Its README explicitly says this finite result does not decide whether \(L_n\) converges.

## Search notes

- X produced this substantive open problem. The post itself directs readers to MathOverflow.
- Instagram and Threads search results were mostly recreational arithmetic posts; no comparably well-sourced open conjecture surfaced in this search.
- The strongest starting source is the original MathOverflow statement. The X thread is useful for discovering later work, while the GitHub repositories are preliminary research records rather than peer-reviewed sources.

## Small exact computations

Write \(Q_A(x)=\sum_{i<j}a_{ij}x_ix_j\). Switching signs at vertices, \(a_{ij}\mapsto a_{ij}\epsilon_i\epsilon_j\), preserves the maximum of \(|Q_A|\). Choose \(\epsilon_1=1\) and \(\epsilon_i=a_{1i}\) to make all signs incident to vertex 1 positive. Also \(Q_A(-x)=Q_A(x)\), so it is enough to check sign vectors with \(x_1=1\). This reduces an exact search to \(2^{\binom{n-1}{2}}\) sign matrices and \(2^{n-1}\) sign vectors per matrix.

Exhaustive integer enumeration gives:

| \(n\) | \(F(n)\) | \(L_n=F(n)/n^{3/2}\) |
| ---: | ---: | ---: |
| 2 | 1 | 0.353553 |
| 3 | 3 | 0.577350 |
| 4 | 4 | 0.500000 |
| 5 | 4 | 0.357771 |
| 6 | 5 | 0.340207 |
| 7 | 9 | 0.485954 |
| 8 | 10 | 0.441942 |

For \(n\le7\), all canonical sign matrices were considered, stopping a candidate's search as soon as its maximum could not improve the best value found so far. For \(n=8\), all \(2^{21}=2{,}097{,}152\) canonical matrices were checked to have at least one vector with \(|Q_A(x)|\ge10\). A matching upper bound comes from a matrix whose signs incident to vertex 1 are all positive and whose negative edges among vertices 2 through 8 are
\[
(2,3),(2,4),(2,5),(3,6),(3,7),(4,6),(4,8),(5,7),(5,8),(6,7),(6,8),(7,8),
\]
with all other edges positive. Direct evaluation over its \(2^7=128\) relevant vectors gives maximum absolute value 10. Thus \(F(8)=10\). One maximizing vector is \((1,1,-1,-1,-1,1,1,1)\), for which \(Q_A(x)=10\).

There are also simple general size-to-size bounds. Restrict any \((n+1)\)-vertex form to \(n\) vertices, and write its value as \(Q_B(x)+tC(x)\), where \(t\in\{-1,1\}\) is the added coordinate. Since \(\max(|q+c|,|q-c|)\ge|q|\), this gives \(F(n+1)\ge F(n)\). Conversely, extend an optimal \(n\)-vertex form with arbitrary signs on the \(n\) new edges; their total contribution has absolute value at most \(n\), giving \(F(n+1)\le F(n)+n\). The computed increments from \(n=2\) through \(7\) are \(2,1,0,1,4,1\), consistent with these bounds. The normalized values are plainly nonmonotone in this small range; these computations and bounds do not establish convergence.

## Coding-theory reformulation and what remains

Let \(N=\binom n2\), encode the edge signs as \(a_{ij}=(-1)^{b_{ij}}\), and encode spins as \(x_i=(-1)^{z_i}\), with \(b_{ij},z_i\in\mathbb F_2\). The cut vector \(c(z)=(z_i+z_j)_{i<j}\) then satisfies
\[
Q_A(x)=N-2d_H(b,c(z)).
\]
Let \(\mathcal C_n=\{(t+z_i+z_j)_{i<j}:t,z_1,\ldots,z_n\in\mathbb F_2\}\), the cut code together with its bitwise complements, and let \(\rho(\mathcal C_n)\) be its Hamming covering radius. Since taking the absolute value allows either a cut vector or its complement,
\[
\max_x|Q_A(x)|=N-2d_H(b,\mathcal C_n),
\qquad
F(n)=N-2\rho(\mathcal C_n).
\]
For the computed orders \(2\) through \(8\), the corresponding covering radii are \(0,0,1,3,5,6,9\). Thus the limit question is equivalently about the second-order deficit of this code's covering radius:
\[
L_n\to c
\quad\Longleftrightarrow\quad
\rho(\mathcal C_n)=\frac N2-\frac c2n^{3/2}+o(n^{3/2}).
\]
This reformulation is exact, but does not itself give the required asymptotic estimate.

One further constraint on a possible failure of convergence follows from the size-to-size bounds. A random signing and a union bound over the \(2^n\) spin vectors give \(F(n)=O(n^{3/2})\): for fixed \(x\), \(Q_A(x)\) is a sum of \(N\) independent signs, so Hoeffding's inequality makes the probability that any spin vector exceeds a sufficiently large constant times \(n^{3/2}\) less than one. Combining this boundedness with \(0\le F(n+1)-F(n)\le n\) gives \(|L_{n+1}-L_n|=O(n^{-1/2})\). Consequently the set of subsequential limits of \(L_n\) is a closed interval: if the liminf and limsup differ, vanishing successive gaps force every intermediate value to occur as a subsequential limit. This rules out isolated oscillating limit points, but it does not show that the interval has zero length.

There is a simple independent lower bound. For a fixed split \(S\sqcup T=[n]\), let
\[
\operatorname{cut}_A(S,T)=\max_{u\in\{\pm1\}^S,v\in\{\pm1\}^T}
\sum_{i\in S,j\in T}a_{ij}u_iv_j.
\]
For every \(A\), pairing \((u,v)\) with \((u,-v)\) shows \(\max_x|Q_A(x)|\ge\operatorname{cut}_A(S,T)\). If \(|S|=s\), optimizing over \(v\) and averaging over uniform \(u\) gives \(\operatorname{cut}_A(S,T)\ge(n-s)\mathbb E|S_s|\), where \(S_s\) is a sum of \(s\) independent signs. This bound is uniform in \(A\), so taking the minimum over \(A\) and then taking odd \(s\) asymptotic to \(n/3\) yields
\[
\liminf_{n\to\infty}L_n\ge \frac{2\sqrt2}{3\sqrt{3\pi}}=0.307105\ldots .
\]
This elementary bound is weaker than the stronger lower bound reported earlier, but its proof uses only averaging and the Rademacher sum asymptotic.

The most direct composition attempt also has a specific obstruction. If \(A,B\) are sign matrices on blocks of sizes \(m,n\), and \(W\in\{\pm1\}^{m\times n}\) fills the cross edges, then the combined form \(P\) satisfies
\[
\max_{x,y}|Q_P(x,y)|
=\max_{x,y}\bigl(|Q_A(x)+Q_B(y)|+|x^{\mathsf T}Wy|\bigr).
\]
Indeed, replacing \(y\) by \(-y\) preserves \(Q_B(y)\) and reverses the bridge term. Hence \(F(m+n)\le F(m)+F(n)+R(m,n)\), where \(R(m,n)=\min_W\max_{x,y}|x^{\mathsf T}Wy|\). A random \(W\) and Hoeffding's inequality with a union bound give
\[
R(m,n)\le\sqrt{2mn\bigl((m+n+1)\ln2+1\bigr)}.
\]
For comparable block sizes this is still order \((m+n)^{3/2}\), so it gives no vanishing defect after converting \(F\) to its linear-scale normalization \(H(n)=F(n)^{2/3}\). Literal subadditivity of \(H\) is already false at \(3+5\):
\[
H(8)-H(3)-H(5)=10^{2/3}-3^{2/3}-4^{2/3}=0.0416629\ldots>0.
\]
Thus the viable composition idea needs a new, correlated bridge argument that saves a power of the block size; the elementary random bridge and exact small values do not supply one.

The \(n=8\) witness gives a fully checked small illustration. Splitting its vertices \(3+5\), the two principal submatrices have caps \(3\) and \(4\), and the \(3\times5\) bridge has norm \(9\). Exhausting the \(2^{3+5-2}=64\) projective row/column switchings gives parent-cap counts \(10:1,\ 12:17,\ 14:36,\ 16:10\). Thus this one optimal parent signing has exactly one switching (up to projective equivalence) that attains cap \(10\). It demonstrates a useful finite construction, but also why a single successful switch is not an asymptotic composition proof.

For fixed \(A,B,W\), there is an exact way to state what such a bridge argument must accomplish. Let \(G=(\{\pm1\}^m/\{\pm\mathbf1\})\times(\{\pm1\}^n/\{\pm\mathbf1\})\), with coordinatewise multiplication as its group operation, let \(f(A)=\max_x|Q_A(x)|\), and set
\[
\eta(x,y)=f(A)+f(B)-|Q_A(x)+Q_B(y)|,\qquad
\zeta(x,y)=R_W-|x^{\mathsf T}Wy|,
\]
where \(R_W=\max_{x,y}|x^{\mathsf T}Wy|\). Both are nonnegative on \(G\). Switching rows and columns of \(W\) by signs \(s\in G\) translates the bridge states, giving
\[
f(P_s)=f(A)+f(B)+R_W-\min_{t\in G}\bigl(\eta(t)+\zeta(s+t)\bigr).
\]
For \(s=(p,q)\in G\), put \(W^s_{ij}=p_iW_{ij}q_j\) and \(P_s=\begin{pmatrix}A&W^s\\(W^s)^{\mathsf T}&B\end{pmatrix}\). For a target gain \(g\), count violations
\[
V_g(s)=\#\{t\in G:\eta(t)+\zeta(s+t)<g\}.
\]
If the total number of bad shell pairs \(\#\{(t,u)\in G^2:\eta(t)+\zeta(u)<g\}\) is less than \(|G|\), then the average of the integer \(V_g(s)\) over \(s\) is less than one, so some switching has \(V_g(s)=0\) and achieves gain at least \(g\). This exact averaging criterion isolates the hard step: show enough sparsity or structure among near-extremal child states and near-maximal bridge responses at the recurrence-scale gain. It is not yet a proof that such a gain exists for large comparable blocks.

## A reasonable next step

Try to prove or disprove a power-saving composition inequality for comparable blocks, for example \(H(m+n)\le H(m)+H(n)+C(m+n)^{1-\delta}\) with fixed \(C,\delta>0\). This would be sufficient: for fixed \(k\), merge \(q\) blocks of size \(k\) in a balanced binary tree. Every merge is comparable; charging each merge's \(C(\ell k)^{1-\delta}\) error equally to its \(\ell\) descendant blocks gives a total error at most \(qC_\delta k^{1-\delta}\), since \(\sum_{\ell\text{ on a leaf path}}\ell^{-\delta}\) is bounded by a geometric series. Hence
\[
\frac{H(qk)}{qk}\le\frac{H(k)}k+C_\delta k^{-\delta}.
\]
For arbitrary \(n\), take \(q=\lceil n/k\rceil\); monotonicity gives \(H(n)\le H(qk)\), and \(qk/n\to1\) as \(n\to\infty\) with \(k\) fixed. Taking \(k\) along a subsequence realizing the liminf then proves that \(H(n)/n\), and therefore \(L_n\), converges. The missing step is the power-saving inequality itself; the exact coding reformulation, elementary lower bound, and finite computations above do not provide it.

## Sources

- Paata Ivanisvili, [X post and replies](https://x.com/PI010101/status/2081070728422752329), July 25–August 2026.
- Paata Ivanisvili, [MathOverflow 413935](https://mathoverflow.net/questions/413935/min-max-of-a-quadratic-form-of-plus-minus-ones), asked January 16, 2022.
- [Extremal Seidel quadratic forms repository](https://github.com/marcus-miccelli/seidel-quadratic-extrema), research report and computation links.
- [Antipodal cut code of \(K_{11}\) repository](https://github.com/CurtisAccelerate/antipodal-cut-code-k11), finite-order computer-assisted result.
