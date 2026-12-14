# 31252: Sum.doit drops reversed-bound cases for KroneckerDelta sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31252](https://github.com/sympy/sympy/issues/31252) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-22 |

## Body

Evaluating a `KroneckerDelta` sum with a symbolic upper bound gives the wrong result when that bound is later set below the lower bound.

```python
>>> from sympy import KroneckerDelta, Sum, symbols
>>> i, n = symbols("i n", integer=True)
>>> s = Sum(KroneckerDelta(i, 1), (i, 2, n))
>>> s.doit().subs(n, 0)
0
>>> s.subs(n, 0).doit()
-1
```

Both calls should give `-1`. Under SymPy’s convention for reversed bounds, the sum from `2` to `0` is the negative of the single term at `i = 1`. 

The delta summation rule checks whether `i = 1` lies in the forward interval `[2, n]`, so it reduces the symbolic sum to `0`.

Reproduced on SymPy 1.14.0 and `master` at `bcf9f79`.
