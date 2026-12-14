# 6413: sqrtdenest strongly depends on the order of .args.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6413](https://github.com/sympy/sympy/issues/6413) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-07-01 |
| **Updated** | 2021-11-19 |

## Body

In a number of places, the result of sqrtdenest differs depending on the order in which the .args of the supplied expressions are traversed.  So far the experience has been that the difference in not apparently essential (I am bad at radicals, see https://github.com/sympy/sympy/pull/1395 for more solid opinions), and thus the strategy has been to explicitly sort the .args before using them.  It is necessary however to remove the cause for this dependency, instead of working around it by sorting.
```
Original issue for #6413: http://code.google.com/p/sympy/issues/detail?id=3314
Original author: https://code.google.com/u/113563971733801156517/
```
