# 28818: Matrix derivative of multivariate normal PDF fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28818](https://github.com/sympy/sympy/issues/28818) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-12-23 |
| **Updated** | 2025-12-28 |

## Body

This fails:

```python
from sympy.abc import i,j,k, m,n
from sympy import *
from sympy.stats import *

mu = MatrixSymbol("mu", k, 1)
sigma = MatrixSymbol("sigma", k, k)

X = MultivariateNormal("X", mu, sigma)
x = MatrixSymbol("x", k, 1)

d = density(X)(x).args[0]

d1 = d.replace(exp, lambda x: x.applyfunc(exp))

de = d1.applyfunc(log).expand()

out = de.diff(mu)
```

probably some problem with `ArrayDiagonal` flattening.
