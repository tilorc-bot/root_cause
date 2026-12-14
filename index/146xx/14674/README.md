# 14674: Performance regression in LagrangesMethod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14674](https://github.com/sympy/sympy/issues/14674) |
| **State** | open |
| **Labels** | `Performance`, `calculus`, `physics.mechanics` |
| **Opened** | 2018-04-29 |
| **Updated** | 2019-10-27 |

## Body

Offending PRs:

- https://github.com/sympy/sympy/pull/13892
- https://github.com/sympy/sympy/pull/13751
- https://github.com/sympy/sympy/pull/13641

Benchmark:

http://www.moorepants.info/misc/sympy-asv/#physics.mechanics.lagrange.LagrangesMethodMassSpringDamper.time_lagrangesmethod_mass_spring_damper
