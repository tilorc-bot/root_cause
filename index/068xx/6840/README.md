# 6840: nargs should return tuple in all cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6840](https://github.com/sympy/sympy/issues/6840) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-04-11 |
| **Updated** | 2021-11-19 |

## Body


PR 1985 fixed an issue that comes about because nargs comes back as an int or a tuple. Perhaps it would be better to always return a tuple.


Original issue for #6840: http://code.google.com/p/sympy/issues/detail?id=3741
Original author: https://code.google.com/u/117933771799683895267/

