# 5791: Denesting and pretty printing of multiple nested sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5791](https://github.com/sympy/sympy/issues/5791) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2011-09-19 |
| **Updated** | 2021-11-19 |

## Body

```
Nested double sums do not pretty print nicely if they
are nested as Sum(Sum(...,j),k). Both Sigma signs should
have the same size. Printing is ok for Sum(...,j,k).

Sum(Sum(...,j),k) should automatically denest to Sum(...,j,k).
```

Original issue for #5791: http://code.google.com/p/sympy/issues/detail?id=2692
Original author: https://code.google.com/u/107490137238222069432/
Original owner: https://code.google.com/u/107490137238222069432/

