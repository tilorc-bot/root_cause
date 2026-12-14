# 6386: Merge DeferredVector and MatrixSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6386](https://github.com/sympy/sympy/issues/6386) |
| **State** | open |
| **Labels** | `Bug`, `Easy to Fix`, `imported`, `matrices.expressions` |
| **Opened** | 2012-06-11 |
| **Updated** | 2019-04-21 |

## Body

Their semantics are a little different (X[i] returns different objects) however I think that the one in DeferredVector are preferable.

I am marking it as DecisionNeeded and milestone for the next release as it concerns api changes to something that was introduced before the last release.

Original issue for #6386: http://code.google.com/p/sympy/issues/detail?id=3287
Original author: https://code.google.com/u/100157245271348669141/

