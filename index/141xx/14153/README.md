# 14153: Problems with integrating gamma(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14153](https://github.com/sympy/sympy/issues/14153) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2018-02-11 |
| **Updated** | 2019-02-26 |

## Body

```
>>> integrate(gamma(x), (x, 0, 1)).evalf()
0.e+2
>>> integrate(gamma(x), (x, 1, oo)).evalf()
0.e+47570068656697136160215737110550609047185288636820248581862562247234450952919801593844455688557052626179293
>>> integrate(gamma(x), (x, -1, 1))
Integral(gamma(x), (x, -1, 1))
>>> integrate(gamma(x), (x, -1, 1)).evalf()
Integral(gamma(x), (x, -1, 1))
```
Does `0.e+2` mean 10**2

