# 6275: document why 0*oo is nan but 0*x goes directly to 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6275](https://github.com/sympy/sympy/issues/6275) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `core`, `imported` |
| **Opened** | 2012-03-22 |
| **Updated** | 2021-11-19 |

## Body

Although 0*x returns 0 for vanilla x, `0*oo` returns nan. If the latter is correct then `0*x` should remain unsimplified, and if the former is correct, `0*oo` should be zero, too.

Original issue for #6275: http://code.google.com/p/sympy/issues/detail?id=3176
Original author: https://code.google.com/u/117933771799683895267/

