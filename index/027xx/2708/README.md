# 2708: Don't split integrals that can't be computed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2708](https://github.com/sympy/sympy/issues/2708) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2013-12-24 |
| **Updated** | 2021-11-19 |

## Body

``` py
In [11]: print(integrate(exp(1.2*n*s*z*(-x0 + z)/x0), (z, 0, x)))
-Integral(1.0*exp(1.2*n*s*z*(-x0 + z)/x0), (z, 0)) + Integral(1.0*exp(1.2*n*s*z*(-x0 + z)/x0), (z, x))
```

It should just leave it as `Integral(exp(1.2*n*s*z*(-x0 + z)/x0), (z, 0, x))`.

