# 15925: Problem integrate sqrt((1+sin(fi))**2+(cos(fi))**2)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15925](https://github.com/sympy/sympy/issues/15925) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-02-04 |
| **Updated** | 2019-02-14 |

## Body

SymPy cannot calculate the length of the cardioid.
How to write the code to calculate the length of a closed line?
Python 3.7.1 SymPy 1.3


    from sympy import *
    fi = symbols('fi')
    cont = integrate(sqrt((1+sin(fi))**2+(cos(fi))**2), (fi, -pi/2, pi/2))
    print(cont)
    >>>
    Integral(sqrt((sin(fi) + 1)**2 + cos(fi)**2), (fi, -pi/2, pi/2))

It also can not calculate the code:

    from sympy import *
    import math
    fi = symbols('fi')
    t = symbols('t')
    pp=sqrt((-12*cos(t)**2*sin(t))**2+(12*cos(t)*sin(t)**2)**2)
    cont = integrate(pp, (t, 0, pi/6),manual=True)
    print(cont)
    >>>
   12*Integral(sqrt(sin(t)**4*cos(t)**2 + sin(t)**2*cos(t)**4), (t, 0, pi/6))

