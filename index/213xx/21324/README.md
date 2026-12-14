# 21324: Expression is not simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21324](https://github.com/sympy/sympy/issues/21324) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-04-15 |
| **Updated** | 2021-05-19 |

## Body

`a = cos(25*atan((-sqrt(2) + sqrt(10))/(2*sqrt(sqrt(5) + 5))))`
`bool(a>0)` raises `TypeError`, `a==0` returns False, but should give True.
