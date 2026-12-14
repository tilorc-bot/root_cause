# 12006: Matrix.rref() needs an improved docstring

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12006](https://github.com/sympy/sympy/issues/12006) |
| **State** | open |
| **Labels** | `Documentation`, `matrices` |
| **Opened** | 2016-12-31 |
| **Updated** | 2026-11-22 |

## Body

This is the docstring:

```
Signature: M.rref(iszerofunc=<function _iszero at 0x7fa677a24c80>, simplify=False)
Docstring:
Return reduced row-echelon form of matrix and indices of pivot vars.

To simplify elements before finding nonzero pivots set simplify=True
(to use the default SymPy simplify function) or pass a custom
simplify function.

Examples
========

>>> from sympy import Matrix
>>> from sympy.abc import x
>>> m = Matrix([[1, 2], [x, 1 - 1/x]])
>>> m.rref()
(Matrix([
[1, 0],
[0, 1]]), [0, 1])
>>> rref_matrix, rref_pivots = m.rref()
>>> rref_matrix
Matrix([
[1, 0],
[0, 1]])
>>> rref_pivots
[0, 1]
```

Some points:

1. `iszerofunc` is not explained at all.
2. `simplify` is set to False, yet simplify will possibly be called even if this is false. This is confusing.
3. There are no example for the different forms of the kwargs.

