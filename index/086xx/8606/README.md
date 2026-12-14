# 8606: Poly subs does not behave the same as Expr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8606](https://github.com/sympy/sympy/issues/8606) |
| **State** | open |
| **Labels** | `core`, `polys` |
| **Opened** | 2014-12-12 |
| **Updated** | 2019-03-23 |

## Body

``` python
>>> from sympy.abc import x, y
>>> Poly(x + sqrt(x)).subs(x,y)
Poly(y + sqrt(x), y, sqrt(x), domain='ZZ')
              ^\__ there is still an x there that wouldn't be there if the Poly was an Expr
>>> Poly(x + sqrt(x)).as_expr().subs(x,y)
sqrt(y) + y
```

