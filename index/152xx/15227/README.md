# 15227: too long to calculate integrate(ln(1-x)*ln((1+x)**2)/x, (x, 0, 1))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15227](https://github.com/sympy/sympy/issues/15227) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-09-13 |
| **Updated** | 2019-06-20 |

## Body

latest cloned sympy with py 3 on Win7 64 bits

[wolframalpha](https://www.wolframalpha.com/input/?source=nav&i=integrate(ln(1-x)*ln((1%2Bx)**2)%2Fx,+(x,+0,+1))) calculated it quickly and the gave the answer `-1.50257`

scipy did it quickly too
```
import numpy as np
import scipy.integrate

def f(x):
    return np.log(1-x)*np.log((1+x)**2)/x

print(scipy.integrate.quad(f, 0, 1)[0])
```

but even after 3 minutes, sympy still can not finish the calculation. So I killed python
```
from sympy import *
x = symbols('x', real=True)

import time

st = time.time()
print('start at %s' % time.asctime())
res = integrate(ln(1-x)*ln((1+x)**2)/x, (x, 0, 1))
et = time.time()
print(et-st)

print(res)

```

so, what is the matter?
