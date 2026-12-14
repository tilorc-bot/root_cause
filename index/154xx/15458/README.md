# 15458: Binomial sum returns a Piecewise with unnecessary conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15458](https://github.com/sympy/sympy/issues/15458) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise` |
| **Opened** | 2018-11-06 |
| **Updated** | 2019-04-03 |

## Body

```
from sympy import *
a, b = symbols('a b', positive=True)
k, n = symbols('k n', nonnegative=True, integer=True)
summation(binomial(n, k)*a**(n-k)*b**k, (k, 0, n))
```
returns 
```
a**n*Piecewise(((1 + b/a)**n, ((-n >= 0) & (b/a <= 1)) | ((-n < 0) & (b/a <= 1))), (Sum(a**(-k)*b**k*binomial(n, k), (k, 0, n)), True))
```
The restriction on `b/a` is not necessary, the sum is `(a+b)**n` regardless of it. 
