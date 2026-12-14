# 13448: Seems to be a dsolve speed regression after 1.0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13448](https://github.com/sympy/sympy/issues/13448) |
| **State** | open |
| **Labels** | `Performance`, `solvers.dsolve` |
| **Opened** | 2017-10-14 |
| **Updated** | 2020-03-05 |

## Body

Somewhere here:

https://github.com/sympy/sympy/compare/307eaae4...b1041811

but not clear what it might be.

Benchmark:

http://www.moorepants.info/misc/sympy-asv/#dsolve.TimeDsolve01.time_dsolve
