# 14345: Inverse of a matrix for prime fields is not optimal

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14345](https://github.com/sympy/sympy/issues/14345) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-02-27 |
| **Updated** | 2019-02-26 |

## Body

Currently, SymPy uses adjugate matrix calculation for [inv_mod](https://github.com/sympy/sympy/blob/master/sympy/matrices/matrices.py#L2699), which requires `n^2` determinants to be calculated of matrices of size `(n-1) x (n-1)`, for a `n x n` matrix adjugate. This makes the overall complexity for inverse calculation to be `O(n^5)`.

Since, `Gaussian Elimination` works for fields, inverse of matrices in prime fields can be easily obtained in `O(n^3 lg(p))` where `lg(p)` is the time required for finding modular inverse of a number modulo `prime p`.

For practical usage, the difference will become evident as the size of matrices exceeds `30`.
