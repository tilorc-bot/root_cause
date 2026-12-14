# 8670: Solving sign(n) < 2 or sign(n) <= 0 for real n

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8670](https://github.com/sympy/sympy/issues/8670) |
| **State** | open |
| **Labels** | `Enhancement` |
| **Opened** | 2014-12-21 |
| **Updated** | 2014-12-21 |

## Body

Is there any way to let the sign function "know" that is always returns numbers from the set `{-1, 0, 1}`, for real finite inputs? It may be very useful to be able to "solve" inequalities like `sign(n)<2` (True) or `sign(n)<=0`.

