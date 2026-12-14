# 15706: Integration of x**(S(9)/2) * log(x) takes about 15 minutes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15706](https://github.com/sympy/sympy/issues/15706) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-12-28 |
| **Updated** | 2019-01-20 |

## Body

The integration of `x**(S(9)/2) * log(x)` is an easy calculus exercise (by parts once), but SymPy takes about 15 minutes on my computer. 
```
>>> from sympy import *
>>> from time import time
>>> x = symbols('x', positive=True)
>>> tc = time(); integrate(x**(S(9)/2)*log(x), x); print(time() - tc)
2*x**(11/2)*log(x)/11 - 4*x**(11/2)/121
947.0029301643372
```
The amount of time grows rapidly with the exponent; I would not want to try 99/2.  
 
Should manual integration be tried before heurisch (which takes so long)?
```
>>> tc = time(); integrate(x**(S(9)/2)*log(x), x, manual=True); print(time() - tc)
4*x**(11/2)*log(x**(9/2))/99 - 4*x**(11/2)/121
0.660252571105957
``` 
