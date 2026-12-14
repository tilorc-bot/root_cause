# 6679: Cleanup as_real_imag

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6679](https://github.com/sympy/sympy/issues/6679) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-01-02 |
| **Updated** | 2021-11-19 |

## Body

Recently expand was refactored, so that no expand function does deep calls, but all of that is handled by the Expr expand method.  I didn't get a chance to refactor as_real_imag in the same way, but it should be.  See https://github.com/sympy/sympy/pull/1431 , and the code/documentation of expand() and _expand_hint() in expr.py. Note that as_real_imag is the backbone of re() and im(), as well as expand(complex=True). Issue 3329 is related here.

Original issue for #6679: http://code.google.com/p/sympy/issues/detail?id=3580
Original author: https://code.google.com/u/asmeurer@gmail.com/

