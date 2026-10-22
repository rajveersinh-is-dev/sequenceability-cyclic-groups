"""Verification utilities for the width sufficient condition.

Provides:
- centered reps, width condition check.
- A backtracking sequenceability solver for small sets (verification only).
- Random test harness.
"""
import random


def centered_repr(a, n):
    # a in 0..n-1, nonzero
    r = a if a <= n // 2 else a - n
    if r == 0:
        r = n // 2 if (n % 2 == 0) else 0  # shouldn't happen for nonzero
    return r


def split(A, n):
    P = []
    Q = []
    for a in A:
        r = centered_repr(a, n)
        if r > 0:
            P.append(r)
        elif r < 0:
            Q.append(-r)
    return P, Q


def width_condition(A, n):
    P, Q = split(A, n)
    Sp = sum(P)
    Sq = sum(Q)
    return Sp < n and Sq < n and Sp != Sq, Sp, Sq


def is_sequenceable_bruteforce(A, n):
    """Backtracking: find ordering of A (list of residues) with distinct partial sums mod n."""
    A = list(A)
    m = len(A)
    used_idx = [False] * m
    seen = set()

    def backtrack(k, cur):
        if k == m:
            return True
        for i in range(m):
            if used_idx[i]:
                continue
            val = (cur + A[i]) % n
            if val in seen:
                continue
            # accept
            used_idx[i] = True
            seen.add(val)
            if backtrack(k + 1, val):
                return True
            seen.discard(val)
            used_idx[i] = False
        return False

    # first element: partial sum = a_i mod n; must be nonzero? distinctness only; empty sum 0 not counted
    for i in range(m):
        used_idx[i] = True
        seen.add(A[i] % n)
        if backtrack(1, A[i] % n):
            used_idx[i] = False
            seen.discard(A[i] % n)
            return True
        seen.discard(A[i] % n)
        used_idx[i] = False
    return False


def random_test(n, trials=200, seed=0):
    random.seed(seed)
    rng = random.Random(seed)
    ok_count = 0
    fail_count = 0
    for _ in range(trials):
        size = rng.randint(1, min(n - 1, 8))
        A = rng.sample(range(1, n), size)
        cond, Sp, Sq = width_condition(A, n)
        if not cond:
            continue
        seq = is_sequenceable_bruteforce(A, n)
        if not seq:
            fail_count += 1
            if fail_count <= 5:
                print("COUNTEREXAMPLE:", n, A, "Sp", Sp, "Sq", Sq)
        else:
            ok_count += 1
    return ok_count, fail_count


if __name__ == "__main__":
    # run a battery
    total_ok = 0
    total_fail = 0
    for n in [5, 6, 7, 8, 9, 10, 11, 12]:
        o, f = random_test(n, trials=300, seed=42 + n)
        total_ok += o
        total_fail += f
        print(f"n={n}: verified={o}, failures={f}")
    print("TOTAL verified:", total_ok, "failures:", total_fail)
    if total_fail > 0:
        raise SystemExit(1)
    print("All width-condition sets verified.")
