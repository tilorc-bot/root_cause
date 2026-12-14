# 8420: Integral(1/floor(x)**2, (x, 1, oo)).evalf() gives wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8420](https://github.com/sympy/sympy/issues/8420) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2014-11-10 |
| **Updated** | 2014-11-10 |

## Body

Of course, `evalf()` occasionaly gives "wrong" result, and always gives "wrong" result in case the expression to be evaluated is not rational. However, some accuracy is expected.

The following Integral:

``` python
Integral(1/floor(x)**2, (x, 1, oo))
```

is simply the following Sum:

``` python
Sum(1/n**2, (n, 1, oo))
```

but

``` python
In [5]: Sum(1/n**2, (n, 1, oo)).doit()
Out[5]: pi**2/6

In [6]: Integral(1/floor(x)**2, (x, 1, oo)).doit()
Out[6]: Integral(floor(x)**(-2), (x, 1, oo))

In [7]: Integral(1/floor(x)**2, (x, 1, oo)).evalf()
Out[7]: 1.6

In [8]: (pi**2/6).evalf()
Out[8]: 1.64493406684823
```

