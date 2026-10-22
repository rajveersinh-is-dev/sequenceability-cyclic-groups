# Sequenceability in Cyclic Groups: A Width Sufficient Condition

**Author:** Rajveersinh Vishal Pardeshi (Independent Researcher)

## Problem

**Graham's conjecture (cyclic version, open).** For every integer \(n\ge 2\) and every
subset \(A\subseteq \mathbb Z_n\setminus\{0\}\), the elements of \(A\) can be ordered
\(a_1,\dots,a_{|A|}\) so that the partial sums \(s_k=a_1+\cdots+a_k\) are pairwise
distinct in \(\mathbb Z_n\). Such an ordering is called a *sequencing* of \(A\).

The conjecture is known for all sufficiently large primes (Pham–Sauermann, 2026,
combined with earlier work) and for sets of size at most 20 in arbitrary abelian
groups (Costa et al., 2026). It remains open for cyclic groups \(\mathbb Z_n\) with
composite \(n\) and for larger sets.

## Contribution

**Theorem (Width sufficient condition, cyclic groups).** Let \(A\subseteq \mathbb Z_n\setminus\{0\}\)
with \(n\ge 2\). Choose centered integer representatives \(\bar a\in (-(n/2),\,n/2]\) for
each \(a\in A\). Let \(P\) be the positive representatives and \(Q\) the magnitudes of the
negative representatives, with sums \(S_P=\sum P\), \(S_Q=\sum Q\). If

\[
S_P < n,\qquad S_Q < n,\qquad S_P\neq S_Q,
\]

then \(A\) is sequenceable in \(\mathbb Z_n\).

This generalizes the width sufficient condition previously established for prime
moduli (Pardeshi, *graham-distinct-partial-sums*) to all cyclic groups, including
composite moduli. The proof is an adaptation of the interval-width argument; the
generalization is that the same argument works verbatim for composite \(n\) because
it only requires the partial sums to be distinct integers lying in an interval of
length \(<n\).

**Status:** partial result. Graham's conjecture for cyclic groups remains open.
The theorem gives a sufficient condition; it does not resolve the conjecture.

## Repository map

- `README.md` — this overview
- `docs/problem_statement.md` — exact conjecture and definitions
- `docs/literature_review.md` — known results and sources
- `proofs/definitions.md` — definitions and notation
- `proofs/main_proof.md` — theorem and proof
- `src/verify.py` — constructive verification algorithm
- `tests/test_verify.py` — automated tests
- `research/research_log.md` — process record
- `research/novelty_audit.md` — novelty assessment
- `paper/main.tex` — manuscript (LaTeX)
- `paper/references.bib` — bibliography

## Reproduce

```bash
python tests/test_verify.py
```

Should print "All tests passed."

## Known limitations

- The condition \(S_P\neq S_Q\) excludes the balanced case; extending to it is open.
- Sets not satisfying the width conditions are not covered.
- Graham's conjecture for cyclic groups remains open.

## License

MIT
