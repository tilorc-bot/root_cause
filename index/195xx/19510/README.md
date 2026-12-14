# 19510: Exception while solving a polynomial

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19510](https://github.com/sympy/sympy/issues/19510) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-06-07 |
| **Updated** | 2020-06-09 |

## Body

```python
import sympy

x = sympy.Symbol('x')
a = sympy.Symbol('a')

expr = x ** 4 + (-12.000001 - a) * x ** 3 + (47 + 12 * a) * x ** 2 + (-60 + -47 * a) * x + 60 * a

from sympy.solvers import solve
solve(expr, x)
```
If we put 12 instead of 12.000001, we get correct roots [3, 4, 5, a]. But if we make it 12.000001, it throws [an exception](http://code.re/pdc):
```
D:\main\programs\anaconda\lib\site-packages\sympy\core\function.py in nfloat(expr, n, exponent)
   3080             return type(expr)([(k, nfloat(v, n, exponent)) for k, v in
   3081                                list(expr.items())])
-> 3082         return type(expr)([nfloat(a, n, exponent) for a in expr])
   3083     rv = sympify(expr)
   3084 

TypeError: __new__() missing 1 required positional argument: 'cond'
```
