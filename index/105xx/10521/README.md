# 10521: MatrixSymbol and MatrixSlice have no row_join and col_join

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10521](https://github.com/sympy/sympy/issues/10521) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2016-02-03 |
| **Updated** | 2019-03-20 |

## Body

The row_join and col_join methods do not work on a MatrixSymbol and for slices taken from it (of type MatrixSlice).
This prevents a function written with those methods for the Matrix type to be reused on a MatrixSymbol.

