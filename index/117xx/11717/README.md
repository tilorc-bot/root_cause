# 11717: dsolve(): classify_ode() is inefficient

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11717](https://github.com/sympy/sympy/issues/11717) |
| **State** | open |
| **Labels** | `Performance`, `solvers.dsolve` |
| **Opened** | 2016-10-13 |
| **Updated** | 2020-03-05 |

## Body

The docs claim:

"The idea is that there is a classify_ode() function, which takes in an ODE and tells you what hints, if any, will solve the ODE. It does this without attempting to solve the ODE, so it is fast." [source](http://docs.sympy.org/latest/modules/solvers/ode.html#module-sympy.solvers.ode)

but trying to match all possible hints is actually **not** fast. When profiling the [dsolve benchmark](https://github.com/sympy/sympy_benchmarks/blob/master/benchmarks/dsolve.py), I see that about one third of the time is spent in `classify_ode()`, and if I use one of the _Integral hints, that do little computation, the fraction can become more than 90%.

Clearly, the solution is to let `dsolve()` run only the relevant matches, which means stopping after the first match for `hint='default'` and running only the corresponding match when giving a specific hint. This does however require a major refactoring of the `ode` module.

