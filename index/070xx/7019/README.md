# 7019: Derivative wrt to the real or imag part of a complex number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7019](https://github.com/sympy/sympy/issues/7019) |
| **State** | open |
| **Labels** | `Enhancement`, `calculus`, `imported` |
| **Opened** | 2013-07-01 |
| **Updated** | 2021-11-19 |

## Body

```
I would expect the output of 

r = symbols('r', complex=True)
diff(r, re(r))

to be 1. However, 'diff' returns 0.

If I write r as x+I*y, which I would like to avoid, then diff(r,x) works as expected.
```

Original issue for #7019: http://code.google.com/p/sympy/issues/detail?id=3920
Original author: https://code.google.com/u/t.hisch@gmail.com/

