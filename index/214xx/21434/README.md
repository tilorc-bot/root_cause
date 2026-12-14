# 21434: Order of cos and convergence of series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21434](https://github.com/sympy/sympy/issues/21434) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-05-05 |
| **Updated** | 2021-10-08 |

## Body

`O(1-cos(1/x), (x,oo))` returns `1`. Shouldn't it give `O(1/x**2)`.
From this incorrect result also another incorrect result arises: `Sum(1-cos(1/x),(x,1,oo)).is_convergent()` gives `False`, when, in fact, it is convergent .
