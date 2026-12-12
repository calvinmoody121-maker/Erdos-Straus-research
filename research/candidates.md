# Mathematical conjecture candidates

Research started 2026-12-12. The goal is to choose a conjecture with a clean statement and a concrete route to partial progress, then keep each claim and computation checkable.

## Shortlist

| Conjecture | Statement in brief | Current status | Why it is a candidate |
| --- | --- | --- | --- |
| [Erdős–Straus](erdos_straus.md) | Every $4/n$, $n>2$, is a sum of three positive unit fractions. | Open; it suffices to consider prime $n$. A computation checked all $n\le 10^{18}$, which is evidence rather than a proof. | Elementary equation, explicit identities, and useful factorization and congruence reductions. **Current focus.** |
| [Min–max sign quadratic limit](exact_small/small_orders.md) | Does the normalized minimum maximum of a quadratic form on sign vectors converge? | The linked MathOverflow question has no posted answer. Social and GitHub discussions report partial bounds, but no proof of convergence or nonconvergence. | Found through an X post; a concrete, current open problem with existing work to audit. Paused. |
| [Oppermann](https://mathworld.wolfram.com/OppermannsConjecture.html) | For every $n\ge2$, each interval $(n(n-1),n^2)$ and $(n^2,n(n+1))$ contains a prime. | Open. A 2025 computation checked the corresponding prime intervals through about $7.05\times10^{13}$. | Very short statement; a natural computational and analytic number theory problem. |
| [Strong Goldbach](https://mathworld.wolfram.com/GoldbachConjecture.html) | Every even integer at least 4 is a sum of two primes. | Open; computation has checked values below $4\times10^{18}$. | Easy to state and explore computationally, but likely a much less tractable first proof project. |

The status and verification bounds above are from the linked references and were checked on 2026-12-12. Finite verification never proves a claim about all integers.

## Selection

The current focus is the [Erdős–Straus conjecture](erdos_straus.md): an exact construction handles most primes $p\equiv1\pmod4$, and the open work is to understand the residual primes it misses.

The min–max sign quadratic limit was investigated first. That work produced exact values for small $n$ and an exact translation into a coding-theory covering-radius problem; see [exact_small/small_orders.md](exact_small/small_orders.md). It is paused, not abandoned.

## Sources

- Thomas F. Bloom, [Erdős Problem #242](https://www.erdosproblems.com/forum/thread/242): statement, open status, prime reduction, and reported verification through $10^{18}$.
- Wolfram MathWorld, [Oppermann's Conjecture](https://mathworld.wolfram.com/OppermannsConjecture.html): statement, status, and 2025 computation.
- Wolfram MathWorld, [Goldbach Conjecture](https://mathworld.wolfram.com/GoldbachConjecture.html): statement, status, and computation record.
