# 27458: solve() algorithm raising division by zero with `real=True` keywords

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27458](https://github.com/sympy/sympy/issues/27458) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2025-01-08 |
| **Updated** | 2025-04-13 |

## Body

I found an equation system example for which sympy.solve() raises the error  "ZeroDivisionError: polynomial division" only when variables involved are initialized with the `real=True` keyword in sympy.symbols(), i.e., their `.is_real` attribute is `True`. The example system does have solutions though, suggesting this is a bug  in one of the solve() algorithms. But I haven't isolated the cause yet. I'm sharing it here in case it is a helpful clue for finding/fixing a bug.

For reference, I am testing this with SymPy version 1.13.3 and python 3.13. I also reproduced this with SymPy 1.13.1 and python 3.12.

Unfortunately the example is rather long, 168 quadratic equations in 18 variables. Here it is:

```
from sympy import symbols, solve, I

x1,x2,x3,x4,x5,x6,x7,x8,x9 = symbols(','.join([f'x{j}' for j in range(1,10)]),real=True)
y1,y2,y3,y4,y5,y6,y7,y8,y9 = symbols(','.join([f'y{j}' for j in range(1,10)]),real=True)
vars = [x1,x2,x3,x4,x5,x6,x7,x8,x9,y1,y2,y3,y4,y5,y6,y7,y8,y9]

eqns = [-(-2*x4 + 2*I*y4)*(2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5) + (2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 + 2*I*y4)*(2*x4 + 2*I*y4) + (2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 + 2*I*y4)*(2*x9 + 2*I*y9) + (-x2 + x8 + I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 + 2*I*y4)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x4 - 2*I*y4)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 + 2*I*y4)*(-x2 + x8 - I*y2 + I*y8) + (2*x9 - 2*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(2*x4 + 2*I*y4)*(2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5) + (2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(2*x9 + 2*I*y9)*(2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5) + (-x2 + x8 + I*y2 - I*y8)*(2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5), (2*x4 - 2*I*y4)*(2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5) - (2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (2*x9 - 2*I*y9)*(2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5) - (-x2 + x8 - I*y2 + I*y8)*(2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(x2 - x8 - I*y2 + I*y8) - (-2*x4 + 2*I*y4)*(2*x9 + 2*I*y9) + (2*x9 + 2*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (x2 - x8 - I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 - 2*I*y4)*(x2 - x8 - I*y2 + I*y8) - (-2*x4 + 2*I*y4)*(2*x9 + 2*I*y9) + (2*x9 + 2*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (x2 - x8 - I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 + 2*I*y4)*(x3 + x9 + I*y3 + I*y9) - (x5 + I*y5)*(x2 - x8 - I*y2 + I*y8) + (2*x9 + 2*I*y9)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) + (2*x2 - x8 - 2*I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (x2 - I*y2)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (-2*x4 + 2*I*y4)*(x3 + 3*x9 + I*y3 + 3*I*y9) + (2*x9 + 2*I*y9)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x2 - x8 - I*y2 + I*y8)*(-2*x4 + x5 - 2*I*y4 + I*y5), -(-2*x4 + 2*I*y4)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (x6 - I*y6)*(2*x9 + 2*I*y9) + (-x3 + x9 + I*y3 - I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) - (x2 - x8 - I*y2 + I*y8)*(x2 - x8 + I*y2 - I*y8), -(-2*x4 + 2*I*y4)*(4*x4 - x5 + 4*I*y4 - I*y5) - (x8 + I*y8)*(x2 - x8 - I*y2 + I*y8) + (2*x9 + 2*I*y9)*(x3 + 5*x9 - I*y3 - 5*I*y9) + (-4*x4 + x5 + 4*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) - (x2 - x8 - I*y2 + I*y8)*(x2 - x8 + I*y2 - I*y8), -(x2 + I*y2)*(x2 - x8 - I*y2 + I*y8) - (-2*x4 + 2*I*y4)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (2*x9 + 2*I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9) + (-2*x4 + x5 + 2*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 + 2*I*y4)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x5 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 + 2*I*y9)*(x3 + x9 - I*y3 - I*y9) - (x2 - x8 - I*y2 + I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8), -(-2*x4 + 2*I*y4)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x8 - I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 + 2*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5) - (x2 - x8 - I*y2 + I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5), -(x2 - I*y2)*(-2*x4 - 2*I*y4) - (x5 - I*y5)*(2*x9 + 2*I*y9) + (x2 - x8 - I*y2 + I*y8)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x3 + 3*x9 + I*y3 + 3*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x2 - I*y2)*(-2*x4 - 2*I*y4) - (x5 - I*y5)*(2*x9 + 2*I*y9) + (x2 - x8 - I*y2 + I*y8)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x3 + 3*x9 + I*y3 + 3*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x2 - I*y2)*(x5 + I*y5) - (x5 - I*y5)*(x3 + x9 + I*y3 + I*y9) + (2*x2 - x8 - 2*I*y2 + I*y8)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x3 + 3*x9 + I*y3 + 3*I*y9)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), -(x2 - I*y2)*(-2*x4 + x5 - 2*I*y4 + I*y5) + (x2 - I*y2)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) - (x5 - I*y5)*(x3 + 3*x9 + I*y3 + 3*I*y9) + (x3 + 3*x9 + I*y3 + 3*I*y9)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5), -(x5 - I*y5)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (x6 - I*y6)*(x3 + 3*x9 + I*y3 + 3*I*y9) + (-x3 + x9 + I*y3 - I*y9)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), -(x2 - I*y2)*(x2 - x8 + I*y2 - I*y8) + (-2*x4 + 2*I*y4)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) - (x5 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 - 2*I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9), -(x2 - I*y2)*(x8 + I*y8) - (x5 - I*y5)*(4*x4 - x5 + 4*I*y4 - I*y5) + (x3 + 3*x9 + I*y3 + 3*I*y9)*(x3 + 5*x9 - I*y3 - 5*I*y9) + (-4*x4 + x5 + 4*I*y4 - I*y5)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), -(x2 - I*y2)*(x2 - x8 + I*y2 - I*y8) + (-2*x4 + 2*I*y4)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) - (x5 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 - 2*I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9), -(x2 - I*y2)*(x2 + I*y2) - (x5 - I*y5)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x3 + 3*x9 - I*y3 - 3*I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9) + (-2*x4 + x5 + 2*I*y4 - I*y5)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), -(x2 - I*y2)*(2*x2 - x8 + 2*I*y2 - I*y8) + (x3 + x9 - I*y3 - I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9), -(x2 - I*y2)*(-4*x4 + x5 - 4*I*y4 + I*y5) - (x5 - I*y5)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x8 - I*y8)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x3 + 3*x9 + I*y3 + 3*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5), -(-2*x4 - 2*I*y4)*(2*x2 - x8 - 2*I*y2 + I*y8) - (2*x9 + 2*I*y9)*(-2*x4 + x5 + 2*I*y4 - I*y5) + (x2 - x8 - I*y2 + I*y8)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x3 + x9 + I*y3 + I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(2*x2 - x8 - 2*I*y2 + I*y8) - (2*x9 + 2*I*y9)*(-2*x4 + x5 + 2*I*y4 - I*y5) + (x2 - x8 - I*y2 + I*y8)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x3 + x9 + I*y3 + I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x5 + I*y5)*(2*x2 - x8 - 2*I*y2 + I*y8) + (2*x2 - x8 - 2*I*y2 + I*y8)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) - (x3 + x9 + I*y3 + I*y9)*(-2*x4 + x5 + 2*I*y4 - I*y5) + (x3 + x9 + I*y3 + I*y9)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), (x2 - I*y2)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) - (2*x2 - x8 - 2*I*y2 + I*y8)*(-2*x4 + x5 - 2*I*y4 + I*y5) + (x3 + x9 + I*y3 + I*y9)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x3 + 3*x9 + I*y3 + 3*I*y9)*(-2*x4 + x5 + 2*I*y4 - I*y5), (x6 - I*y6)*(x3 + x9 + I*y3 + I*y9) - (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(-2*x4 + x5 + 2*I*y4 - I*y5) + (-x3 + x9 + I*y3 - I*y9)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5), (-2*x4 + 2*I*y4)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (2*x9 - 2*I*y9)*(x3 + x9 + I*y3 + I*y9) - (x2 - x8 + I*y2 - I*y8)*(2*x2 - x8 - 2*I*y2 + I*y8) - (-2*x4 + x5 + 2*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(x8 + I*y8)*(2*x2 - x8 - 2*I*y2 + I*y8) + (x3 + x9 + I*y3 + I*y9)*(x3 + 5*x9 - I*y3 - 5*I*y9) + (-4*x4 + x5 + 4*I*y4 - I*y5)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) - (-2*x4 + x5 + 2*I*y4 - I*y5)*(4*x4 - x5 + 4*I*y4 - I*y5), (-2*x4 + 2*I*y4)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (2*x9 - 2*I*y9)*(x3 + x9 + I*y3 + I*y9) - (x2 - x8 + I*y2 - I*y8)*(2*x2 - x8 - 2*I*y2 + I*y8) - (-2*x4 + x5 + 2*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(x2 + I*y2)*(2*x2 - x8 - 2*I*y2 + I*y8) + (x3 + x9 + I*y3 + I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9), (x5 - I*y5)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) - (2*x2 - x8 - 2*I*y2 + I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8) + (x3 + x9 - I*y3 - I*y9)*(x3 + x9 + I*y3 + I*y9) - (-2*x4 + x5 + 2*I*y4 - I*y5)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), (x8 - I*y8)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) - (2*x2 - x8 - 2*I*y2 + I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (x3 + x9 + I*y3 + I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5) - (x3 + 5*x9 + I*y3 + 5*I*y9)*(-2*x4 + x5 + 2*I*y4 - I*y5), -(-2*x4 - 2*I*y4)*(-x2 + x8 + I*y2 - I*y8) - (2*x4 - 2*I*y4)*(2*x9 + 2*I*y9) + (2*x9 + 2*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (x2 - x8 - I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(-2*x4 - 2*I*y4)*(-x2 + x8 + I*y2 - I*y8) - (2*x4 - 2*I*y4)*(2*x9 + 2*I*y9) + (2*x9 + 2*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (x2 - x8 - I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(2*x4 - 2*I*y4)*(x3 + x9 + I*y3 + I*y9) - (x5 + I*y5)*(-x2 + x8 + I*y2 - I*y8) + (2*x9 + 2*I*y9)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) + (2*x2 - x8 - 2*I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (x2 - I*y2)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (2*x4 - 2*I*y4)*(x3 + 3*x9 + I*y3 + 3*I*y9) + (2*x9 + 2*I*y9)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (-x2 + x8 + I*y2 - I*y8)*(-2*x4 + x5 - 2*I*y4 + I*y5), -(2*x4 - 2*I*y4)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (x6 - I*y6)*(2*x9 + 2*I*y9) + (-x3 + x9 + I*y3 - I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (-2*x4 + 2*I*y4)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (2*x4 - 2*I*y4)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) - (-x2 + x8 + I*y2 - I*y8)*(x2 - x8 + I*y2 - I*y8), -(2*x4 - 2*I*y4)*(4*x4 - x5 + 4*I*y4 - I*y5) - (x8 + I*y8)*(-x2 + x8 + I*y2 - I*y8) + (2*x9 + 2*I*y9)*(x3 + 5*x9 - I*y3 - 5*I*y9) + (-4*x4 + x5 + 4*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (-2*x4 + 2*I*y4)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (2*x4 - 2*I*y4)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) - (-x2 + x8 + I*y2 - I*y8)*(x2 - x8 + I*y2 - I*y8), -(x2 + I*y2)*(-x2 + x8 + I*y2 - I*y8) - (2*x4 - 2*I*y4)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (2*x9 + 2*I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9) + (-2*x4 + x5 + 2*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(2*x4 - 2*I*y4)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x5 - I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 + 2*I*y9)*(x3 + x9 - I*y3 - I*y9) - (-x2 + x8 + I*y2 - I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8), -(2*x4 - 2*I*y4)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x8 - I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (2*x9 + 2*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5) - (-x2 + x8 + I*y2 - I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5), -(2*x9 - 2*I*y9)*(2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5) + (x2 - x8 + I*y2 - I*y8)*(2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5), -(2*x4 + 2*I*y4)*(2*x9 - 2*I*y9) + (x2 - x8 + I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) + (-x2 + x8 + I*y2 - I*y8)*(x2 - x8 + I*y2 - I*y8), (2*x4 - 2*I*y4)*(x2 - x8 + I*y2 - I*y8) - (2*x9 - 2*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(2*x9 - 2*I*y9)*(-x2 + x8 - I*y2 + I*y8) + (2*x9 - 2*I*y9)*(x2 - x8 + I*y2 - I*y8), -(2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) + (x2 - x8 - I*y2 + I*y8)*(x2 - x8 + I*y2 - I*y8), -(2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) + (x2 - x8 - I*y2 + I*y8)*(x2 - x8 + I*y2 - I*y8), (-2*x4 - 2*I*y4)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x5 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 - 2*I*y9)*(x3 + x9 + I*y3 + I*y9) + (x2 - x8 + I*y2 - I*y8)*(2*x2 - x8 - 2*I*y2 + I*y8), (x2 - I*y2)*(x2 - x8 + I*y2 - I*y8) + (-2*x4 - 2*I*y4)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (2*x9 - 2*I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9) - (-2*x4 + x5 - 2*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(x6 - I*y6) - (2*x9 - 2*I*y9)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (x2 - x8 + I*y2 - I*y8)*(-x3 + x9 + I*y3 - I*y9), (-2*x4 - 2*I*y4)*(2*x9 - 2*I*y9) + (-2*x4 + 2*I*y4)*(x2 - x8 + I*y2 - I*y8) - (2*x9 - 2*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (x2 - x8 + I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x8 + I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 - 2*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5) + (x2 - x8 + I*y2 - I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5), (-2*x4 - 2*I*y4)*(2*x9 - 2*I*y9) + (-2*x4 + 2*I*y4)*(x2 - x8 + I*y2 - I*y8) - (2*x9 - 2*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (x2 - x8 + I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x2 + I*y2)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (-2*x4 - 2*I*y4)*(x3 + 3*x9 - I*y3 - 3*I*y9) - (2*x9 - 2*I*y9)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x2 - x8 + I*y2 - I*y8)*(-2*x4 + x5 + 2*I*y4 - I*y5), (-2*x4 - 2*I*y4)*(x3 + x9 - I*y3 - I*y9) + (x5 - I*y5)*(x2 - x8 + I*y2 - I*y8) - (2*x9 - 2*I*y9)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) - (2*x2 - x8 + 2*I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(4*x4 - x5 - 4*I*y4 + I*y5) + (x8 - I*y8)*(x2 - x8 + I*y2 - I*y8) - (2*x9 - 2*I*y9)*(x3 + 5*x9 + I*y3 + 5*I*y9) - (-4*x4 + x5 - 4*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (2*x9 + 2*I*y9)*(-x3 + x9 + I*y3 - I*y9) + (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(x2 - x8 - I*y2 + I*y8) + (4*x4 - x5 + 4*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (2*x9 + 2*I*y9)*(-x3 + x9 + I*y3 - I*y9) + (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(x2 - x8 - I*y2 + I*y8) + (4*x4 - x5 + 4*I*y4 - I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x5 + I*y5)*(-4*x4 + x5 + 4*I*y4 - I*y5) + (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(2*x2 - x8 - 2*I*y2 + I*y8) - (-x3 + x9 + I*y3 - I*y9)*(x3 + x9 + I*y3 + I*y9) + (4*x4 - x5 + 4*I*y4 - I*y5)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), (x2 - I*y2)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) - (-x3 + x9 + I*y3 - I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9) - (-4*x4 + x5 + 4*I*y4 - I*y5)*(-2*x4 + x5 - 2*I*y4 + I*y5) + (4*x4 - x5 + 4*I*y4 - I*y5)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5), (x6 - I*y6)*(4*x4 - x5 + 4*I*y4 - I*y5), (-2*x4 + 2*I*y4)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (2*x9 - 2*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5) - (x2 - x8 + I*y2 - I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (-x3 + x9 + I*y3 - I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(x8 + I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5) + (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (-x3 + x9 + I*y3 - I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5) + (x3 + 5*x9 - I*y3 - 5*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5), (-2*x4 + 2*I*y4)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (2*x9 - 2*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5) - (x2 - x8 + I*y2 - I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (-x3 + x9 + I*y3 - I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(x2 + I*y2)*(-4*x4 + x5 + 4*I*y4 - I*y5) + (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(-2*x4 + x5 + 2*I*y4 - I*y5) - (-x3 + x9 + I*y3 - I*y9)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x3 + 3*x9 - I*y3 - 3*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5), (x5 - I*y5)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) - (2*x2 - x8 + 2*I*y2 - I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (-x3 + x9 + I*y3 - I*y9)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x3 + x9 - I*y3 - I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5), (x8 - I*y8)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) - (-x3 + x9 + I*y3 - I*y9)*(x3 + 5*x9 + I*y3 + 5*I*y9) - (-4*x4 + x5 - 4*I*y4 + I*y5)*(-4*x4 + x5 + 4*I*y4 - I*y5) + (4*x4 - x5 - 4*I*y4 + I*y5)*(4*x4 - x5 + 4*I*y4 - I*y5), -(-2*x4 - 2*I*y4)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (2*x9 + 2*I*y9)*(x3 + x9 - I*y3 - I*y9) + (x2 - x8 - I*y2 + I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8) + (-2*x4 + x5 - 2*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (2*x9 + 2*I*y9)*(x3 + x9 - I*y3 - I*y9) + (x2 - x8 - I*y2 + I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8) + (-2*x4 + x5 - 2*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x5 + I*y5)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) + (2*x2 - x8 - 2*I*y2 + I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8) - (x3 + x9 - I*y3 - I*y9)*(x3 + x9 + I*y3 + I*y9) + (-2*x4 + x5 - 2*I*y4 + I*y5)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), (x2 - I*y2)*(2*x2 - x8 + 2*I*y2 - I*y8) - (x3 + x9 - I*y3 - I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9), (x6 - I*y6)*(-2*x4 + x5 - 2*I*y4 + I*y5) - (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(x3 + x9 - I*y3 - I*y9) + (2*x2 - x8 + 2*I*y2 - I*y8)*(-x3 + x9 + I*y3 - I*y9), (-2*x4 + 2*I*y4)*(2*x2 - x8 + 2*I*y2 - I*y8) + (2*x9 - 2*I*y9)*(-2*x4 + x5 - 2*I*y4 + I*y5) - (x2 - x8 + I*y2 - I*y8)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x3 + x9 - I*y3 - I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(x8 + I*y8)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) + (2*x2 - x8 + 2*I*y2 - I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (x3 + x9 - I*y3 - I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5) + (x3 + 5*x9 - I*y3 - 5*I*y9)*(-2*x4 + x5 - 2*I*y4 + I*y5), (-2*x4 + 2*I*y4)*(2*x2 - x8 + 2*I*y2 - I*y8) + (2*x9 - 2*I*y9)*(-2*x4 + x5 - 2*I*y4 + I*y5) - (x2 - x8 + I*y2 - I*y8)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x3 + x9 - I*y3 - I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), -(x2 + I*y2)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) + (2*x2 - x8 + 2*I*y2 - I*y8)*(-2*x4 + x5 + 2*I*y4 - I*y5) - (x3 + x9 - I*y3 - I*y9)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x3 + 3*x9 - I*y3 - 3*I*y9)*(-2*x4 + x5 - 2*I*y4 + I*y5), (x5 - I*y5)*(2*x2 - x8 + 2*I*y2 - I*y8) - (2*x2 - x8 + 2*I*y2 - I*y8)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) + (x3 + x9 - I*y3 - I*y9)*(-2*x4 + x5 - 2*I*y4 + I*y5) - (x3 + x9 - I*y3 - I*y9)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), (x8 - I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8) - (x3 + x9 - I*y3 - I*y9)*(x3 + 5*x9 + I*y3 + 5*I*y9) - (-4*x4 + x5 - 4*I*y4 + I*y5)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) + (-2*x4 + x5 - 2*I*y4 + I*y5)*(4*x4 - x5 - 4*I*y4 + I*y5), -(-2*x4 - 2*I*y4)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (2*x4 + 2*I*y4)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) + (-x2 + x8 - I*y2 + I*y8)*(x2 - x8 - I*y2 + I*y8), -(-2*x4 - 2*I*y4)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (2*x4 + 2*I*y4)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) + (-x2 + x8 - I*y2 + I*y8)*(x2 - x8 - I*y2 + I*y8), (2*x4 + 2*I*y4)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x5 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 - 2*I*y9)*(x3 + x9 + I*y3 + I*y9) + (-x2 + x8 - I*y2 + I*y8)*(2*x2 - x8 - 2*I*y2 + I*y8), (x2 - I*y2)*(-x2 + x8 - I*y2 + I*y8) + (2*x4 + 2*I*y4)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (2*x9 - 2*I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9) - (-2*x4 + x5 - 2*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (2*x4 + 2*I*y4)*(x6 - I*y6) - (2*x9 - 2*I*y9)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (-x2 + x8 - I*y2 + I*y8)*(-x3 + x9 + I*y3 - I*y9), (-2*x4 + 2*I*y4)*(-x2 + x8 - I*y2 + I*y8) + (2*x4 + 2*I*y4)*(2*x9 - 2*I*y9) - (2*x9 - 2*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (x2 - x8 + I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (2*x4 + 2*I*y4)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x8 + I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 - 2*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5) + (-x2 + x8 - I*y2 + I*y8)*(-4*x4 + x5 + 4*I*y4 - I*y5), (-2*x4 + 2*I*y4)*(-x2 + x8 - I*y2 + I*y8) + (2*x4 + 2*I*y4)*(2*x9 - 2*I*y9) - (2*x9 - 2*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) - (x2 - x8 + I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x2 + I*y2)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) + (2*x4 + 2*I*y4)*(x3 + 3*x9 - I*y3 - 3*I*y9) - (2*x9 - 2*I*y9)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (-x2 + x8 - I*y2 + I*y8)*(-2*x4 + x5 + 2*I*y4 - I*y5), (2*x4 + 2*I*y4)*(x3 + x9 - I*y3 - I*y9) + (x5 - I*y5)*(-x2 + x8 - I*y2 + I*y8) - (2*x9 - 2*I*y9)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) - (2*x2 - x8 + 2*I*y2 - I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (2*x4 + 2*I*y4)*(4*x4 - x5 - 4*I*y4 + I*y5) + (x8 - I*y8)*(-x2 + x8 - I*y2 + I*y8) - (2*x9 - 2*I*y9)*(x3 + 5*x9 + I*y3 + 5*I*y9) - (-4*x4 + x5 - 4*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (x2 + I*y2)*(x2 - x8 - I*y2 + I*y8) - (-2*x4 - 2*I*y4)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) + (x5 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 + 2*I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9), (x2 + I*y2)*(x2 - x8 - I*y2 + I*y8) - (-2*x4 - 2*I*y4)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) + (x5 + I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x9 + 2*I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9), (x2 + I*y2)*(2*x2 - x8 - 2*I*y2 + I*y8) - (x3 + x9 + I*y3 + I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9), (x2 - I*y2)*(x2 + I*y2) + (x5 + I*y5)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(x3 + 3*x9 + I*y3 + 3*I*y9) - (-2*x4 + x5 - 2*I*y4 + I*y5)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), (x2 + I*y2)*(-x3 + x9 + I*y3 - I*y9) + (x5 + I*y5)*(x6 - I*y6) - (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(x3 + 3*x9 - I*y3 - 3*I*y9), (x2 + I*y2)*(-2*x4 + 2*I*y4) + (x5 + I*y5)*(2*x9 - 2*I*y9) - (x2 - x8 + I*y2 - I*y8)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (x2 + I*y2)*(-4*x4 + x5 + 4*I*y4 - I*y5) + (x5 + I*y5)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x8 + I*y8)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(4*x4 - x5 + 4*I*y4 - I*y5), (x2 + I*y2)*(-2*x4 + 2*I*y4) + (x5 + I*y5)*(2*x9 - 2*I*y9) - (x2 - x8 + I*y2 - I*y8)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (x2 + I*y2)*(-2*x4 + x5 + 2*I*y4 - I*y5) - (x2 + I*y2)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) + (x5 + I*y5)*(x3 + 3*x9 - I*y3 - 3*I*y9) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5), (x2 + I*y2)*(x5 - I*y5) + (x5 + I*y5)*(x3 + x9 - I*y3 - I*y9) - (2*x2 - x8 + 2*I*y2 - I*y8)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), (x2 + I*y2)*(x8 - I*y8) + (x5 + I*y5)*(4*x4 - x5 - 4*I*y4 + I*y5) - (x3 + 3*x9 - I*y3 - 3*I*y9)*(x3 + 5*x9 + I*y3 + 5*I*y9) - (-4*x4 + x5 - 4*I*y4 + I*y5)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), (x6 + I*y6)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (x8 - I*y8)*(2*x9 + 2*I*y9) + (x2 - x8 - I*y2 + I*y8)*(x3 + 5*x9 + I*y3 + 5*I*y9), (x6 + I*y6)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (x8 - I*y8)*(2*x9 + 2*I*y9) + (x2 - x8 - I*y2 + I*y8)*(x3 + 5*x9 + I*y3 + 5*I*y9), (x6 + I*y6)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x8 - I*y8)*(x3 + x9 + I*y3 + I*y9) + (2*x2 - x8 - 2*I*y2 + I*y8)*(x3 + 5*x9 + I*y3 + 5*I*y9), (x2 - I*y2)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x6 + I*y6)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x8 - I*y8)*(x3 + 3*x9 + I*y3 + 3*I*y9), (x6 - I*y6)*(x6 + I*y6) - (x8 - I*y8)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8) + (-x3 + x9 + I*y3 - I*y9)*(x3 + 5*x9 + I*y3 + 5*I*y9), (-2*x4 + 2*I*y4)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x6 + I*y6)*(2*x9 - 2*I*y9) - (x8 - I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (x6 + I*y6)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x8 - I*y8)*(4*x4 - x5 + 4*I*y4 - I*y5) + (x3 + 5*x9 + I*y3 + 5*I*y9)*(-4*x4 + x5 + 4*I*y4 - I*y5), (-2*x4 + 2*I*y4)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x6 + I*y6)*(2*x9 - 2*I*y9) - (x8 - I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (x6 + I*y6)*(x3 + 3*x9 - I*y3 - 3*I*y9) - (x8 - I*y8)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x3 + 5*x9 + I*y3 + 5*I*y9)*(-2*x4 + x5 + 2*I*y4 - I*y5), (x5 - I*y5)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x6 + I*y6)*(x3 + x9 - I*y3 - I*y9) - (x8 - I*y8)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), (x6 + I*y6)*(4*x4 - x5 - 4*I*y4 + I*y5), -(x2 - I*y2)*(-x3 + x9 - I*y3 + I*y9) - (x5 - I*y5)*(x6 + I*y6) + (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(x3 + 3*x9 + I*y3 + 3*I*y9), -(x6 + I*y6)*(-2*x4 + x5 + 2*I*y4 - I*y5) + (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(x3 + x9 + I*y3 + I*y9) - (2*x2 - x8 - 2*I*y2 + I*y8)*(-x3 + x9 - I*y3 + I*y9), -(-2*x4 - 2*I*y4)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (2*x9 + 2*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5) + (x2 - x8 - I*y2 + I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (-x3 + x9 - I*y3 + I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (2*x9 + 2*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5) + (x2 - x8 - I*y2 + I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (-x3 + x9 - I*y3 + I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x5 + I*y5)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) + (2*x2 - x8 - 2*I*y2 + I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (-x3 + x9 - I*y3 + I*y9)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5) - (x3 + x9 + I*y3 + I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5), (x2 - I*y2)*(-4*x4 + x5 - 4*I*y4 + I*y5) - (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(-2*x4 + x5 - 2*I*y4 + I*y5) + (-x3 + x9 - I*y3 + I*y9)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x3 + 3*x9 + I*y3 + 3*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5), -(x6 + I*y6)*(4*x4 - x5 - 4*I*y4 + I*y5), -(x8 + I*y8)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) + (-x3 + x9 - I*y3 + I*y9)*(x3 + 5*x9 - I*y3 - 5*I*y9) + (-4*x4 + x5 - 4*I*y4 + I*y5)*(-4*x4 + x5 + 4*I*y4 - I*y5) - (4*x4 - x5 - 4*I*y4 + I*y5)*(4*x4 - x5 + 4*I*y4 - I*y5), -(x2 + I*y2)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) + (-x3 + x9 - I*y3 + I*y9)*(x3 + 3*x9 - I*y3 - 3*I*y9) + (-4*x4 + x5 - 4*I*y4 + I*y5)*(-2*x4 + x5 + 2*I*y4 - I*y5) - (4*x4 - x5 - 4*I*y4 + I*y5)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5), (x5 - I*y5)*(-4*x4 + x5 - 4*I*y4 + I*y5) - (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(2*x2 - x8 + 2*I*y2 - I*y8) + (-x3 + x9 - I*y3 + I*y9)*(x3 + x9 - I*y3 - I*y9) - (4*x4 - x5 - 4*I*y4 + I*y5)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5), (x8 - I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5) - (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (-x3 + x9 - I*y3 + I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5) - (x3 + 5*x9 + I*y3 + 5*I*y9)*(4*x4 - x5 - 4*I*y4 + I*y5), (x6 - I*y6)*(-x3 + x9 - I*y3 + I*y9) - (-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8)*(4*x4 - x5 - 4*I*y4 + I*y5) + (-x3 + x9 + I*y3 - I*y9)*(-4*x4 + x5 - 4*I*y4 + I*y5), (-2*x4 + 2*I*y4)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (2*x9 - 2*I*y9)*(-x3 + x9 - I*y3 + I*y9) - (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(x2 - x8 + I*y2 - I*y8) - (4*x4 - x5 - 4*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (-2*x4 + 2*I*y4)*(-4*x4 + x5 - 4*I*y4 + I*y5) + (2*x9 - 2*I*y9)*(-x3 + x9 - I*y3 + I*y9) - (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(x2 - x8 + I*y2 - I*y8) - (4*x4 - x5 - 4*I*y4 + I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (-2*x4 - 2*I*y4)*(2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5) - (2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5) - (2*x4 + 2*I*y4)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(-x2 + x8 + I*y2 - I*y8) - (2*x9 + 2*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(2*x4 - 2*I*y4) - (2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (-2*x4 - 2*I*y4)*(2*x9 - 2*I*y9) - (-x2 + x8 - I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (-2*x4 - 2*I*y4)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (x6 + I*y6)*(2*x9 - 2*I*y9) - (-x3 + x9 - I*y3 + I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x6 + I*y6)*(-x3 + x9 + I*y3 - I*y9) + (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(4*x4 - x5 + 4*I*y4 - I*y5) - (-x3 + x9 - I*y3 + I*y9)*(-4*x4 + x5 + 4*I*y4 - I*y5), -(x6 + I*y6)*(x3 + x9 - I*y3 - I*y9) + (-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8)*(-2*x4 + x5 - 2*I*y4 + I*y5) - (-x3 + x9 - I*y3 + I*y9)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5), (2*x4 + 2*I*y4)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (x6 + I*y6)*(2*x9 - 2*I*y9) - (-x3 + x9 - I*y3 + I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (x5 + I*y5)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (x6 + I*y6)*(x3 + 3*x9 - I*y3 - 3*I*y9) - (-x3 + x9 - I*y3 + I*y9)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), -(x6 + I*y6)*(x8 - I*y8) + (x6 + I*y6)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8), -(-2*x4 - 2*I*y4)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x6 - I*y6)*(2*x9 + 2*I*y9) + (x8 + I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(-2*x4 - 2*I*y4)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x6 - I*y6)*(2*x9 + 2*I*y9) + (x8 + I*y8)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), -(x5 + I*y5)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x6 - I*y6)*(x3 + x9 + I*y3 + I*y9) + (x8 + I*y8)*(4*x1 - 12*x4 + 3*x5 - 4*I*y1 + 12*I*y4 - 3*I*y5), -(x6 - I*y6)*(x3 + 3*x9 + I*y3 + 3*I*y9) + (x8 + I*y8)*(2*x1 - 4*x4 + x5 - 2*I*y1 + 4*I*y4 - I*y5) - (x3 + 5*x9 - I*y3 - 5*I*y9)*(-2*x4 + x5 - 2*I*y4 + I*y5), -(x6 - I*y6)*(x6 + I*y6) + (x8 + I*y8)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (-x3 + x9 - I*y3 + I*y9)*(x3 + 5*x9 - I*y3 - 5*I*y9), -(x6 - I*y6)*(4*x4 - x5 + 4*I*y4 - I*y5), -(x2 + I*y2)*(x3 + 5*x9 - I*y3 - 5*I*y9) - (x6 - I*y6)*(2*x1 - 4*x4 + x5 + 2*I*y1 - 4*I*y4 + I*y5) + (x8 + I*y8)*(x3 + 3*x9 - I*y3 - 3*I*y9), -(x6 - I*y6)*(4*x1 - 12*x4 + 3*x5 + 4*I*y1 - 12*I*y4 + 3*I*y5) + (x8 + I*y8)*(x3 + x9 - I*y3 - I*y9) - (2*x2 - x8 + 2*I*y2 - I*y8)*(x3 + 5*x9 - I*y3 - 5*I*y9), -(x6 - I*y6)*(x3 + 5*x9 + I*y3 + 5*I*y9) + (x8 + I*y8)*(4*x4 - x5 - 4*I*y4 + I*y5) - (x3 + 5*x9 - I*y3 - 5*I*y9)*(-4*x4 + x5 - 4*I*y4 + I*y5), (x6 - I*y6)*(x8 + I*y8) - (x6 - I*y6)*(-3*x2 + 2*x8 - 3*I*y2 + 2*I*y8), -(x6 - I*y6)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (x8 + I*y8)*(2*x9 - 2*I*y9) - (x2 - x8 + I*y2 - I*y8)*(x3 + 5*x9 - I*y3 - 5*I*y9), -(x6 - I*y6)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5) + (x8 + I*y8)*(2*x9 - 2*I*y9) - (x2 - x8 + I*y2 - I*y8)*(x3 + 5*x9 - I*y3 - 5*I*y9), (2*x9 + 2*I*y9)*(2*x1 - 10*x4 + 2*x5 - 2*I*y1 + 10*I*y4 - 2*I*y5) - (x2 - x8 - I*y2 + I*y8)*(2*x1 - 10*x4 + 2*x5 + 2*I*y1 - 10*I*y4 + 2*I*y5), -(2*x4 + 2*I*y4)*(x2 - x8 - I*y2 + I*y8) + (2*x9 + 2*I*y9)*(2*x1 - 8*x4 + 2*x5 - 2*I*y1 + 8*I*y4 - 2*I*y5), (2*x9 + 2*I*y9)*(-x2 + x8 + I*y2 - I*y8) - (2*x9 + 2*I*y9)*(x2 - x8 - I*y2 + I*y8), (2*x4 - 2*I*y4)*(2*x9 + 2*I*y9) - (x2 - x8 - I*y2 + I*y8)*(2*x1 - 8*x4 + 2*x5 + 2*I*y1 - 8*I*y4 + 2*I*y5), (2*x9 - 2*I*y9)*(2*x9 + 2*I*y9) - (-x2 + x8 - I*y2 + I*y8)*(x2 - x8 - I*y2 + I*y8), -(-2*x4 + 2*I*y4)*(x6 + I*y6) + (2*x9 + 2*I*y9)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (x2 - x8 - I*y2 + I*y8)*(-x3 + x9 - I*y3 + I*y9), -(2*x4 - 2*I*y4)*(x6 + I*y6) + (2*x9 + 2*I*y9)*(-3*x2 + 2*x8 + 3*I*y2 - 2*I*y8) - (-x2 + x8 + I*y2 - I*y8)*(-x3 + x9 - I*y3 + I*y9)]

solutions = solve(eqns,vars,dict=True)
```


Running that produces this error message, but only when `real=True` is used in the variable initializations above:

> ---------------------------------------------------------------------------
> ZeroDivisionError                         Traceback (most recent call last)
> Cell In[1], line 9
>       5 vars = [x1,x2,x3,x4,x5,x6,x7,x8,x9,y1,y2,y3,y4,y5,y6,y7,y8,y9]
>       7 eqns=[…]
> ----> 9 solutions = solve(eqns,vars,dict=True)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/solvers/solvers.py:1172, in solve(f, *symbols, **flags)
>    1170         solution = _solve(f[0], *symbols, **flags)
>    1171 else:
> -> 1172     linear, solution = _solve_system(f, symbols, **flags)
>    1173 assert type(solution) is list
>    1174 assert not solution or type(solution[0]) is dict, solution
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/solvers/solvers.py:1970, in _solve_system(exprs, symbols, **flags)
>    1968 for s in ok_syms:
>    1969     try:
> -> 1970         soln = _vsolve(eq2, s, **flags)
>    1971     except NotImplementedError:
>    1972         continue
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/solvers/solvers.py:2642, in _vsolve(e, s, **flags)
>    2640 def _vsolve(e, s, **flags):
>    2641     """return list of scalar values for the solution of e for symbol s"""
> -> 2642     return [i[s] for i in _solve(e, s, **flags)]
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/solvers/solvers.py:1640, in _solve(f, *symbols, **flags)
>    1638 hints = ('cubics', 'quartics', 'quintics')
>    1639 solvers = {h: flags.get(h) for h in hints}
> -> 1640 soln = roots(poly, **solvers)
>    1641 if sum(soln.values()) < deg:
>    1642     # e.g. roots(32*x**5 + 400*x**4 + 2032*x**3 +
>    1643     #            5000*x**2 + 6250*x + 3189) -> {}
>    1644     # so all_roots is used and RootOf instances are
>    1645     # returned *unless* the system is multivariate
>    1646     # or high-order EX domain.
>    1647     try:
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/polyroots.py:1096, in roots(f, auto, cubics, trig, quartics, quintics, multiple, filter, predicate, strict, *gens, **flags)
>    1094         _update_dict(result, zeros, r, 1)
>    1095 else:
> -> 1096     _, factors = Poly(f.as_expr()).factor_list()
>    1097     if len(factors) == 1 and f.degree() == 2:
>    1098         for r in roots_quadratic(f):
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/polytools.py:3378, in Poly.factor_list(f)
>    3376 if hasattr(f.rep, 'factor_list'):
>    3377     try:
> -> 3378         coeff, factors = f.rep.factor_list()
>    3379     except DomainError:
>    3380         if f.degree() == 0:
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/polyclasses.py:1637, in DMP_Python.factor_list(f)
>    1635 def factor_list(f):
>    1636     """Returns a list of irreducible factors of ``f``. """
> -> 1637     coeff, factors = dmp_factor_list(f._rep, f.lev, f.dom)
>    1638     return coeff, [ (f.per(g), k) for g, k in factors ]
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/factortools.py:1549, in dmp_factor_list(f, u, K0)
>    1547     coeff, factors = dmp_ext_factor(f, u, K0)
>    1548 elif K0.is_GaussianRing:
> -> 1549     coeff, factors = dmp_zz_i_factor(f, u, K0)
>    1550 elif K0.is_GaussianField:
>    1551     coeff, factors = dmp_qq_i_factor(f, u, K0)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/factortools.py:1249, in dmp_zz_i_factor(f, u, K0)
>    1247 K1 = K0.get_field()
>    1248 f = dmp_convert(f, u, K0, K1)
> -> 1249 coeff, factors = dmp_qq_i_factor(f, u, K1)
>    1251 new_factors = []
>    1252 for fac, i in factors:
>    1253     # Extract content
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/factortools.py:1238, in dmp_qq_i_factor(f, u, K0)
>    1236 K1 = K0.as_AlgebraicField()
>    1237 f = dmp_convert(f, u, K0, K1)
> -> 1238 coeff, factors = dmp_factor_list(f, u, K1)
>    1239 factors = [(dmp_convert(fac, u, K1, K0), i) for fac, i in factors]
>    1240 coeff = K0.convert(coeff, K1)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/factortools.py:1547, in dmp_factor_list(f, u, K0)
>    1545     coeff, factors = dmp_gf_factor(f, u, K0)
>    1546 elif K0.is_Algebraic:
> -> 1547     coeff, factors = dmp_ext_factor(f, u, K0)
>    1548 elif K0.is_GaussianRing:
>    1549     coeff, factors = dmp_zz_i_factor(f, u, K0)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/factortools.py:1430, in dmp_ext_factor(f, u, K)
>    1428 for i, (factor, _) in enumerate(factors):
>    1429     h = dmp_convert(factor, u, K.dom, K)
> -> 1430     h, _, g = dmp_inner_gcd(h, g, u, K)
>    1431     a = [si*K.unit for si in s]
>    1432     h = dmp_shift(h, a, u, K)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1598, in dmp_inner_gcd(f, g, u, K)
>    1595     return dup_inner_gcd(f, g, K)
>    1597 J, (f, g) = dmp_multi_deflate((f, g), u, K)
> -> 1598 h, cff, cfg = _dmp_inner_gcd(f, g, u, K)
>    1600 return (dmp_inflate(h, J, u, K),
>    1601         dmp_inflate(cff, J, u, K),
>    1602         dmp_inflate(cfg, J, u, K))
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1563, in _dmp_inner_gcd(f, g, u, K)
>    1560         except HeuristicGCDFailed:
>    1561             pass
> -> 1563     return dmp_ff_prs_gcd(f, g, u, K)
>    1564 else:
>    1565     if K.is_ZZ and query('USE_HEU_GCD'):
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1108, in dmp_ff_prs_gcd(f, g, u, K)
>    1105 if not u:
>    1106     return dup_ff_prs_gcd(f, g, K)
> -> 1108 result = _dmp_ff_trivial_gcd(f, g, u, K)
>    1110 if result is not None:
>    1111     return result
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:933, in _dmp_ff_trivial_gcd(f, g, u, K)
>     929     return (dmp_ground_monic(f, u, K),
>     930             dmp_ground(dmp_ground_LC(f, u, K), u),
>     931             dmp_zero(u))
>     932 elif query('USE_SIMPLIFY_GCD'):
> --> 933     return _dmp_simplify_gcd(f, g, u, K)
>     934 else:
>     935     return None
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:952, in _dmp_simplify_gcd(f, g, u, K)
>     950 if not df:
>     951     F = dmp_LC(f, K)
> --> 952     G = dmp_content(g, u, K)
>     953 else:
>     954     F = dmp_content(f, u, K)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1812, in dmp_content(f, u, K)
>    1809     return cont
>    1811 for c in f[1:]:
> -> 1812     cont = dmp_gcd(cont, c, v, K)
>    1814     if dmp_one_p(cont, v, K):
>    1815         break
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1639, in dmp_gcd(f, g, u, K)
>    1622 def dmp_gcd(f, g, u, K):
>    1623     """
>    1624     Computes polynomial GCD of `f` and `g` in `K[X]`.
>    1625 
>    (...)
>    1637 
>    1638     """
> -> 1639     return dmp_inner_gcd(f, g, u, K)[0]
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1598, in dmp_inner_gcd(f, g, u, K)
>    1595     return dup_inner_gcd(f, g, K)
>    1597 J, (f, g) = dmp_multi_deflate((f, g), u, K)
> -> 1598 h, cff, cfg = _dmp_inner_gcd(f, g, u, K)
>    1600 return (dmp_inflate(h, J, u, K),
>    1601         dmp_inflate(cff, J, u, K),
>    1602         dmp_inflate(cfg, J, u, K))
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1563, in _dmp_inner_gcd(f, g, u, K)
>    1560         except HeuristicGCDFailed:
>    1561             pass
> -> 1563     return dmp_ff_prs_gcd(f, g, u, K)
>    1564 else:
>    1565     if K.is_ZZ and query('USE_HEU_GCD'):
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1108, in dmp_ff_prs_gcd(f, g, u, K)
>    1105 if not u:
>    1106     return dup_ff_prs_gcd(f, g, K)
> -> 1108 result = _dmp_ff_trivial_gcd(f, g, u, K)
>    1110 if result is not None:
>    1111     return result
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:933, in _dmp_ff_trivial_gcd(f, g, u, K)
>     929     return (dmp_ground_monic(f, u, K),
>     930             dmp_ground(dmp_ground_LC(f, u, K), u),
>     931             dmp_zero(u))
>     932 elif query('USE_SIMPLIFY_GCD'):
> --> 933     return _dmp_simplify_gcd(f, g, u, K)
>     934 else:
>     935     return None
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:952, in _dmp_simplify_gcd(f, g, u, K)
>     950 if not df:
>     951     F = dmp_LC(f, K)
> --> 952     G = dmp_content(g, u, K)
>     953 else:
>     954     F = dmp_content(f, u, K)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1812, in dmp_content(f, u, K)
>    1809     return cont
>    1811 for c in f[1:]:
> -> 1812     cont = dmp_gcd(cont, c, v, K)
>    1814     if dmp_one_p(cont, v, K):
>    1815         break
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1639, in dmp_gcd(f, g, u, K)
>    1622 def dmp_gcd(f, g, u, K):
>    1623     """
>    1624     Computes polynomial GCD of `f` and `g` in `K[X]`.
>    1625 
>    (...)
>    1637 
>    1638     """
> -> 1639     return dmp_inner_gcd(f, g, u, K)[0]
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1598, in dmp_inner_gcd(f, g, u, K)
>    1595     return dup_inner_gcd(f, g, K)
>    1597 J, (f, g) = dmp_multi_deflate((f, g), u, K)
> -> 1598 h, cff, cfg = _dmp_inner_gcd(f, g, u, K)
>    1600 return (dmp_inflate(h, J, u, K),
>    1601         dmp_inflate(cff, J, u, K),
>    1602         dmp_inflate(cfg, J, u, K))
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1563, in _dmp_inner_gcd(f, g, u, K)
>    1560         except HeuristicGCDFailed:
>    1561             pass
> -> 1563     return dmp_ff_prs_gcd(f, g, u, K)
>    1564 else:
>    1565     if K.is_ZZ and query('USE_HEU_GCD'):
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1114, in dmp_ff_prs_gcd(f, g, u, K)
>    1111     return result
>    1113 fc, F = dmp_primitive(f, u, K)
> -> 1114 gc, G = dmp_primitive(g, u, K)
>    1116 h = dmp_subresultants(F, G, u, K)[-1]
>    1117 c, _, _ = dmp_ff_prs_gcd(fc, gc, u - 1, K)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/euclidtools.py:1842, in dmp_primitive(f, u, K)
>    1840     return cont, f
>    1841 else:
> -> 1842     return cont, [ dmp_quo(c, cont, v, K) for c in f ]
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/densearith.py:1671, in dmp_quo(f, g, u, K)
>    1653 def dmp_quo(f, g, u, K):
>    1654     """
>    1655     Returns exact polynomial quotient in ``K[X]``.
>    1656 
>    (...)
>    1669 
>    1670     """
> -> 1671     return dmp_div(f, g, u, K)[0]
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/densearith.py:1627, in dmp_div(f, g, u, K)
>    1609 """
>    1610 Polynomial division with remainder in ``K[X]``.
>    1611 
>    (...)
>    1624 
>    1625 """
>    1626 if K.is_Field:
> -> 1627     return dmp_ff_div(f, g, u, K)
>    1628 else:
>    1629     return dmp_rr_div(f, g, u, K)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/densearith.py:1477, in dmp_ff_div(f, g, u, K)
>    1463 """
>    1464 Polynomial division with remainder over a field.
>    1465 
>    (...)
>    1474 
>    1475 """
>    1476 if not u:
> -> 1477     return dup_ff_div(f, g, K)
>    1479 df = dmp_degree(f, u)
>    1480 dg = dmp_degree(g, u)
> 
> File ~/ActiveVEnv/lib/python3.13/site-packages/sympy/polys/densearith.py:1430, in dup_ff_div(f, g, K)
>    1427 q, r, dr = [], f, df
>    1429 if not g:
> -> 1430     raise ZeroDivisionError("polynomial division")
>    1431 elif df < dg:
>    1432     return q, r
> 
> ZeroDivisionError: polynomial division
> 

