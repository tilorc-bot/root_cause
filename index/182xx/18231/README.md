# 18231: trigsimp doesn't simplify completely

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18231](https://github.com/sympy/sympy/issues/18231) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-01-04 |
| **Updated** | 2020-01-04 |

## Body

`trigsimp((cos(x-pi*cos(x))-cos(x+pi*cos(x)))*cos(x))` gives `2sin(x)cos(x)sin(pi*cos(x))` and `trigsimp(trigsimp((cos(x-pi*cos(x))-cos(x+pi*cos(x)))*cos(x)))` gives `sin(2x)sin(pi*cos(x))`
