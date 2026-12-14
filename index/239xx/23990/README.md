# 23990: Distinction between total and partial derivative missing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23990](https://github.com/sympy/sympy/issues/23990) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-08-29 |
| **Updated** | 2025-04-01 |

## Body

As reported in https://stackoverflow.com/questions/73426255/why-does-substitution-into-a-sympy-derivative-only-partly-work/73426691#73426691, the following code introduces a dummy variable in the result:
```
from sympy import *
c = Symbol('c')
a = Function('a')(c)
b = Function('b')(c)
V = Function('V')
print(diff(V(a,b,c),c))
```
returns:
`Derivative(V(a(c), b(c), c), a(c))*Derivative(a(c), c) + Derivative(V(a(c), b(c), c), b(c))*Derivative(b(c), c) + Subs(Derivative(V(a(c), b(c), _xi_3), _xi_3), _xi_3, c)`
This is because the last term should be $\frac{\partial V(a,b,c)}{\partial c}$, but `Derivative(V(a,b,c), c)` would express a total, not partial derivative. It seems that a way to distinguish between total and partial derivative in this notation is missing. The introduction of the dummy variable makes substitution into the result awkward, as discussed in stackoverflow.
