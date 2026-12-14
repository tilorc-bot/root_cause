# 22240: subs is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22240](https://github.com/sympy/sympy/issues/22240) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2021-10-09 |
| **Updated** | 2024-06-20 |

## Body

Hi, it seems that the `.subs` function is quite slow. When I have a long expression `e` (can contain nonlinear terms like `x**2, y*x*z`), calling `e.subs(some_dict)` takes some noticeable time (two sec's or so). In fact `subs` is often slower than solving  large equations. Is there something obvious that I miss ?  My main goal is to just substitute variables in the expression with concrete values,   e.g.,  `x*y.subs({x:3}) = 3*y`
