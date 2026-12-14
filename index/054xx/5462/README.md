# 5462: integrate(1/(x**2+y**2)**(Rational(3,2)),x) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5462](https://github.com/sympy/sympy/issues/5462) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2011-05-11 |
| **Updated** | 2026-07-01 |

## Body

```
This integral is used in physics e.g. for deriving the magnetic flux density for a coil by integrating over a conductor loop.

In [2]: integrate(1/(x**2+y**2)**(Rational(3,2)),x)
Out[2]:
⌠                
⎮      1         
⎮ ──────────── dx
⎮          3/2   
⎮ ⎛ 2    2⎞      
⎮ ⎝x  + y ⎠      
⌡                

expected:
x/(sqrt(x**2+y**2)*y**2)
```

Original issue for #5462: http://code.google.com/p/sympy/issues/detail?id=2363
Original author: https://code.google.com/u/110456288150468796683/

