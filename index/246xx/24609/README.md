# 24609: solve returns multiple identical solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24609](https://github.com/sympy/sympy/issues/24609) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2023-01-27 |
| **Updated** | 2023-03-10 |

## Body

I'm testing Sympy 1.12.dev against some of my examples.

Up to SymPy 1.11.1, the last command returned only a single solution. Now, it returns 3 identical solutions. Why?

```python
from sympy import *

D, R, H, B_g, V, D_c = symbols("D, R, H, B_g, V, D_c", real=True, positive=True)
Sigma_f, Sigma_a, nu = symbols("Sigma_f, Sigma_a, nu", real=True, positive=True)
x = symbols("x", real=True, positive=True)
expr = -Sigma_f*nu*(2**Rational(2, 3)*pi**Rational(2, 3)*D_c*(Float('23.136099999999995', precision=53) + pi**2/x**2)/(6*V**Rational(2, 3)*x**Rational(1, 3)) - 2**Rational(2, 3)*pi**Rational(8, 3)*D_c/(2*V**Rational(2, 3)*x**Rational(7, 3)))/(2**Rational(2, 3)*pi**Rational(2, 3)*D_c*x**Rational(2, 3)*(Float('23.136099999999995', precision=53) + pi**2/x**2)/(4*V**Rational(2, 3)) + Sigma_a)**2
solve(expr, x)
# [0.923676286519411, 0.923676286519411, 0.923676286519411]
```
