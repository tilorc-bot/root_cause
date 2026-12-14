# 15416: 45X slowdown in (matrix) differentiation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15416](https://github.com/sympy/sympy/issues/15416) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2018-10-22 |
| **Updated** | 2019-11-28 |

## Body

PR ##15049 introduced a significant slowdown in differentiation. See these benchmark results:

- 813% slowdown http://www.moorepants.info/misc/sympy-asv/#large_exprs.TimeLargeExpressionOperations.time_jacobian_wrt_functions
-  3747% slowdown http://www.moorepants.info/misc/sympy-asv/#large_exprs.TimeLargeExpressionOperations.time_jacobian_wrt_symbols
- 816% slowdown http://www.moorepants.info/misc/sympy-asv/#large_exprs.TimeLargeExpressionOperations.time_manual_jacobian_wrt_functions
- 206% slowdown http://www.moorepants.info/misc/sympy-asv/#physics.mechanics.kane.KanesMethodMassSpringDamper.time_kanesmethod_mass_spring_damper
- 1104% slowdown http://www.moorepants.info/misc/sympy-asv/#physics.mechanics.lagrange.LagrangesMethodMassSpringDamper.time_lagrangesmethod_mass_spring_damper
- http://www.moorepants.info/misc/sympy-asv/#dsolve.TimeDsolve01.time_dsolve
![selection_307](https://user-images.githubusercontent.com/276007/47322518-1c266f80-d60d-11e8-8713-e98ce542c99c.png)

They are all likely the same issue related to slower `.jacobian()` calls.
