# 17140: matrix symbol subs does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17140](https://github.com/sympy/sympy/issues/17140) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-07-01 |
| **Updated** | 2019-07-03 |

## Body

python 3.6.7, sympy 1.4
```python
from sympy import Matrix, MatrixSymbol, Symbol
import numpy as np

n = Symbol('n')
A = MatrixSymbol('A', n, n)
B = MatrixSymbol('B', n, n)
dic = {
    n : 10,
    A : Matrix(np.ones((10, 10))),
    B : Matrix(np.ones((10, 10)))
}
(A * B).subs(dic)
```

exception
```
Matrices Matrix([...]) and B are not aligned
```
