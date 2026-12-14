# 25602: Convert MatrixSymbol to diagonal matrix?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25602](https://github.com/sympy/sympy/issues/25602) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2023-08-28 |
| **Updated** | 2023-09-03 |

## Body

Is it possible to define a vector `v` as a `MatrixSymbol` and then convert it to a diagonal matrix?

`DiagonalMatrix` seems to take a `nxn` matrix but I want to start with a `nx1` vector.

I'd  like to be able simplify expressions like `Diag(v) * x` -> `v.*x` (i.e. Hadamard product)

Is this possible?
