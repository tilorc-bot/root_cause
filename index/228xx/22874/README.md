# 22874: nonlinsove returns nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22874](https://github.com/sympy/sympy/issues/22874) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2022-01-17 |
| **Updated** | 2026-11-05 |

## Body

`nonlinsolve([-2*(x - exp(y)), (2*x - 3*exp(2*y))*exp(y)],x,y)` returns `{(nan, nan), (2*e^(2*_n*i*pi)/3, ImageSet(Lambda(_n, 2*_n*i*pi + ln(2/3)), Integers))}`

