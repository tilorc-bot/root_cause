# 22662: Seems like the optional dependencies test is failing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22662](https://github.com/sympy/sympy/issues/22662) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2021-12-13 |
| **Updated** | 2021-12-14 |

## Body

For a bunch of recent PRs, it seems an optional dependency is currently failing.

This is the error:
```
 ________________________________________________________________________________
_____________ sympy/polys/tests/test_ring_series.py:test_nth_root ______________
Traceback (most recent call last):
  File "/home/runner/work/sympy/sympy/sympy/polys/tests/test_ring_series.py", line 232, in test_nth_root
    print(rs_nth_root(8*x, 3, x, 3))
  File "/home/runner/work/sympy/sympy/sympy/polys/ring_series.py", line 989, in rs_nth_root
    const = R(c**Rational(1, n))  # exponentiation with mpq object
TypeError: unsupported operand type(s) for ** or pow()
```
