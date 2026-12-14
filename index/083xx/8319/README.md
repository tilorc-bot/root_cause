# 8319: product(1/n, (n, 1, oo)) returns nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8319](https://github.com/sympy/sympy/issues/8319) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2014-10-26 |
| **Updated** | 2019-03-24 |

## Body

``` python
In [3]: n = Symbol('n', integer=True, positive=True)

In [4]: product(1/n, (n, 1, oo))
Out[4]: nan
```

The result should be 0.

