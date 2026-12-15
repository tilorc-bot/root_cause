from itertools import combinations

from sympy.functions.combinatorial.numbers import nC
from sympy.utilities.iterables import multiset_combinations, subsets


failed = False


def check(name, compute, expected):
    global failed
    try:
        result = compute()
    except Exception as exc:
        if expected is ValueError and isinstance(exc, ValueError):
            print(f"OK [{name}]")
            return
        detail = f"{type(exc).__name__}: {exc}".replace("\n", " ")
        print(f"BUG [{name}] exception: {detail[:500]}")
    else:
        if result == expected:
            print(f"OK [{name}]")
            return
        target = "ValueError" if expected is ValueError else repr(expected)
        detail = f"gave {result!r}, expected {target}"
        print(f"BUG [{name}] wrong-result: {detail[:500]}")
    failed = True


def check_multiset(name, multiset, size, expected):
    check(name, lambda: list(multiset_combinations(multiset, size)), expected)


check_multiset("list n=-1", [1, 2, 3], -1, ValueError)
check_multiset("string n=-2", "abc", -2, ValueError)
check_multiset("counts n=-2", {0: 3, 1: 2}, -2, ValueError)

# Vary the number of distinct elements, including no elements at all.
check_multiset("one distinct element n=-1", "aaa", -1, ValueError)
check_multiset("repeated unhashable elements n=-1", [[1], [2], [1]], -1, ValueError)
check_multiset("empty input n=-1", [], -1, ValueError)

# Only size zero has the empty combination, exactly once.
check_multiset("empty input n=0", [], 0, [[]])
check_multiset("list n=0", [1, 2, 3], 0, [[]])
check_multiset("string n=1", "aab", 1, [["a"], ["b"]])
check_multiset("counts n=2", {0: 3, 1: 2}, 2, [[0, 0], [0, 1], [1, 1]])
check_multiset("size exceeds population", "abc", 4, [])

# Compare the other invalid inputs and related APIs cited in the issue.
check_multiset("negative multiplicity", {0: 3, 1: -1}, 2, ValueError)
check("itertools.combinations n=-1", lambda: list(combinations("abc", -1)), ValueError)
check("subsets n=-1", lambda: list(subsets("abc", -1)), ValueError)
check("nC(3, -1)", lambda: nC(3, -1), ValueError)

raise SystemExit(int(failed))
