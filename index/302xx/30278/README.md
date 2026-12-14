# 30278: `satask` gives wrong result for `Q.singular`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30278](https://github.com/sympy/sympy/issues/30278) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2026-08-15 |
| **Updated** | 2026-08-18 |

## Body

```python
from sympy import Q
from sympy.assumptions.satask import satask
from sympy.matrices.expressions import MatrixSymbol

Y = MatrixSymbol('Y', 2, 3)
print(satask(Q.singular(Y), ~Q.invertible(Y))) # Prints True, Should be False
```

According to the documentation of `SingularPredicate` 
```
Singular matrix predicate.
A matrix is singular iff the value of its determinant is 0.
```

If a matrix is not a square matrix, the determinant doesn't exist, `Y` is a non square matrix. Just because the proposition says `Y` is not invertible, that doesn't mean `Y` is square. `Y` can never be a singular matrix.

Code Tested on:
Py version: Python 3.13.5
OS: Ubuntu 24.04.3
Version of sympy: Master branch of sympy (1.15.0.dev)
