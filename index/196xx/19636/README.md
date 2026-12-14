# 19636: Numerical integration (evalf) of piecewise defined function takes unneccesarily long time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19636](https://github.com/sympy/sympy/issues/19636) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-06-24 |
| **Updated** | 2020-06-29 |

## Body

Numerical integration of a piecewise function takes ages if the range of integration contains more than one region of the piecewise defined function:
```python
from sympy import Integral, Piecewise, Symbol
import timeit
x = Symbol('x')
fun1 = Piecewise((1, x<e), (1/log(x), True))
x1 = 0.5
x2 = e+1
%time print(Integral(fun1, (x, x1,e)).evalf() + Integral(fun1, (x, e,x2)).evalf())
%time print(Integral(fun1, (x, x1,x2)).evalf())
```
Returns:
```
3.08205246495229
CPU times: user 445 ms, sys: 0 ns, total: 445 ms
Wall time: 445 ms
3.08205217
CPU times: user 24.5 s, sys: 7.07 ms, total: 24.5 s
Wall time: 24.5 s
```
Both results are roughly similar (why only roughly?) but the second takes 30 times longer! When I evaluated it the first time, it took more than a minute. This seems unnecessary.
