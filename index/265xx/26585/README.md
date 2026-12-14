# 26585: Deriving a sum of two matrix  norms erroneously returns 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26585](https://github.com/sympy/sympy/issues/26585) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2024-05-09 |
| **Updated** | 2024-05-09 |

## Body

SymPy 1.12 returns an unexpected matrix derivative.

```python
from sympy.core.symbol import symbols
from sympy.matrices.expressions.matexpr import MatrixSymbol
from sympy.matrices.expressions.trace import Trace

m, n, k = symbols("m n k")

A = MatrixSymbol("A", n, m)
U = MatrixSymbol("U", n, k)
V = MatrixSymbol("V", k, m)

def nrm2(e): 
    return Trace(e.T * e)

# works 
(0.5*nrm2(A - U*V)).diff(U) 

# works
0.5*nrm2(A - U*V).diff(U) + 0.5*nrm2(A).diff(U)

# does not work (returns 0)
(0.5*nrm2(A - U*V) + 0.5*nrm2(A)).diff(U)  

# does not work (returns 0) 
(0.5*nrm2(A - U*V) + 0.5*nrm2(U)).diff(U)  

```
