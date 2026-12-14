# 6888: log should handle different bases symbolically

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6888](https://github.com/sympy/sympy/issues/6888) |
| **State** | open |
| **Labels** | `Enhancement`, `functions`, `imported` |
| **Opened** | 2013-04-30 |
| **Updated** | 2025-11-21 |

## Body


Currently log(x, b) returns log(x)/log(b), but I think it should just stay as log(x, b), and pretty print as log_b(x).


Original issue for #6888: http://code.google.com/p/sympy/issues/detail?id=3789
Original author: https://code.google.com/u/asmeurer@gmail.com/

