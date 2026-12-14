# 16798: Simple inverse operation fails to simplify for MatrixSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16798](https://github.com/sympy/sympy/issues/16798) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions`, `simplify` |
| **Opened** | 2019-05-09 |
| **Updated** | 2019-05-13 |

## Body

```python
from sympy import *
from sympy.abc import N
X = MatrixSymbol('X', N, 1)
simplify((X.T * X).inverse()*X.T * X)
# Fails
#> (X.T*X)^-1*X.T*X
# Works
simplify((X.T * X).inverse()*(X.T * X))
#> I
```

<sup>Created on 2019-05-09 by the [reprexpy package](https://github.com/crew102/reprexpy)</sup>

Maybe related: https://github.com/sympy/sympy/issues/9564, https://github.com/sympy/sympy/issues/6249
