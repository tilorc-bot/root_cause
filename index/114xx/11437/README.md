# 11437: Stuck in loop while printing complicated `Sum`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11437](https://github.com/sympy/sympy/issues/11437) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2016-07-26 |
| **Updated** | 2019-03-13 |

## Body

The following code executes in a timely manner:

``` [Python]
from sympy import *
m,r = symbols('m r', integer=True, positive=True)
xxx = Add(Sum(2*factorial(m + 1/2)/(m*(m + 1)*factorial(m - 1/2)), (m, 2, r)),
 Sum(2*factorial(m + 1/2)/(m*(m + 1)*factorial(m - 1/2)), (m, 2, oo)))
```

However, calling `xxx.__repr__()` seems to get stuck in some kind of loop.

