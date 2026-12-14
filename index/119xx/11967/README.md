# 11967: There is no clean way to define a system's potential energy expression in LagrangesMethod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11967](https://github.com/sympy/sympy/issues/11967) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2016-12-21 |
| **Updated** | 2022-04-14 |

## Body

When forming Lagrange's equations the potential energy expression, in general, is composed of individual components that map to particles and bodies. For example, if a spring is connected between two particles, the potential energy expression will look like `k/2/x**2` where `x` is the distance between the two particles. This is a system wide definition of the spring's potential energy and can't necessarily be mapped to the `.potential_energy` attribute on the two particles. Maybe the `lagrangian` function needs an optional keyword argument that accepts generic potential energy expressions. 
