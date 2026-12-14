# 28486: Complex root refinement with CRootOf is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28486](https://github.com/sympy/sympy/issues/28486) |
| **State** | open |
| **Labels** | `CI`, `Performance`, `calculus`, `polys` |
| **Opened** | 2025-10-19 |
| **Updated** | 2025-10-28 |

## Body

The slow `test_function_range1` test is timing out consistently in CI when it did not before. It is not clear what has changed.

This is the code that is slow in the test:
```python
In [1]: from sympy.calculus.util import function_range

In [2]: %time function_range(tan(x)**2 + tan(3*x)**2 + 1, x, S.Reals)
CPU times: user 5min 37s, sys: 8.22 s, total: 5min 45s
Wall time: 5min 46s
Out[2]: [1, ∞)
```
What is slow here is computing `all_roots` for a polynomial with ZZ_I coefficients I think. That is certainly an operation that can be made faster since the root isolation routines are very slow for complex roots.

First though we need to establish what it is that has changed. The suggestion at https://github.com/sympy/sympy/pull/28468#issuecomment-3419188768 is that it could be Python 3.13.8 vs 3.13.7 but I have just tested that and it does not seem to make any difference. The above timing was for 3.13.8 and I get the same for 3.13.7:
```python
In [2]: %time function_range(tan(x)**2 + tan(3*x)**2 + 1, x, S.Reals)
CPU times: user 5min 35s, sys: 8.38 s, total: 5min 43s
Wall time: 5min 43s
Out[2]: [1, ∞)
```

It might be a recent commit in SymPy master for example gh-28465.

This test was possibly slow before and just on the edge of timing out in CI and it is possible that GitHub Actions runners just slowed down a bit so that the test now times out. It seems that test times are not printed in CI but we should certainly add the pytest option to display the time taken for each of the slow tests.
