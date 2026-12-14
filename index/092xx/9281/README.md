# 9281: Possible bug is_symbolic fails on matrix of matrixsymbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9281](https://github.com/sympy/sympy/issues/9281) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2015-04-11 |
| **Updated** | 2019-03-22 |

## Body

Using the symbolic test on matrices exclusively filled with matrixsymbols return false.

H = MatrixSymbol('H', 4, 4)
H_4mat = Matrix(H)

Now testing for symbols
H_4mat.is_symbolic()
returns false.

