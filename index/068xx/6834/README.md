# 6834: solve misses some solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6834](https://github.com/sympy/sympy/issues/6834) |
| **State** | open |
| **Labels** | `polys`, `solvers`, `solvers.nsolve`, `solvers.solve` |
| **Opened** | 2013-04-06 |
| **Updated** | 2020-03-07 |

## Body

From http://stackoverflow.com/q/15830406/161801
```
from sympy import *

# set up symbols
a, b = symbols("a b", real=True)
t = a+I*b
T = functions.conjugate(t)

# set up polynomial
a1=0.005+I*0.0009
a2=0.9+I*-0.9
a3=0.4+I*0.5
a4=8+I*-80
a5=284+I*-1.5
a6=27100+I*-11500
poly=t**2 * T * a1 + t * T * a2 + t**2 * a3 + T * a4 + t * a5 + a6

# Trying to solve symbolically...
solve([re(poly), im(poly)], a, b)
#     Output: []

# Solving numerically works, but only finds one solution...
nsolve((re(poly), im(poly)), (a, b), (0, 0))
#     Output: matrix(
#             [['-137.962596090596'],
#              ['52.6296963395752']])

# verify with two solutions obtained in Maxima
poly.subs({a:-137.9625935162095, b:52.6296992481203}).n()
#     Output: 0.000540354631040322 + 0.00054727003909351*I
poly.subs({a:-332.6474382554614+I*-185.9848818313149, b:258.0065640091016+I*-272.3344263478699}).n()
#     Output: -6.55448222470652e-12 - 1.41238056784605e-12*I
```
I thought it would help to call expand after re() and im(), so that they are actually polynomials, and also to replace a and b with complex variables, so that it doesn't filter out complex ones, but even then, it still doesn't find any solutions:
```
In [31]: solve([re(poly).expand().subs({a:x, b:y}), im(poly).expand().subs({a:x, b:y})], x, y)
Out[31]: []
```
