# 10176: Can't solve piecewise function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10176](https://github.com/sympy/sympy/issues/10176) |
| **State** | open |
| **Labels** | `Performance`, `calculus`, `functions.elementary.piecewise`, `solvers.solve` |
| **Opened** | 2015-11-28 |
| **Updated** | 2020-03-08 |

## Body

I have this code: But I can't resolve it, because python (sympy) says `RuntimeError: maximum recursion depth exceeded while calling a Python object`. How can I resolve this problem?

```
from __future__ import division
from sympy import *
import numpy as np

def wealth_evolution(delta, wealth=10, rate=0.13, q=1, realEstate=0.1, prev_price=56):
    price = symbols('p')
    z = rate - ((price-prev_price) / (price + q / rate))
    k = delta * Piecewise((oo, z <= 0), (1 / z, z > 0))
    wantedEstate = (wealth / (price + q / rate)) * Piecewise((1, k > 1), (k, k <= 1)) - realEstate
    return wantedEstate


def solverx(wantedEstate, build=0.5):
    price = symbols('price')
    return solve(wantedEstate+build, price)

if __name__ == "__main__":
    sum_of_purchase = []
    for delta in range(1,300):
        sum_of_purchase.append(wealth_evolution(delta))
    x = np.sum(sum_of_purchase)
    print solverx(x)
```

