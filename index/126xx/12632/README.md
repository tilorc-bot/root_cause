# 12632: Integration of a sum of displaced Heaviside functions is not correct

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12632](https://github.com/sympy/sympy/issues/12632) |
| **State** | open |
| **Labels** | `functions`, `integrals` |
| **Opened** | 2017-05-11 |
| **Updated** | 2019-03-09 |

## Body

The issue arises with the function` f=Heaviside(x)-Heaviside(x-1)`, specifically when you try to integrate it. for some reason` sympy.intgrate(f,x)` produces a function with very strange properties:

1-> a downwards ramp from - infinity to -1
2-> a discontinuity in x=1

The first issue is strange as f doesn't have any discontinuity in x=-1. 
the function f has a discontinuity in x=1, its integral should only have an instantáneos change in slope.

I include a sample code where the issue occurs:

> import sympy
> from sympy.functions.special.delta_functions import Heaviside
> from sympy.plotting import plot
> 
> x=sympy.Symbol('x')
> H=Heaviside(x)
> H2=H-Heaviside(x-1)
> plot(H2)
> R2=sympy.integrate(H2,x)
> plot(R2)
> D=sympy.diff(R2,x)
> plot(D)
