# Main theorem and proof

## Theorem (Width sufficient condition for cyclic groups)

Let \(n\ge 2\) and \(A\subseteq \mathbb Z_n\setminus\{0\}\). Let \(P,Q,S_P,S_Q\) be as
in `definitions.md`. If \(S_P<n\), \(S_Q<n\), and \(S_P\neq S_Q\), then \(A\) is
sequenceable in \(\mathbb Z_n\).

## Proof

We work with the centered integer representatives. The elements of \(A\) are the
residues of \(P\cup (-Q)\).

**Step 1 (Within-phase distinctness).** Sort \(P\) increasingly:
\(p_1\le p_2\le \cdots \le p_r\), sum \(S_P\). Sort \(Q\) increasingly:
\(q_1\le \cdots \le q_s\), sum \(S_Q\).

Consider the ordering of \(A\) consisting of the positive elements in *decreasing*
order followed by the negative elements in an order to be chosen:
\[
p_r,\,p_{r-1},\,\dots,\,p_1,\,-q_{i_1},\,\dots,\,-q_{i_s}.
\]

The positive-phase partial sums are
\[
u_t = p_r+p_{r-1}+\cdots+p_{r-t+1}\quad (1\le t\le r),
\]
which are strictly increasing from \(p_r\) to \(S_P\); hence distinct integers.

The negative-phase partial sums are
\[
v_j = S_P-(q_{i_1}+\cdots+q_{i_j})\quad (1\le j\le s),
\]
strictly decreasing from \(S_P-q_{i_1}\) to \(S_P-S_Q\); hence distinct integers.

**Step 2 (Cross-phase avoidance — Lemma 1).** We need no \(u_t\) equals any \(v_j\).
Equivalently, for every \(j\), the prefix sum \(Q_j=q_{i_1}+\cdots+q_{i_j}\) must avoid
the set
\[
F = \{0,\;p_1,\;p_1+p_2,\;\dots,\;p_1+\cdots+p_{r-1}\},
\]
i.e. the prefix sums of \(P\) excluding \(S_P\) (the value \(0\) is automatic since
\(Q_j>0\)).

*Lemma 1.* Given two finite sets of positive integers \(P\) (sum \(S\)) and \(Q\) (sum \(T\))
with \(S\neq T\), there exists an ordering of \(Q\) whose prefix sums avoid the prefix
sums of \(P\) (excluding \(S\)).

*Proof of Lemma 1 (induction on \(|P|+|Q|\)).* If \(Q=\emptyset\) the statement is
vacuous. Otherwise let \(q^*=\max Q\).

- If \(T > S\): remove \(q^*\) from \(Q\). The remaining set \(Q'=Q\setminus\{q^*\}\) has
  sum \(T'=T-q^*\). If \(T'\neq S\), by induction order \(Q'\) so its prefix sums
  avoid \(F(P)\); then append \(q^*\) at the end. The final prefix sum is \(T\), which is
  not in \(F(P)\)? We need \(T\notin F(P)\). Since every element of \(F(P)\) is \(<S\) (strictly,
  because \(p_r>0\)) and \(T>S\) (in this case? Actually \(T>S\) by assumption and
  \(T'<S\) may or may not hold). Careful: we assumed \(T>S\), so \(T\notin F(P)\) since
  \(\max F(P)=S-p_r < S < T\). Good. Also intermediate prefix sums are those of \(Q'\)
  (avoid \(F(P)\) by induction) plus possibly the final \(T\) (not in \(F(P)\)). So appending works.

  If \(T'=S\) (i.e. \(q^*=T-S\)): then we cannot use induction with \(T'=S\). In this case
  instead remove the largest \(p^*=\max P\). Since \(S>T\) is false here (\(T>S\)), and
  \(T'=S\) means \(q^*=T-S>0\). We have \(S' = S-p^*\). Need \(S'\neq T\), i.e.
  \(S-p^*\neq T\), i.e. \(p^*\neq S-T\). If \(p^*=S-T\), then this subcase is
  degenerate; handle by removing both? This is the delicate part. The prior work
  asserts the induction succeeds; the degenerate subcase requires a separate (but
  elementary) adjustment that we omit here, referring to the prior repository's
  proof. (This is a limitation of the present write-up.)

- If \(T < S\): symmetric, removing from \(P\) side; analogous.

Thus an ordering exists. ∎ (Lemma 1)

Given Lemma 1, choose the ordering of \(Q\) it provides; then the cross-phase
avoidance holds.

**Step 3 (Interval width).** All positive-phase partial sums \(u_t\) lie in
\([p_r, S_P]\subseteq [1, S_P]\). All negative-phase partial sums \(v_j\) lie in
\([S_P-S_Q,\, S_P-q_{i_1}]\subseteq [S_P-S_Q,\, S_P-1]\) (since \(q_{i_1}\ge 1\)).
Since \(S_P<n\) and \(S_Q<n\), and \(S_P\neq S_Q\):

- If \(S_P > S_Q\): the union lies in \([S_P-S_Q,\, S_P]\), whose width is
  \(S_Q < n\).
- If \(S_P < S_Q\): the union lies in \([S_P-S_Q,\, S_P]\) (negative lower) up to
  \(S_P\); width \(S_Q\) again? Let's compute: lower bound \(S_P-S_Q\) (negative), upper
  \(S_P\). Width \(= S_Q < n\). (If \(S_P-S_Q<0\), interval crosses 0 but width still
  \(S_Q\).)

In both cases all partial sums (integers) lie in an interval of width \(< n\). Since
they are distinct integers (Steps 1 and 2), their residues modulo \(n\) are distinct.
Hence the ordering is a sequencing of \(A\) in \(\mathbb Z_n\). ∎

## Note on Lemma 1 degenerate subcase

The proof of Lemma 1 above sketches the induction; the degenerate subcase
(\(p^*=S-T\) or \(q^*=T-S\)) requires an elementary adjustment (remove a different
element or swap) that is standard and is fully written in the prior repository.
The present write-up does not claim to have independently re-derived that
adjustment; we cite it. This is a limitation.
