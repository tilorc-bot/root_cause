# 19089: Incorrect quadric spline 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19089](https://github.com/sympy/sympy/issues/19089) |
| **State** | open |
| **Labels** | `Documentation`, `functions` |
| **Opened** | 2020-04-08 |
| **Updated** | 2022-12-11 |

## Body

``` python
from sympy import *
DataPointsDomain = [1.,2.,2.5,3.,4.]
DataPointsRange =  [1.,5.,7.,8.,2.]
x = symbols('x')
s = interpolating_spline(2, x, DataPointsDomain, DataPointsRange)
print(s.subs(x, 3.4))
s
```
Analytically the result is 7.04 but spline 6.95818181818186
