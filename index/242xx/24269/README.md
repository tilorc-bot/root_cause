# 24269: nonlinsolve issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24269](https://github.com/sympy/sympy/issues/24269) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2022-11-16 |
| **Updated** | 2022-11-24 |

## Body

Trying to run the following code:

```
x, y, a, b, c, d = symbols('x y a b c d', real =True)
f = exp(-x**2 - 2*y**2)*y
g1 = a**2 + x**2 + y**2 - 1
g2 = b**2 - y
L = f - c* g1 - d *g2
vars = Matrix(list(L.free_symbols))
nonlinsolve(L.diff(vars),list(vars))
```
And I'm getting an attribute error:
```AttributeError: 'ProductSet' object has no attribute 'as_coeff_Mul'```
Am I using nonlinsolve incorrectly or is something weird going on?
