# 28284: limit use of solution checking during solve process

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28284](https://github.com/sympy/sympy/issues/28284) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2025-08-03 |
| **Updated** | 2025-08-05 |

## Body

This set of equations from [this stack overflow question](https://stackoverflow.com/questions/79722289/issue-with-sympy-solver-giving-different-results-based-off-order) can be solved by Groebner basis. If it can, is it necessary to check the solutions? Because checking can take a significant amount of time. Without checking the solution, times range from 0.5 to 5 seconds; with checking, times increase to about 1100 seconds for the longer form of the solution. But if Groebner reduces the system to a system of polynomials *that* portion should have well defined solutions and perhaps the solutions do not need to be checked in the nonlinear (multivariate polynomial) equations.
```python
from sympy.solvers import solve
import sympy as sy
from sympy import nsimplify

r=sy.Symbol('r')
p_f=sy.Symbol("p_f")
p_b=sy.Symbol("p_b")
n_b=sy.Symbol("n_b")
n_t=sy.Symbol("n_t")
gamma=sy.Symbol("gamma")
p_t=sy.Symbol("p_t")
d=sy.Symbol("d")
c=sy.Symbol("c")
n_t = 1

dtdt= r*(1-2**-n_t)*p_t+p_f*p_t*gamma-p_t*(d+c*n_t)
dbdt= r*(1-2**-n_b)*p_b+p_f*p_b*gamma-p_b*(d+c*n_b)
dfdt = r*p_f+p_b*r*2**-n_b-gamma*(p_t+p_b)*p_f-d*p_f
dtdt=sy.simplify(dtdt)

eqs=[dbdt,dtdt,dfdt];v=[p_t,p_b,p_f]
reqs=[nsimplify(i,rational=True) for i in eqs]
from time import time
from itertools import permutations
from sympy import count_ops
for e in permutations(reqs):
    for x in permutations(v):
        t=time()
        print(count_ops(solve(e,x,check=False,simplify=True)),time()-t)
```
output
```

1100 4.822035074234009
52 1.247046947479248
1100 4.568618535995483
52 0.5547311305999756
52 1.0658135414123535
52 0.8514766693115234
1100 4.064831733703613
52 0.815122127532959

With `check=True`

```
1096 29.77426791191101
52 1.3816981315612793
```
(With `check` and `simplify` being False you get the much longer times for the longer solution.)
