import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from verify import width_condition, is_sequenceable_bruteforce, centered_repr

def test_centered():
    assert centered_repr(1, 5) == 1
    assert centered_repr(4, 5) == -1
    assert centered_repr(3, 6) == -3 or centered_repr(3, 6) == 3  # either convention ok

def test_width_implies_seq_small():
    # exhaustive for n=7
    n = 7
    from itertools import combinations
    for r in range(1, n):
        for A in combinations(range(1, n), r):
            A = list(A)
            cond, Sp, Sq = width_condition(A, n)
            if cond:
                assert is_sequenceable_bruteforce(A, n), (A, Sp, Sq)

def test_no_failures_random():
    import verify as V
    o, f = V.random_test(9, trials=500, seed=123)
    assert f == 0

if __name__ == "__main__":
    test_centered()
    test_width_implies_seq_small()
    test_no_failures_random()
    print("All tests passed.")
