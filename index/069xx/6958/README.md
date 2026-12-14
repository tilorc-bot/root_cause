# 6958: dsolve-based integrator for integrals with derivatives of undefined functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6958](https://github.com/sympy/sympy/issues/6958) |
| **State** | open |
| **Labels** | `integrals`, `solvers.dsolve` |
| **Opened** | 2013-06-03 |
| **Updated** | 2020-03-07 |

## Body

From https://github.com/sympy/sympy/pull/2146#issuecomment-18799916 .  A way to compute `integral(diff(f(x)*g(x), x), x)`.

There is also a way to do it with dsolve. Let `h(x) = Integral(diff(f(x)*g(x), x), x)`. Then differentiate both sides, and solve the differential equation in `f(x)`. Then, solve the result for `h(x)`.
```
In [4]: solve(dsolve(diff(f(x)*g(x), x) - h(x).diff(x), f(x)), h(x))
Out[4]: [-C₁ + f(x)⋅g(x)]
```
