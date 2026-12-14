# 15483: Lambdify with TensorFlow does not recognize SymPy objects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15483](https://github.com/sympy/sympy/issues/15483) |
| **State** | open |
| **Labels** | `printing.tensorflow`, `utilities.lambdify` |
| **Opened** | 2018-11-12 |
| **Updated** | 2019-02-16 |

## Body

```python
In [1]: from sympy import *

In [2]: M = MatrixSymbol("M", 3, 3)
   ...: N = MatrixSymbol("N", 3, 3); expr = M*N

In [3]: f = lambdify((M, N), expr, "tensorflow")

In [4]: f(eye(3), eye(3))
```
Input 4 raises an exception.

Should `lambdify` convert SymPy matrices into datatypes understood by TensorFlow?
