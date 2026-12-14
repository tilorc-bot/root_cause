# 8589: difference in type of a hadamard_product on a single matrix and on two matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8589](https://github.com/sympy/sympy/issues/8589) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2014-12-09 |
| **Updated** | 2015-12-15 |

## Body

`hadamard_product()` returns matrices belonging to HadamardProduct class in case of two matrices but not on a single matrix.

``` python
>>> X, Y = MatrixSymbol('X', 3, 3), MatrixSymbol('Y', 3, 3)
>>> type(hadamard_product(X, Y))
sympy.matrices.expressions.hadamard.HadamardProduct
>>> type(hadamard_product(X))
sympy.matrices.expressions.matexpr.MatrixSymbol
>>> isinstance(hadamard_product(X, Y), HadamardProduct)
True
>>> isinstance(hadamard_product(X), HadamardProduct)
False
```

