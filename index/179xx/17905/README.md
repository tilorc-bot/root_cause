# 17905: Simplify doesn't simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17905](https://github.com/sympy/sympy/issues/17905) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-11-14 |
| **Updated** | 2019-11-17 |

## Body

`simplify(sin(x)**2 - sin(2*x)*tan(x)/2)` should return 0.
How can I achieve this?
