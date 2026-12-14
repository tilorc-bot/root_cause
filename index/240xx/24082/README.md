# 24082: Error occurs when trying to diagonalise a dft matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24082](https://github.com/sympy/sympy/issues/24082) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2022-09-23 |
| **Updated** | 2025-11-04 |

## Body

MatrixError: Could not compute eigenvalues for
```
Matrix([[1, 1, 1, 1, 1], [1, exp(2*I*pi/5), exp(4*I*pi/5), exp(-4*I*pi/5), exp(-2*I*pi/5)], [1, exp(4*I*pi/5), exp(-2*I*pi/5), exp(2*I*pi/5), exp(-4*I*pi/5)], [1, exp(-4*I*pi/5), exp(2*I*pi/5), exp(-2*I*pi/5), exp(4*I*pi/5)], [1, exp(-2*I*pi/5), exp(-4*I*pi/5), exp(4*I*pi/5), exp(2*I*pi/5)]])
```
If you see this error, please report to SymPy issue tracker.
