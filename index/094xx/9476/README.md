# 9476: `M.row_insert(index)` and `M.col_insert(index)` should operate correctly for all indices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9476](https://github.com/sympy/sympy/issues/9476) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2015-06-05 |
| **Updated** | 2019-03-21 |

## Body

`M.row_insert(index)` should operate correctly for all indices

```
>>> N = Matrix([ [1, 2, 3], [2, 3, 4] ])
>>> N.row_insert(-5.5, V)                                 # operates even for non-integers
Matrix([ [1, 1, 1], [1, 2, 3], [2, 3, 4] ])
```

According to documentation `row_insert: Insert one or more rows at the given row position`
This operations violates it.
Perhaps if it is Ok we should also look into making `row_insert` and `col_insert` in-place operation rather that returning new Matrices, #6992
@toolforger perhaps the issue #6992 is the one you have been referring to.

