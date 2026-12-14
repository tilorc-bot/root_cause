# 6738: Should we remove old assumptions?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6738](https://github.com/sympy/sympy/issues/6738) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2013-02-14 |
| **Updated** | 2019-04-18 |

## Body

rlamy says 

I think it would be a serious mistake to throw away a working system (the old assumptions) for the sake of an untested one with known deficiencies (the new assumptions). It would probably be more productive to view the new assumptions as complementary to the old ones, and treat it as a given that they are intrinsically more powerful, but slower and more cumbersome to use than the old ones.

Original issue for #6738: http://code.google.com/p/sympy/issues/detail?id=3639
Original author: https://code.google.com/u/109882876523836932473/

