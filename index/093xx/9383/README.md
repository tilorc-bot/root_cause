# 9383: integrate(exp(x+y*t), (t, 0, t))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9383](https://github.com/sympy/sympy/issues/9383) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2015-05-07 |
| **Updated** | 2019-03-22 |

## Body

`integrate(exp(x+y*t), (t, 0, t))` is missing the factor `exp(x)` for `y == 0`.

``` python
>>> integrate(exp(x+y*t), (t, 0, t))
Piecewise((t, y == 0), (-exp(x)/y + exp(t*y + x)/y, True))
```

