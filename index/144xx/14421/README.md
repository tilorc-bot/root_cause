# 14421: MatrixSymbol: "RuntimeError: maximum recursion depth exceeded while calling a Python object"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14421](https://github.com/sympy/sympy/issues/14421) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-03-07 |
| **Updated** | 2018-03-08 |

## Body

The following exception is raised when trying to simplify the expression shown below: "RuntimeError: maximum recursion depth exceeded while calling a Python object". This occurs only when using MatrixSymbol.

```
from sympy import symbols, sin, cos, MatrixSymbol

t = symbols('t')
V = MatrixSymbol('V', 2, 1)

expr = sin(t)**2*V[1,0]/V[0,0]**2 + cos(t)*sin(t) + cos(t)**2*V[1,0]/V[0,0]**2
expr.simplify()
```
