# 17138: lambdify does not work with HadamardProduct

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17138](https://github.com/sympy/sympy/issues/17138) |
| **State** | open |
| **Labels** | `matrices.expressions`, `printing`, `utilities.lambdify` |
| **Opened** | 2019-07-01 |
| **Updated** | 2019-07-29 |

## Body

sympy version 1.4
python 3.6.7

```python
from sympy import Matrix, MatrixSymbol, Symbol, HadamardProduct, lambdify
n = Symbol('n')
A = MatrixSymbol('A', n, n)
B = MatrixSymbol('B', n, n)

expr = lambdify((n, A, B), HadamardProduct(A * B, A), 'numpy')
```
exception
```
File "<lambdifygenerated-3>", line 2
    return (((A).dot(B)).*A)
                         ^
SyntaxError: invalid syntax
```


