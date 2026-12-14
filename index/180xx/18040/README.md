# 18040: Shouldn't finite Range be converted into FiniteSet?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18040](https://github.com/sympy/sympy/issues/18040) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-12-11 |
| **Updated** | 2019-12-12 |

## Body

Right now the output of `Interval(0, Integer(1)/6) - Range(0,1,1)` is not Interval.lopen(0, 1/6).
