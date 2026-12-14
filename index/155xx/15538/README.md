# 15538: Numeric evaluation of Fresnel-type integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15538](https://github.com/sympy/sympy/issues/15538) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-11-23 |
| **Updated** | 2019-01-25 |

## Body

Numeric evaluation of Fresnel-type integrals (increasingly rapid oscillation) is problematic: 
```
>>> import sympy as sym
>>> x = symbols('x')
>>> sym.Integral(sym.sin(x**2), (x, 0, oo)).evalf()
-0.e+104
```
Of course, this is the result of `mpmath.quad` not being able to handle the integral. But if given a suitable hint (zeros of the oscillatory integrand) `quadosc` can do better. 
```
>>> import mpmath as mp
>>> mp.quadosc(lambda x: mp.sin(x**2), [0, mp.inf], zeros=lambda n: mp.sqrt(mp.pi*n))
mpf('0.62665706865775017')
```

This is a long shot, but perhaps SymPy could try to detect oscillation and use `solveset` to produce a `zeros` hint for `quadosc`...  
```
>>> sym.solveset(sym.sin(x**2), x, Interval(0, oo))
Union(ImageSet(Lambda(_n, sqrt(_n)*sqrt(pi)), Integers), ImageSet(Lambda(_n, -sqrt(_n)*sqrt(pi)), Integers))
```
(This part would need to be more accurate.)
