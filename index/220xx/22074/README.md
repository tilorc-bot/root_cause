# 22074: Possible bug with MatrixSet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22074](https://github.com/sympy/sympy/issues/22074) |
| **State** | open |
| **Labels** | `Could Close`, `matrices` |
| **Opened** | 2021-09-11 |
| **Updated** | 2021-09-20 |

## Body

With SymPy 1.8:

```
from sympy.matrices import MatrixSet
reals = MatrixSet(2, 3, S.Reals)
A = Matrix([[1, 2, 3], [4, 5, 6]])
A in reals     # True
```

then:

```
A.col_del(2)
A in reals     # False
```

Back with 1.7, the last output used to be `True`.
