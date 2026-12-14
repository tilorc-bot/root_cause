# 6742: Singletons shouldn't be subclassable.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6742](https://github.com/sympy/sympy/issues/6742) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-02-15 |
| **Updated** | 2021-11-19 |

## Body

Is there a reason NumberSymbol has Singleton as a metaclass?  It adds S.NumberSymbol, which isn't very useful.  All the subclasses of NumberSymbol (like pi or exp(1)) already manually set Singleton as their metaclass.


Original issue for #6742: http://code.google.com/p/sympy/issues/detail?id=3643
Original author: https://code.google.com/u/asmeurer@gmail.com/

