# 21445: `solve` can sometimes hang when passed a list containing 1 equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21445](https://github.com/sympy/sympy/issues/21445) |
| **State** | open |
| **Labels** | `Performance`, `polys`, `solvers.solve` |
| **Opened** | 2021-05-09 |
| **Updated** | 2021-05-19 |

## Body

I have no idea why this happens. I discovered this with the following snippet:

    from sympy import *
    
    
    def deg2rad(deg):
        rad = deg * pi / 180
        return rad
    
    
    def phasor(z, degrees):
        return simplify(z * exp(I * deg2rad(degrees)))
    
    
    I_D = phasor(12, 143.13)
    I_L = phasor(24.74, -50.91)
    I_R = symbols('I_R')
    
    f = I_D + I_L + I_R - phasor(15, 0)
    
    s = solve(f)

If you encapsulate the definition of `f` with brackets to make it a list, it hangs. This code was in a scratch file, so I don't have previous versions of it saved, but I have written several similar scripts where `f` was a list containing just one equation and it didn't have a problem.
