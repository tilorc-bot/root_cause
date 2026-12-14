# 19674: linear_eq_to_matrix changes MatrixSymbol to Symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19674](https://github.com/sympy/sympy/issues/19674) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2020-06-30 |
| **Updated** | 2020-07-03 |

## Body

Hello 

Using "linear_eq_to_matrix" to get the matricial form from a system of equations works fines. The correct Matrices A, B are generated fine hower if A and B contains a MatrixSymbol then this will change into a normal Symbol. Multiplication as a result will become Mul instead of MatMul. 

This "linear_eq_to_matrix" is very useful for simplification using matricial forms.  

Thank you for your effort and this mighty tool.

```
import sympy as sp

Nx = 3
Nu = 2
T = 5

A = sp.MatrixSymbol("A", Nx, Nx)
B = sp.MatrixSymbol("B", Nx, Nu)
C = sp.MatrixSymbol("C", Nx, Nx)
D = sp.MatrixSymbol("D", Nx, Nu)

x = sp.MatrixSymbol("x", Nx, 1)
u = sp.MatrixSymbol("u", Nu, 1)

Equs = []
var = []

for i in range(T):
    u = sp.MatrixSymbol("u{}".format(i), Nu, 1)
    var.append(sp.Symbol("u{}".format(i)))
    expr = sp.MatMul(A, x) + sp.MatMul(B, u)
    simp_expr = sp.sympify(str(expr.expand()))
    simp_expr = simp_expr.expand().simplify()
    Equs.append(simp_expr)
    x = expr

a, b = sp.linear_eq_to_matrix(Equs, var)

print(a)

print([ type(i) for i in a])

"""
Result:
Matrix([
[     B,      0,      0,   0, 0],
[   A*B,      B,      0,   0, 0],
[A**2*B,    A*B,      B,   0, 0],
[A**3*B, A**2*B,    A*B,   B, 0],
[A**4*B, A**3*B, A**2*B, A*B, B]])

[<class 'sympy.core.symbol.Symbol'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.symbol.Symbol'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>,
<class 'sympy.core.symbol.Symbol'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.mul.Mul'>,
<class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.symbol.Symbol'>, <class 'sympy.core.numbers.Zero'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.symbol.Symbol'>]

"""
```
**The matrix a is correct this is what I am searching for but A and B  turned into normal Symbol not MatrixSymbol as initially defined. From a theoretical point of view the equation is still linear even if it is in matrix form thus this function should give correct response but no need to change the initial types**
