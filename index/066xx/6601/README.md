# 6601: Move _matches_commutative out of AssocOp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6601](https://github.com/sympy/sympy/issues/6601) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2012-11-13 |
| **Updated** | 2021-11-19 |

## Body

```
AssocOp._matches_commutative only makes sense for (and is only used by) Add and Mul, so it shouldn't be a method of AssocOp. For now, I think that the best thing to do would be to move it to sympy.core.exprtools, which already hosts various utilities for dealing with commutative expressions.
```

Original issue for #6601: http://code.google.com/p/sympy/issues/detail?id=3502
Original author: https://code.google.com/u/101272611947379421629/

