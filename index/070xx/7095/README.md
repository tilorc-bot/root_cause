# 7095: Expectation of product of independent random expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7095](https://github.com/sympy/sympy/issues/7095) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2013-08-30 |
| **Updated** | 2019-04-17 |

## Body

The expectation of the product of independent random expressions can be brought inside the Mul.  For example:
```
E(X*Y) -> E(X)*E(Y) if X and Y are independent
```
In many cases independence can be checked very cheaply using the function sympy.stats.rv.pspace_independent.  This should result in significantly faster and simpler results.

Original issue for #7095: http://code.google.com/p/sympy/issues/detail?id=3996
Original author: https://code.google.com/u/109882876523836932473/

