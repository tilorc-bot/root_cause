# 7478: risch integration of fractions involving radicals of dependent variable are not simplified [was integration of fractions is incorrect] #7478

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7478](https://github.com/sympy/sympy/issues/7478) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-05-09 |
| **Updated** | 2014-05-13 |

## Body

```
>>> print integrate(expand((x-2)/sqrt(x)),x)
2*x**(3/2)/3 - 4*sqrt(x)

>>> print integrate((x-2)/sqrt(x),x)
2*sqrt(1 + 2/(x - 2))*(x - 2)**(7/2)/(6*x + 3*(x - 2)**2 - 12) - 4*sqrt(1 + 2/(x - 2))*(x - 2)**(5/2)/(6*x + 3*(x - 2)**2 - 12) - 16*sqrt(1 + 2/(x - 2))*(x - 2)**(3/2)/(6*x + 3*(x - 2)**2 - 12) + 8*sqrt(2)*(x - 2)**2/(6*x + 3*(x - 2)**2 - 12) + 16*sqrt(2)*(x - 2)/(6*x + 3*(x - 2)**2 - 12)
```

The former is correct as you can see from differentiating the result:

```
>>> i
(x - 2)/sqrt(x)
>>> factor(integrate(i.expand()).diff(x))
(x - 2)/sqrt(x)
>>> factor(integrate(i).diff(x))
sqrt(x - 2)/sqrt(x/(x - 2))
```

reported in https://groups.google.com/forum/#!topic/sympy/pL7_YHb5DD8

