# 18384: abs(sin(x)*cos(x)) integrates wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18384](https://github.com/sympy/sympy/issues/18384) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2020-01-19 |
| **Updated** | 2020-03-06 |

## Body

```
>>> from sympy import *
>>> var('phi',real=True)
phi
>>> Integral(abs(sin(phi)*cos(phi)), (phi,pi,2*pi))
Integral(Abs(sin(phi)*cos(phi)), (phi, pi, 2*pi))
>>> _.doit()
0
>>> 
```

tested with latest master
