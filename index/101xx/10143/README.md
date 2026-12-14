# 10143: Interval(-oo, oo) is not S.Reals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10143](https://github.com/sympy/sympy/issues/10143) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2015-11-16 |
| **Updated** | 2015-12-21 |

## Body

It seems like the Interval created from S.Reals should be S.Reals

``` python
>>> Interval(*S.Reals.args) is S.Reals
False
>>> Interval(*S.Reals.args) == S.Reals
True
```

