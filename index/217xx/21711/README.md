# 21711: odd result for  integrate(sqrt(1 - (x-1)*(x-1)), (x, 0, 1))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21711](https://github.com/sympy/sympy/issues/21711) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2021-07-06 |
| **Updated** | 2026-09-05 |

## Body

```
In [12]: integrate(sqrt(1 - (x-1)*(x-1)), (x, 0, 1))
Out[12]: Integral(Piecewise((I*(1 - x)*(x - 1)**3/(2*((x - 1)**2 - 1)**(3/2)) - I*(1 - x)*(x - 1)/(2*((x - 1)**2 - 1)**(3/2)) + 3*I*(x - 1)**2/(2*sqrt((x - 1)**2 - 1)) - I/sqrt((x - 1)**2 - 1), (x - 1)**2 > 1), ((1 - x)*(x - 1)/(2*sqrt(1 - (x - 1)**2)) + sqrt(1 - (x - 1)**2)/2 + 1/(2*sqrt(1 - (x - 1)**2)), True)), (x, 0, 1))

In [13]: integrate(sqrt(1 - (x)*(x)), (x, 0, 1))
Out[13]: pi/4
```

maxima:
```
(%i4) integrate(sqrt(1 - x^2), x, 0, 1);
                                     %pi
(%o4)                                 ---
                                       4


(%i5) integrate(sqrt(1 - (x-1)^2), x, 0, 1)
;
                                      %pi
(%o5)                                 ---
                                       4
```
