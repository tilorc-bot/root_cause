# 26681: collect function bug

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26681](https://github.com/sympy/sympy/issues/26681) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-06 |
| **Updated** | 2024-06-07 |

## Body

if you run the code below you get the error this time:

from sympy import Symbol, symbols, collect, expand, Function
x = Symbol("x", real = True)
theta = Symbol("theta", real = True)
t = Symbol("t", real = True)
u = symbols('u', real = True, cls = Function)(x, theta, t)
v = symbols('v', real = True, cls = Function)(x, theta, t)

expr = u.diff(x, x, t) * x + u.diff(x, x, t) * t + x * v.diff(x, t)

expr = collect(expand(expr), u.diff(x, x, t))
print(expr)



when you have two multi-variable like u and v or more in expr collect can't be done but mathematically it should do it very easily
