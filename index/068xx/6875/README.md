# 6875: Unable to integrate function involving sech^2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6875](https://github.com/sympy/sympy/issues/6875) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2013-04-24 |
| **Updated** | 2021-11-19 |

## Body

```
Tried to do the following definite integral:
 integrate(x**2/cosh(x)**2,(x,0,oo))
which I know comes out to pi/12.  But sympy just thinks for a while and then returns the integral back to me
```

Original issue for #6875: http://code.google.com/p/sympy/issues/detail?id=3776
Original author: https://code.google.com/u/109276504869687353632/

