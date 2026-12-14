# 17972: Cannot differentiate exponentiated matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17972](https://github.com/sympy/sympy/issues/17972) |
| **State** | open |
| **Labels** | `matrices.expressions`, `tensor` |
| **Opened** | 2019-11-27 |
| **Updated** | 2023-04-06 |

## Body

The following will fail:
```python
from sympy import *
m, n, p = symbols('m n p')
A = MatrixSymbol('A', m, n)
B = MatrixSymbol('B', n, p)
C = exp(MatMul(A, B))
diff(C, A)
```
```
TypeError: Mix of Matrix and Scalar symbols
```
```python
C = (MatMul(A, B)).applyfunc(exp)
diff(C, A)
```
```
RecursionError: maximum recursion depth exceeded while calling a Python object
```
```python
D = MatMul(A, B).applyfunc(exp)
diff(trace(D.T * D), A)
```
```
RecursionError: maximum recursion depth exceeded
```
