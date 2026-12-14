# 16396: integrate(1/(1+sqrt(tan(x))), (x, pi/3, pi/6)) does not evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16396](https://github.com/sympy/sympy/issues/16396) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2019-03-23 |
| **Updated** | 2020-05-19 |

## Body

```
>>> integrate(1/(1+sqrt(tan(x))), (x, pi/3, pi/6))
Integral(1/(sqrt(tan(x)) + 1), (x, pi/3, pi/6))

```

Similar result for the below integral as well.
```
>>> integrate(x*sin(x)/(1+cos(x)**2), (x, 0, pi))
Integral(x*sin(x)/(cos(x)**2 + 1), (x, 0, pi))
```

