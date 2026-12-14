# 16949: solve is too slow for small systems of equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16949](https://github.com/sympy/sympy/issues/16949) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solve` |
| **Opened** | 2019-06-03 |
| **Updated** | 2019-07-05 |

## Body

The following problem is solved almost instantaneously in both SageMath and Matlab, but it takes much longer in sympy. The problem has 8 solutions. If I use `manual=True`, solve is very fast, but it finds only 2 solutions.
If I try a bigger problem with the same structure, it takes forever in sympy but only a few seconds in SageMath and Matlab.

```
from sympy import *

init_printing()

t, tp, tq, ptq2, D, eps = symbols('t tp tq ptq2 D epsilon', nonnegative=True)
a, b, s = symbols('a b s', nonnegative=True)
mu_a, mu_b, mu_s = symbols('mu_a mu_b, mu_s', nonnegative=True)

L = (D*s*s + a*a + b*b - 2*s*t - 2*a*tp - 2*b*tq + 2*s*a + 2*s*b + 2*a*b*ptq2)
L += eps*(a-b)*(a-b)
L += -mu_a*a - mu_b*b - mu_s*s

primal_vars = [a, b, s]
dual_vars = [mu_a, mu_b, mu_s]

eqs = [diff(L, var) for var in primal_vars]
eqs += [dv * pv for pv, dv in zip(primal_vars, dual_vars)]

solve(eqs, primal_vars + dual_vars)
```

