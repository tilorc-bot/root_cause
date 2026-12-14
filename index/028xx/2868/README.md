# 2868: integrate(Abs(x), x) doesn't get evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2868](https://github.com/sympy/sympy/issues/2868) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2014-02-03 |
| **Updated** | 2019-04-28 |

## Body

```

In [7]: integrate(Abs(x), x)
Out[7]: Integral(Abs(x), x)
```

It can be successfully integrated if we rewrite  `Abs(x)` in `Piecewise`.

```
In [12]: integrate(Abs(x).rewrite(Piecewise), x)
Out[12]: Piecewise((x**2/2, x >= 0), (-x**2/2, True))
```

This should be easy to fix.

Suggested labels: integration, Abs, EasyToFix

