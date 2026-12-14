# 10905: Simple substitution integral fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10905](https://github.com/sympy/sympy/issues/10905) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-03-24 |
| **Updated** | 2019-03-19 |

## Body

For some reason this simple u-substitution integral doesn't work:

``` python
>>> integrate(2*x * sec(x**2)**2, x)
2*Integral(x*sec(x**2)**2, x)
```

The answer should be `tan(x**2)`.

