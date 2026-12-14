# 20077: Option to return implicit solution for ODE

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20077](https://github.com/sympy/sympy/issues/20077) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2020-09-13 |
| **Updated** | 2020-09-13 |

## Body

Sometimes, it is more useful to obtain implicit solutions than explicit solutions for ODE.
For example, `dsolve(y(x).diff(x) - x/y(x), y(x))` gives an explicit solution `[Eq(y(x), -sqrt(C1 + x**2)), Eq(y(x), sqrt(C1 + x**2))]`, but I want to use `y(x)**2 - x**2 = C1` which shows better properties as algebraic curves.

The only information I have found in the [docs](https://docs.sympy.org/dev/modules/solvers/ode.html#sympy.solvers.ode.dsolve) in ODE is
> dsolve() always returns an Equality class (except for the case when the hint is all or all_Integral). If possible, it solves the solution explicitly for the function being solved for. Otherwise, it returns an implicit solution.

While the only detour I have found so far is
```
x = Symbol('x')
y = Function('y')
dsolve(y(x).diff(x) - x/y(x), y(x), hint='separable_Integral')
```
which allows to express such separable ODE as implicit solution involving integrals (Using the hint `separable` attempts to solve the equation in explicit form)

However, I'm not sure if implicit solutions apply to more wider families of differential equations than separable 1st order ODEs
