# 19766: Incorrect limit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19766](https://github.com/sympy/sympy/issues/19766) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-14 |
| **Updated** | 2020-08-01 |

## Body

`limit(2**(-x)*sqrt(4**(x+1)+1),x,oo)` gives `oo`, when in fact it is `2`.
I tried, to simplify expression and move `2**(-x)` under the `sqrt`, but couldn't. What function performs this?
