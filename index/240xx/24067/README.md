# 24067: incorrect limit in simple parametric rational polynomial 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24067](https://github.com/sympy/sympy/issues/24067) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2022-09-18 |
| **Updated** | 2022-09-22 |

## Body

Verison: 1.11.1
Problem: Incorrect limit

```
from sympy import *
x = symbols('x')
n = symbols('n', positive=True, integer=True)
expr = (5*x)**(n+2)/x**2
print(limit(expr, x, 0))  # result is oo
print(limit(expr.simplify(), x, 0))  # result is 0
expr = x**(n+2)/x**2
print(limit(expr, x, 0))  # result is 0
```
Output is 
```
oo
0
0
```
The analytic limit is zero by easy algebra and the $n>0$ bound.
 $\lim_{x\rightarrow 0}\frac{(5x)^{n+2}}{x^2}=5^{n+2}\lim_{x\rightarrow 0}x^n = 0$
Without the contant $5$ or with a `simplify`, the limit is correct.


