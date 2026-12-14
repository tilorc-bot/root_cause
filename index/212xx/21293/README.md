# 21293: Internal function _array2matrix should behave differently

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21293](https://github.com/sympy/sympy/issues/21293) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-04-11 |
| **Updated** | 2021-04-11 |

## Body

The expressions `ArrayContraction(ArrayTensorProduct(A, a, I, b, B), (1, 2, 4, 6, 8))` is left invariant when passed to function `_array2matrix`.

`I` is the identity matrix, capital letters are matrices, lowercase letters are vectors.

I believe the correct result should be `PermuteDims(ArrayDiagonal(ArrayTensorProduct(A, a, b, B), (1, 2, 4, 6)), [0, 1, 4, 2, 3])`, thus removing the identity matrix and transforming the contraction operation into a diagonalization operation.
