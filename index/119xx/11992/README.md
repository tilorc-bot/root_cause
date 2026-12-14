# 11992: Cannot compute integral which has analytic result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11992](https://github.com/sympy/sympy/issues/11992) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-12-27 |
| **Updated** | 2021-10-18 |

## Body

The following integrals should be easy to compute (can be hand computed). 

```
from sympy import *
init_printing(use_unicode=False, wrap_line=False, no_global=True)

s = Symbol('s')#, positive=True)
x = Symbol('x')#, positive=True)
a = Symbol('a')#, positive=True)
F_1 = Symbol('F_1', real=True)
F_2 = Symbol('F_2', real=True)
F_3 = Symbol('F_3', real=True)
w = Symbol('w', real=True)
AE = Symbol('AE', positive=True)
L0 = Symbol('L0', positive=True)

T = sqrt(F_1**2 + F_2**2 + (F_3 - w*s)**2)

dpds = T/AE + 1

dxdp = - F_1 / T
dydp = - F_2 / T
dzdp = - F_3 / T + w*s

I1 = (dxdp * dpds).expand(s)
I2 = (dydp * dpds).expand(s)
I3 = (dzdp * dpds).expand(s)

lx = Integral( I1, (s, 0, L0)).doit()#(s, 0, L0) ).doit()
print lx
ly = Integral( I2, (s, 0, L0)).doit()#(s, 0, L0) ).doit()
print ly
lz = Integral( I3, (s, 0, L0)).doit()#(s, 0, L0) ).doit()
print lz
```

Returns unevaluated integrals for lx ly lz. 
