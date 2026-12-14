# 31731: multiset_combinations returns spurious empty combinations for negative n

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31731](https://github.com/sympy/sympy/issues/31731) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-12 |
| **Updated** | 2026-12-13 |

## Body

`multiset_combinations(m, n)` does not validate `n`. For a negative `n` it yields one empty list per distinct element of `m`, instead of raising an error or yielding nothing.

```python
>>> from sympy.utilities.iterables import multiset_combinations
>>> list(multiset_combinations([1, 2, 3], -1))
[[], [], []]
>>> list(multiset_combinations('abc', -2))
[[], [], []]
>>> list(multiset_combinations({0: 3, 1: 2}, -2))
[[], []]
```

A combination of negative size does not exist, so these results are wrong. They are also inconsistent with the related functions: `itertools.combinations` and `sympy.utilities.iterables.subsets` raise `ValueError` for a negative size, and `nC(3, -1)` raises `ValueError("k cannot be negative")`.

The cause is in the loop at the end of the function. For `n < 0` the `if n > N or not n` check is skipped, and `v >= n` is always true, so `yield [k]*n` (which is `[]`) runs once for every distinct element.

**Expected behaviour:** a `ValueError`, for example `n cannot be negative`, similar to the existing `counts cannot be negative` check for dict input.

SymPy version: reproduced on 1.14.0 and on current master.


