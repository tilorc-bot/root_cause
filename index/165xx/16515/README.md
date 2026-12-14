# 16515: sympy can't solve differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16515](https://github.com/sympy/sympy/issues/16515) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-03-31 |
| **Updated** | 2019-04-01 |

## Body

I am relatively new to sympy but well versed in python. Please take a look at the following, this to me seems like a simple pde but sympy cannot solve it

```
from sympy import *
from sympy.abc import r, t

init_printing()
u, R, T = map(Function, 'uRT')
c_h = symbols('c_h')

eq = Eq((1/r)*u(r,t).diff(r)+u(r,t).diff(r,2)-u(r,t).diff(t))

pdsolve(eq)
```

I get an `NotImplementedError` related to the fact that no `hint` can be found since

`classify_pde(eq)` returns an empty tuple.

Am I doing something wrong or is this indeed a bug?  Thanks.
