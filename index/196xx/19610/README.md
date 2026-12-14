# 19610: simplify is actually complicating expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19610](https://github.com/sympy/sympy/issues/19610) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-06-21 |
| **Updated** | 2020-06-24 |

## Body

`simplify(sqrt(3*sqrt(5)/2 + 7/2))` returns `sqrt(6*sqrt(5) + 14)/2`: a more complicated expression. Anyway, the correct solution should be `(3+sqrt(5))/2`.

