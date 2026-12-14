# 28799: Derivative of a function of matrix: strange behavior

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28799](https://github.com/sympy/sympy/issues/28799) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-12-20 |
| **Updated** | 2026-01-13 |

## Body

```python
In [1]: from sympy import *

In [2]: L = Function("L")

In [3]: X = MatrixSymbol("X", 3, 3)

In [4]: L.diff(X)
Out[4]: PermuteDims(ArrayTensorProduct(I, I), (3)(1 2))

In [5]: L(X).diff(X)
---------------------------------------------------------------------------
NotImplementedError  
```

Output 4 is strange, as the function has not been called.

Output 5 raises an exception.

**WARNING**: no AI, otherwise I will block you.
