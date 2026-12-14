# 29730: Interval.is_subset(Union) returns None instead of False when interval spans a gap

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29730](https://github.com/sympy/sympy/issues/29730) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2026-05-02 |
| **Updated** | 2026-05-21 |

## Body

### `Interval.is_subset(Union)` returns `None` instead of `False` when interval spans a gap

**Environment:**

- SymPy version: 1.14.0
- Python version: 3.12
  **Minimal Reproduction:**

```python
from sympy import Interval, Union

A = Interval(-5, 10)
B = Union(Interval(-9, 1), Interval(8, 10))
print(A.is_subset(B))  # Actual: None, Expected: False
```

**Problem Description:**
When checking if an `Interval` is a subset of a `Union` of `Interval`s, `is_subset` returns `None` in cases where it
should clearly return `False`.
This also indirectly breaks `Union ⊆ Union` checks. Since `Union.is_subset` just iterates over its args and calls
`fuzzy_and`, a `None` from `Interval ⊆ Union` poisons the whole result.

```text
[-5, 10] ⊆ [-9, 1] ∪ [8, 10] → None  (Expected: False, it spans the gap)
[-2, 5]  ⊆ [-9, 1] ∪ [8, 10] → None  (Expected: False, partial overlap)
[-8, 0]  ⊆ [-9, 1] ∪ [8, 10] → True  (Expected: True) ✓
[8, 9]   ⊆ [-9, 1] ∪ [8, 10] → True  (Expected: True) ✓
```

**Root Cause:**
I tracked down where this is actually failing in the 1.14.0 source code.
Interestingly, unlike older versions, a handler for `(Interval, Union)` *does* exist in
`sympy/sets/handlers/issubset.py`. The problem is that it's incomplete. It only handles three quick-reject scenarios:

```python
@is_subset_sets.register(Interval, Union)
def _(a_interval, b_u):
    if all(isinstance(s, (Interval, FiniteSet)) for s in b_u.args):
        intervals = [s for s in b_u.args if isinstance(s, Interval)]
        # 1. starts before everything
        if all(fuzzy_bool(a_interval.start < s.start) for s in intervals): return False
        # 2. ends after everything
        if all(fuzzy_bool(a_interval.end > s.end) for s in intervals): return False
        # 3. doesn't overlap anything
        if a_interval.measure.is_nonzero:
            if all(no_overlap(s, a_interval) for s in intervals): return False
```

It completely misses the "spanning a gap" case. If you look at `[-5, 10]` vs `[-9, 1] ∪ [8, 10]`:

- `-5` is not `< -9` (fails check 1)
- `10` is not `> 10` (fails check 2)
- It overlaps with both intervals (fails check 3)
  So the handler gives up and returns `None`.
  Because it returns `None`, `Set.is_subset` falls all the way down to its last resort fallback:
  `if self.intersect(other) == self`. This fallback is fundamentally broken for this case because SymPy uses structural
  equality. `Union(Interval(-5, 1), Interval(8, 10)) == Interval(-5, 10)` evaluates to `False` (different types!), so
  the check fails and we get an implicit `None`. The codebase even has a `# XXX: We shouldn't do this` comment right
  above it.
  **Proposed Fix & Verification:**
  We need to patch the `(Interval, Union)` handler to catch the gap-spanning scenario, and then use set difference (
  `A \ B == ∅`) to confidently return `True` for the rest.
  I wrote a standalone Python function below that replicates exactly what the fixed handler should do. The comments
  explain the logic in plain English.

```python
from sympy import Interval, Union, FiniteSet
from sympy.core.logic import fuzzy_bool, fuzzy_or


def fixed_is_subset_interval_union(a_interval, b_u):
    """
    Drop-in replacement for the buggy handler in issubset.py
    """
    # Only deal with Unions made of Intervals and FiniteSets
    if not all(isinstance(s, (Interval, FiniteSet)) for s in b_u.args):
        return None
    intervals = [s for s in b_u.args if isinstance(s, Interval)]
    # --- Keep the original quick checks. They are fast and correct. ---
    # If it starts before all sub-intervals, it's definitely not a subset
    if all(fuzzy_bool(a_interval.start < s.start) for s in intervals):
        return False
    # If it ends after all sub-intervals, definitely not a subset
    if all(fuzzy_bool(a_interval.end > s.end) for s in intervals):
        return False
    # If it doesn't touch any sub-interval, definitely not a subset
    if a_interval.measure.is_nonzero:
        def no_overlap(s1, s2):
            return fuzzy_or([
                fuzzy_bool(s1.end <= s2.start),
                fuzzy_bool(s1.start >= s2.end),
            ])

        if all(no_overlap(s, a_interval) for s in intervals):
            return False
    # --- HERE IS THE FIX ---
    # Check if the interval bridges two separate sub-intervals.
    # If the start point is inside sub-interval A, and the end point is 
    # inside sub-interval B (where A != B), the interval must cross the gap.
    start_covering = [s for s in intervals if s.contains(a_interval.start) is not False]
    end_covering = [s for s in intervals if s.contains(a_interval.end) is not False]
    if start_covering and end_covering:
        # If no single interval contains BOTH our start and end, we span a gap
        if not any(s in end_covering for s in start_covering):
            return False
    # For everything else, just do the math: A is a subset of B iff A minus B is empty
    remaining = a_interval
    for arg in b_u.args:
        remaining = remaining - arg
    if remaining.is_empty is True:
        return True
    if remaining.is_empty is False:
        return False
    # If boundaries are symbolic, and we can't be sure, play it safe and return None
    return None


# --- Let's prove it works ---
print(f"{'Scenario':<25} | {'Old Result':>10} | {'New Result':>10} | {'Expected':>8} | Status")
print("-" * 80)
cases = [
    (Interval(-5, 10), Union(Interval(-9, 1), Interval(8, 10)), False, "spans gap"),
    (Interval(-8, 0), Union(Interval(-9, 1), Interval(8, 10)), True, "inside 1st"),
    (Interval(8, 9), Union(Interval(-9, 1), Interval(8, 10)), True, "inside 2nd"),
    (Interval(-2, 5), Union(Interval(-9, 1), Interval(8, 10)), False, "partial overlap"),
    (Interval(-9, 1), Union(Interval(-9, 1), Interval(8, 10)), True, "endpoint match"),
    (Interval(100, 200), Union(Interval(-9, 1), Interval(8, 10)), False, "no overlap"),
]
for a, b, expected, desc in cases:
    # Simulate what the old handler returned (None if it didn't hit the 3 quick checks)
    intervals = [s for s in b.args if isinstance(s, Interval)]
    old_res = None
    if all(fuzzy_bool(a.start < s.start) for s in intervals):
        old_res = False
    elif all(fuzzy_bool(a.end > s.end) for s in intervals):
        old_res = False
    new_res = fixed_is_subset_interval_union(a, b)
    if old_res != expected and new_res == expected:
        status = "FIXED"
    elif old_res == expected and new_res == expected:
        status = "OK"
    else:
        status = "REGRESSION"
    print(f"{desc:<25} | {str(old_res):>10} | {str(new_res):>10} | {str(expected):>8} | {status}")
```

**Verification Output:**

```text
Scenario                 | Old Result | New Result | Expected | Status
--------------------------------------------------------------------------------
spans gap                |       None |      False |    False | FIXED
inside 1st               |       None |       True |     True | FIXED
inside 2nd               |       None |       True |     True | FIXED
partial overlap          |       None |      False |    False | FIXED
endpoint match           |       None |       True |     True | FIXED
no overlap               |      False |      False |    False | OK
```

Adding this gap-spanning check and the set-difference fallback directly into `sympy/sets/handlers/issubset.py` will
solve the `None` returns without breaking any existing behaviors.

