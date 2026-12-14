# 19645: erf(x) + erfc(x) == 1 gives False 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19645](https://github.com/sympy/sympy/issues/19645) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-06-25 |
| **Updated** | 2025-04-01 |

## Body

```python
>>> from sympy.abc import x
>>> from sympy import exp, sqrt, integrate,oo,pi
>>> expr = sqrt(2)*exp(-x**2/50 + x/25 - 1/50)/(10*sqrt(pi))
>>> integrate(expr, (x,-oo,oo))
-erfc(sqrt(2)/10)/2 + 5*sqrt(2)*(-sqrt(2)*pi*exp(1/50)*erf(sqrt(2)/10)/10 + sqrt(2)*pi*exp(1/50)/10)*exp(-1/50)/(2*pi) + 1
>>> integrate(expr, (x,-oo,oo)).simplify()
-erfc(sqrt(2)/10)/2 - erf(sqrt(2)/10)/2 + 3/2
>>> integrate(expr, (x,-oo,oo)).simplify() == 1 # expected as True
False
```
That may be False because of the following:
```python
>>> ex = erf(x) + erfc(x)
erf(x) + erfc(x)
>>> ex.simplify() == 1
False
>>> ex == 1
False
```
Please let me know if there is a way to assert that `integrate(expr, (x,-oo,oo)).simplify()` is equal to 1
