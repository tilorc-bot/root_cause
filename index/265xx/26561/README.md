# 26561: Derivative is incorrectly set to 0 for some summation expressions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26561](https://github.com/sympy/sympy/issues/26561) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2024-05-03 |
| **Updated** | 2024-05-06 |

## Body

While experimenting with symbolic derivation by matrices, I came across the following strange behavior. Do I need a special function to sum up two expressions or is it a bug?

# Code
import sympy as sym
sym.init_printing()

E = sym.MatrixSymbol('E', 3, 3)

print((sym.Trace(E)**2 + 0).diff(E))
print((sym.Trace(E)**2 + 1).diff(E))

# Output
(2*Trace(E))*I
0
