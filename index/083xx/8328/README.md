# 8328: Sum(sin(n), (n, 0, oo)) seems wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8328](https://github.com/sympy/sympy/issues/8328) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf`, `series` |
| **Opened** | 2014-10-27 |
| **Updated** | 2019-03-24 |

## Body

I am actually not quite sure what is the sum of `sin(n)` (I don't think the partial sums converge), but sympy's result seems wrong:

``` python
In [3]: n = Symbol('n', integer=True, positive=True)

In [4]: Sum(sin(n), (n, 0, oo)).evalf()
Out[4]: 0.e+129
```

and sympy claims `0.e+129 == 0`.

