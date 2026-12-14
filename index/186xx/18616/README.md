# 18616: sqrt is not simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18616](https://github.com/sympy/sympy/issues/18616) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-02-09 |
| **Updated** | 2020-02-23 |

## Body

`simplify(sqrt (x**2-10*x+25))` is not simplified to `Abs(x-5)`
