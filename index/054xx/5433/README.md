# 5433: Implement solvers for Cauchy-Euler differential equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5433](https://github.com/sympy/sympy/issues/5433) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2011-05-02 |
| **Updated** | 2020-03-07 |

## Body

See http://en.wikipedia.org/wiki/Cauchy_euler_ode .  The ODE is of the form `a_n*x**n*f(x).diff(x, n) + … + a_1*x*f(x).diff(x) + a_0 = 0`.  These can be solved in a general way, either by making the substitution x = exp(u), or by solving a so called indicial equation (probably implementing it in the second way would be better).  

The methods of undetermined coefficients and variation of parameters can also be applied to this (the already existing methods should be adopted).

I started this a long time ago, but got caught up in deficiencies in match() when trying to implement it in classify_ode() and hence never got very far with it.  See https://github.com/asmeurer/sympy/tree/cauchy-euler .  That should be a good starting place for anyone who wants to implement this.

By the way, the general form of the ODE can actually have `(x - x0)**i` terms (this is where I had the problems with match(), see issue #4883 ).

Original issue for #5433: http://code.google.com/p/sympy/issues/detail?id=2334
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4883
Original owner: https://code.google.com/u/asmeurer@gmail.com/

