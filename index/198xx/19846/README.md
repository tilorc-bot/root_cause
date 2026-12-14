# 19846: Cannot compute Gaussian integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19846](https://github.com/sympy/sympy/issues/19846) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-07-26 |
| **Updated** | 2020-07-28 |

## Body

Sympy doesn't seem to be able to compute at least some of the Gaussian definite integrals in this list:
https://en.wikipedia.org/wiki/List_of_integrals_of_Gaussian_functions

Example:
```
from sympy import *
from sympy.stats import Normal, density, cdf
x, a = symbols('x a', real=True)
X = Normal('X',0,1)
integrate(cdf(X)(x-a)*density(X)(x) ,(x,-oo,oo), conds='none')
```

Is this a limitation or am I doing something wrong?
Thanks
