# 21708: Odd behavior for integral of shifted Gaussian

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21708](https://github.com/sympy/sympy/issues/21708) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2021-07-05 |
| **Updated** | 2021-07-10 |

## Body

I've been trying to compute a set of Gaussian integrals using Sympy and have noticed some strange behavior. I've provided the simplest example of such behavior here
```
>>> import sympy as sym
>>> x = sym.symbols("x", real = True)
>>> sym.integrate(x*sym.exp(-(x + 1)**2), (x, -sym.oo, sym.oo)) 
-sqrt(pi)*(2 - erfc(1))/2 - sqrt(pi)*erfc(1)/2
>>> sym.integrate(x*sym.exp(-(x - 1)**2), (x, -sym.oo, sym.oo)) 
sqrt(pi)
```
though many more examples exist. For some reason Sympy seems to make the problem a lot harder than necessary (reflected in longer compute times, especially when there are additional parameters) when the Gaussian is shifted by +1 instead of -1. Both answers are correct numerically, but I have hard time believing that this is intended behavior, and I suspect that the added complexity might compound in situations where the integrals are more complicated.
