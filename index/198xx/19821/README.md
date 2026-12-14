# 19821: Powdenest doesn't denest

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19821](https://github.com/sympy/sympy/issues/19821) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-22 |
| **Updated** | 2021-12-14 |

## Body

`powdenest(((-5*n - 3)**n*(3*n + 7)**(-n))**(1/n), force=True)` leaves the expression unchanged.
