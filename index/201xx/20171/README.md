# 20171: Failure to compute an integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20171](https://github.com/sympy/sympy/issues/20171) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-09-30 |
| **Updated** | 2020-09-30 |

## Body

I saw this tweet:

https://twitter.com/gregeganSF/status/1310848139650187266

It shows an integral that Wolfram fails on but Maple can do. I naively tried SymPy and we don't succeed at it either:

```
In [1]: import sympy as sm
In [2]: x = sm.symbols('x')
In [3]: f = sm.log(1 + x**2)/(9 + (7-x)**2)
In [4]: sm.integrate(f, (x, -sm.oo, sm.oo))
Out[4]: Integral(log(x**2 + 1)/(x**2 - 14*x + 58), (x, -oo, oo))
```
