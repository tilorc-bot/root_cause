# 24717: Python arithmetic operators on `MatrixExpr` should not recursively call `.doit()`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24717](https://github.com/sympy/sympy/issues/24717) |
| **State** | open |
| **Labels** | `CZI: Codegen/Biomech`, `matrices.expressions`, `simplify` |
| **Opened** | 2023-02-14 |
| **Updated** | 2023-03-13 |

## Body

Considering:
```python
>>> from sympy import symbols, Matrix, Inverse
>>> M = Matrix(2, 2, symbols('M:4'))
>>> M
Matrix([
[M0, M1],
[M2, M3]])
>>> Inverse(M)
Matrix([
[M0, M1],
[M2, M3]])**(-1)
>>> -Inverse(M)
Matrix([
[-M3/(M0*M3 - M1*M2),  M1/(M0*M3 - M1*M2)],
[ M2/(M0*M3 - M1*M2), -M0/(M0*M3 - M1*M2)]])
```

This is not expected behaviour. `-Inverse(M)` currently results in the fully expanded representation of the matrix expression being calculated. Instead, the matrix expression should be left in it's compact form similar to what is produced by:
```python
>>> from sympy import MatMul
>>> MatMul(-1, Inverse(M))
-Matrix([
[M0, M1],
[M2, M3]])**(-1)
```

The reason this is happening is because `.doit()` is being called on all arithmetic dunder methods in `MatrixExpr`, see `__neg__`:
https://github.com/sympy/sympy/blob/8e3c22aff7bfe4b514111a0ec48f3ac288edd03d/sympy/matrices/expressions/matexpr.py#L98-L99
The same is also true for `__add__`, `__mul__` etc.

The arithmetic dunder methods should be changed so that they instead call `.doit(deep=False)`.

> The idea here is just to evaluate the minus sign, since MatMul(-1, x) doesn't evaluate at all by default. But the problem is that doit() recursively calls doit by default. Really the dunder methods should be calling `doit(deep=False)`.

_See further discussion originally posted by @asmeurer in https://github.com/sympy/sympy/issues/24696#issuecomment-1428840266_
