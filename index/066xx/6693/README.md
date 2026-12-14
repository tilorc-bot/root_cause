# 6693: factor should return unhandled expressions unchanged

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6693](https://github.com/sympy/sympy/issues/6693) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `imported`, `polys` |
| **Opened** | 2013-01-16 |
| **Updated** | 2022-09-21 |

## Body

```
>>> factor(Piecewise((x*(x+2),x<1)))
Piecewise((x**2 + 2*x, x < 1))
```
If factor is not going to work with Piecewise, it should not modify the expression. Apparently what happens is that expand is used (successfully) but nothing more is done so the unexpanded version is returned.


Original issue for #6693: http://code.google.com/p/sympy/issues/detail?id=3594
Original author: https://code.google.com/u/117933771799683895267/

