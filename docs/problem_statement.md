# Problem statement

## Conjecture (Graham, cyclic version)

For every integer \(n\ge 2\) and every subset
\(A\subseteq \mathbb Z_n\setminus\{0\}\), there exists an ordering
\(a_1,\dots,a_m\) of \(A\) (\(m=|A|\)) such that the partial sums
\(s_k = a_1+\cdots+a_k\) are pairwise distinct in \(\mathbb Z_n\).

## Definitions

- \(\mathbb Z_n = \mathbb Z/n\mathbb Z\).
- A subset \(A\) is *sequenceable* if such an ordering exists.
- Centered representative of \(a\in\mathbb Z_n\): the unique integer
  \(\bar a\) with \(a\equiv \bar a\pmod n\) and \(-\lfloor (n-1)/2\rfloor \le
  \bar a \le \lfloor n/2\rfloor\). (For \(n\) even, reps lie in
  \(-n/2+1,\dots,n/2\); for \(n\) odd, \(-(n-1)/2,\dots,(n-1)/2\).)
  Since \(a\neq 0\), \(\bar a\neq 0\).
- \(P = \{\bar a : \bar a>0\}\), \(Q = \{-\bar a : \bar a<0\}\) (magnitudes).
- \(S_P = \sum_{p\in P} p\), \(S_Q = \sum_{q\in Q} q\).

## Verified status before research

Graham's conjecture for primes: proved for all sufficiently large primes by
Pham–Sauermann (2026) combined with earlier results for small primes.
For general abelian groups: sequenceability known for \(|A|\le 20\) (Costa et al.,
2026); for zero-sum sets \(|A|\le 22\). Cyclic composite case remains open in
general.
