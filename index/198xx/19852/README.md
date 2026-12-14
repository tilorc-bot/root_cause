# 19852: Incorrect sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19852](https://github.com/sympy/sympy/issues/19852) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2020-07-28 |
| **Updated** | 2021-11-17 |

## Body

`Sum((4n)!/(4n+4)!, (n, 1, oo))` return nan.
