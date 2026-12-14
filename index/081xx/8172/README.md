# 8172: Integration of binomial coefficients should expand them first

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8172](https://github.com/sympy/sympy/issues/8172) |
| **State** | open |
| **Labels** | `combinatorics`, `integrals` |
| **Opened** | 2014-10-02 |
| **Updated** | 2024-02-25 |

## Body

When trying to integrate a binomial coefficient with a symbol, the integration does not evaluate:

``` python
In [36]: integrate(binomial(x, 2), x)
Out[36]: Integral(binomial(x, 2), x)
```

but when expanded, it does:

``` python
In [43]: integrate(binomial(x, 2).expand(func=True), x)
Out[43]: x**3/6 - x**2/4
```

Don't you think the `integrate` function should expand the `binomial` itself, if not already expanded?

