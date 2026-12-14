# 6912: rewrite should automatically chain rewrites

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6912](https://github.com/sympy/sympy/issues/6912) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2013-05-10 |
| **Updated** | 2021-11-19 |

## Body

If we have funcA.rewrite(funcB) and funcB.rewrite(funcC), then funcA.rewrite(funcC) should automatically work. We need to add some kind of automatic chaining to rewrite. This may need a deep rewrite of rewrite to do well (which is something we should do anyway).


Original issue for #6912: http://code.google.com/p/sympy/issues/detail?id=3813
Original author: https://code.google.com/u/asmeurer@gmail.com/

