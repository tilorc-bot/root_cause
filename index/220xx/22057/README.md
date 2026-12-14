# 22057: Error when converting array expression to matrix expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22057](https://github.com/sympy/sympy/issues/22057) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-09-09 |
| **Updated** | 2021-09-09 |

## Body

The expression 
`ArrayDiagonal(ArrayTensorProduct(I, x, A, B), (1, 2), (5, 6))`
returns a wrong result when passed to `convert_array_to_matrix(  )`
