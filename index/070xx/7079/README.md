# 7079: Error in simplify for big expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7079](https://github.com/sympy/sympy/issues/7079) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-08-17 |
| **Updated** | 2021-11-19 |

## Body

In this issue I am using only symbols and simplify stucks inside some loop.

Enclosed you can find a Python script with the real case.

Please, let me know in case you need any further information.


Thank you and best regards,

Saullo


Original issue for #7079: http://code.google.com/p/sympy/issues/detail?id=3980
Original author: https://code.google.com/u/106169881325395454065/

expr:
```python
from sympy import pi, sin, cos, exp, Matrix

sympy.var('r2, r, s, t, x, i, j, omega, beta')

sympy.var('u, v, w, vt, wt, Pt, Ptt, cosa, sina')

sympy.var('cosbi, sinbi, ci, cosjt, sinjt, r2tanb, L')

sympy.var('xPL,cxPL1,cxPL2,Li,tj1,tj2,r2sinax,e1')

x0 = pi*t
x1 = t**2/2
x2 = -j*x0 + j*x1 - x0 + x1
x3 = cos(x2)
x4 = L**(-2)
x5 = 1/(i**2 + 2*i + 1)
x6 = x5*xPL
x7 = 10000.0*x6
x8 = x*x7
x9 = x**2
x10 = 5000.0*x5
x11 = x10*x9
x12 = x10*xPL**2
x13 = exp(-x11*x4 - x12*x4 + x4*x8)
x14 = x13*x3
x15 = cosa*s*x14
x16 = exp(x4*(-x11 - x12 + x8))
x17 = x16*x3
x18 = x17*x4
x19 = 10000.0*x9
x20 = x*x5
x21 = -x20 + x6
x22 = x*x18
x23 = 100000000.0*x21**2
x24 = 10000.0*x20
x25 = sin(x2)
x26 = x16*x25
x27 = x26*(j + 1)
x28 = pi*j
x29 = j*t
x30 = -t + x28 - x29 + pi
x31 = x17*x30**2
x32 = 2*x
x33 = 1/(r2**2 + r2*sina*x32 + sina**2*x9)
x34 = L*x33
x35 = x14*(-x24*x4 + x4*x7)
x36 = s*sina
x37 = sina*x13*x25*x30
x38 = x26*x30
x39 = x21*x38*x4
x40 = 2*s
expr = Matrix([
[                                    0],
[                     L*x*x15 - x15*x9],
[                                    0],
[2*x17 - x18*x19*x5 + 40000.0*x21*x22 + (x17*x24 - x17*(-20000.0*x20 + 20000.0*x6) - x22*x23)/L + x17*x23*x9/L**4],
[                   -L*x36*(x*x35 + x14) + x33*(-x27*x9 - x31*x9) - x34*(-x*x27 - x*x31) + x36*(x14*x32 + x35*x9)],
[           L*x40*(-10000.0*x*x39 + x26*(t - x28 + x29 - pi)) + x*x34*x37 -x33*x37*x9 - x40*(-x19*x39 - x32*x38)]])
```
