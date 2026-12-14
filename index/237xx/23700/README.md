# 23700: Unexpected ODE dsolve results and perhaps incorrect derivative of an ODE solution.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23700](https://github.com/sympy/sympy/issues/23700) |
| **State** | open |
| **Labels** | `Performance`, `solvers.dsolve` |
| **Opened** | 2022-06-28 |
| **Updated** | 2022-07-01 |

## Body

I'm studying an ODE [Full code (state-model.py), derivation etc](https://github.com/jk89/record-deck/tree/FEATURES/control/control/model)

`
kirchoff_newton_ode_sol = sp.dsolve(kirchoff_newton_ode, w_m(t), ics={w_m(0):0, sp.diff(w_m(t), t).subs(t,0): 0}) 
`

I get a solution with a term containing an integral wrt t of a function e_a(t) which does match my expections. The result is somewhat similar to wolfram alpha, so I'm sure it is not far away from being correct. The [wolfram solution](https://www.wolframalpha.com/input?i=%28d%5E2w%28t%29%2Fdt%5E2%29%28%28LJ%29%2FT%29%2B%28dw%28t%29%2Fdt%29%28%28LD%2BRJ%29%2FT%29%2Bw%28t%29*%28B%2B%28%28DR%29%2FT%29%29%3De%28t%29) has definite integral terms. Sympy dsolve method for this ODE has two integrals with no bounds(indefinite?) and two with a single 0 bound in the upper position and no lower bound. I'm not sure how to interpret this:

[ODE dsolve output with annotation](https://iili.io/jqjy0b.png)

Moreover when I take the differential of the solution to the ODE:

`first_diff_kirchoff_newton_ode_sol = sp.diff(kirchoff_newton_ode_sol, t)`

It has exactly the same output as the solution to the ODE. I don't think it has done the differential. I'de expect to see a term for de_a/dt and/or some of the exponents brought down to coefficients, I see neither.

[Differential of ODE output](https://raw.githubusercontent.com/jk89/record-deck/FEATURES/control/control/model/bldc-first_diff_kirchoff_newton_ode_solution.png)

