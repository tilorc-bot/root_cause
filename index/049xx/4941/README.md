# 4941: Problem with integration for hyperbolic arc length integrate(sqrt(1+sinh(x/20)**2),(x,-25, 25))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4941](https://github.com/sympy/sympy/issues/4941) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2010-02-24 |
| **Updated** | 2021-11-19 |

## Body

```
Using iSympy, sympy version 0.6.5, trying
'integrate(sqrt(1+sinh(x/20)**2),(x,-25, 25))' returns 'PolynomialError:
Can't decompose (1/(1 - 2*_x1**2 + _x1**4))**(1/2)'.
```

Original issue for #4941: http://code.google.com/p/sympy/issues/detail?id=1842
Original author: https://code.google.com/u/107260287173603234071/

