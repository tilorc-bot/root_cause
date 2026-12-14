# 21940: Solved ODE by Sympy doesn't satisfy the given initial condition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21940](https://github.com/sympy/sympy/issues/21940) |
| **State** | open |
| **Labels** | `solvers`, `solvers.dsolve` |
| **Opened** | 2021-08-25 |
| **Updated** | 2021-08-28 |

## Body

I'm trying to solve the following simple ODE using `dsolve` function in Sympy

    v = sp.Function('v', real=True)
    t, g, m, c = sp.symbols('t g m c', positive=True, real=True)
    eq = sp.Eq(v(t).diff(t), g - c/m*v(t)**2)
    sol = sp.dsolve(eq, v(t), ics={v(0):0})

The result isn't as simple as expected but the strange point is that if you check the solution to insure that the given initial condition is satisfied, it doesn't return the correct result (```v(0)=0```), as passed in the `dsolve` by ```ics``` argument.

    sol.subs(t,0)

I already have asked this question in the Stackoverflow and it seems that there is an internal issue.
[Solved ODE by Sympy doesn't satisfy the given initial condition](https://stackoverflow.com/questions/68901115/solved-ode-by-sympy-doesnt-satisfy-the-given-initial-condition)
