# 5484: use sort_key instead of old comparison system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5484](https://github.com/sympy/sympy/issues/5484) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-05-18 |
| **Updated** | 2021-11-19 |

## Body

There are a number of things to improve with Basic.sorted_key():
* first, it should be called 'sort_key'
* it should be a method, not a classmethod, which would make as_tuple_tree() redundant
* putting all the logic into what's effectively a global function makes it inflexible and very hard to extend
* some of the code is more complicated than it needs to be
* this should replace the old comparison system rather than coexist with it

Original issue for #5484: http://code.google.com/p/sympy/issues/detail?id=2385
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

