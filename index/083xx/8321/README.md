# 8321: Sum of a piecewise function is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8321](https://github.com/sympy/sympy/issues/8321) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf`, `functions.elementary.piecewise` |
| **Opened** | 2014-10-26 |
| **Updated** | 2019-03-23 |

## Body

This issue is based on the [following SO question](http://stackoverflow.com/questions/26542760/symbolic-conditional-sum).

``` python
In [3]: n = Symbol('n', integer=True, positive=True)

In [4]: p0 = Piecewise((1/(n**2), Eq(n%3, 0)), (0, True))

In [5]: p1 = Piecewise((1/(n**2), Eq(n%3, 1)), (0, True))

In [6]: p2 = Piecewise((1/(n**2), Eq(n%3, 2)), (0, True))

In [7]: Sum(p0, (n, 1, oo)).evalf()
Out[7]: 0

In [8]: Sum(p1, (n, 1, oo)).evalf()
Out[8]: 1.00000000000000

In [9]: Sum(p2, (n, 1, oo)).evalf()
Out[9]: 0.250000000000000
```

All three results are wrong.

