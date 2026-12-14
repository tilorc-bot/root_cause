# 17928: This integral yields different values if a constant is inside or outside the expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17928](https://github.com/sympy/sympy/issues/17928) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals.definite` |
| **Opened** | 2019-11-19 |
| **Updated** | 2020-01-12 |

## Body

Consider the following minimal example. Since `c` is constant with respect to `x`, it can be put inside or outside the integral, as shown in `sol1` and `sol2`, and the results should be the same. But they are not.

```python
print('This is a bug report of two expressions that should yield the same value...')
from sympy import symbols, exp, integrate, factor

x,a,d = symbols('x,a,d', positive=True)
c = 1 / (exp(-a)-exp(-a-d))
sol1 = integrate(c*x*exp(-x), (x,a,a+d))
sol2 = c*integrate(x*exp(-x), (x,a,a+d))
print('They are diferent (subtraction not zero) :', float((sol1-sol2).subs({a:0,d:1})))
```
Output shows `0.37...` and the two expressions `sol1` and `sol2` are indeed very different (`sol2` is the correct one).
