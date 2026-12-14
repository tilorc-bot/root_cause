# 6640: Float._new allows S.Zero to be returned

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6640](https://github.com/sympy/sympy/issues/6640) |
| **State** | open |
| **Labels** | `Bug`, `core`, `floats`, `imported` |
| **Opened** | 2012-11-30 |
| **Updated** | 2021-11-19 |

## Body


Although Float(0) returns 0.0, when Float._new encounters the mpf tuple corresponding to 0, it returns S.Zero. This is an ingrained behavior with lots of failures if it is removed. Both should probably return the same thing.


Original issue for #6640: http://code.google.com/p/sympy/issues/detail?id=3541
Original author: https://code.google.com/u/117933771799683895267/

