# 11342: BUG: pde_separate success can depend on order of separated functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11342](https://github.com/sympy/sympy/issues/11342) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2016-07-04 |
| **Updated** | 2019-03-15 |

## Body

Consider the two-dimensional heat equation

```
from sympy import Eq, Function, pde_separate, Derivative as D
from sympy.abc import x, y, t

u, U, T = map(Function, 'uUT')

eq = Eq(D(u(x, y, t), x, 2) + D(u(x, y, t), y, 2), D(u(x, y, t), t, 2))
functions = [T(t), U(x, y)]
```

Then

```
pde_separate(eq, u(x, y, t), functions)
```

works, returning

```
[Derivative(T(t), t, t)/T(t), Derivative(U(x, y), x, x)/U(x, y) + Derivative(U(x, y), y, y)/U(x, y)]
```

(the classical space-time separation of variables) but 

```
pde_separate(eq, u(x, y, t), functions[::-1])
```

fails, returning `None`.

As there's nothing in the documentation about a significance of the order of the argument `sep` of `pde_separate(eq, fun, sep)`, I assume that this is a bug.

