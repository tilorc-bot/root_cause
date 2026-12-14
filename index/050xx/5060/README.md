# 5060: integration works too hard

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5060](https://github.com/sympy/sympy/issues/5060) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2010-06-18 |
| **Updated** | 2026-10-21 |

## Body


As discussed in 1793, the integration routine works too hard in the sense that it carries along x-independent portions that don't need to be integrated.

Branch 1961 at smichr's github account is a proposed fix for this.


Original issue for #5060: http://code.google.com/p/sympy/issues/detail?id=1961
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

