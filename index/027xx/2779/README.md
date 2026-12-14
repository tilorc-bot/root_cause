# 2779: solve() hangs on equation with square roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2779](https://github.com/sympy/sympy/issues/2779) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solve` |
| **Opened** | 2014-01-16 |
| **Updated** | 2022-02-04 |

## Body

Here is simple demonstration code:

```
import sympy
from sympy import Symbol,solve,ImmutableMatrix

r1x=Symbol('r1x')
r1y=Symbol('r1y')
r2x=Symbol('r2x')
r2y=Symbol('r2y')

ux=Symbol('ux')
uy=Symbol('uy')

angle=Symbol('angle')

r1=ImmutableMatrix([r1x,r1y])
r2=ImmutableMatrix([r2x,r2y])
u=ImmutableMatrix([ux,uy])

eq_a = (u-r1).dot(r2-r1) - sympy.cos(angle)*(u-r1).norm()*(r2-r1).norm()

print eq_a

print 'solving eq_a for x...'
sol_x = solve(eq_a,ux)   # <--- hangs here
print sol_x
```

It looks like pretty simple equation (for ux):

```
(-r1x + r2x)*(-r1x + ux) + (-r1y + r2y)*(-r1y + uy) - sqrt(Abs(-r1x + r2x)**2 + Abs(-r1y + r2y)**2)*sqrt(Abs(-r1x + ux)**2 + Abs(-r1y + uy)**2)*cos(angle)
```

I tried to add flag real=True in all Symbol's and got the same result - process hangs on solve() and slowly consumes more and more memory. The eq_a with real Symbols looks this way:

```
(-r1x + r2x)*(-r1x + ux) + (-r1y + r2y)*(-r1y + uy) - sqrt((-r1x + r2x)**2 + (-r1y + r2y)**2)*sqrt((-r1x + ux)**2 + (-r1y + uy)**2)*cos(angle)
```

