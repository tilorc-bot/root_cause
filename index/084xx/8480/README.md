# 8480: Evaluating integration of floor(x) or ceiling(x) is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8480](https://github.com/sympy/sympy/issues/8480) |
| **State** | open |
| **Labels** | `integrals`, `series` |
| **Opened** | 2014-11-20 |
| **Updated** | 2019-08-02 |

## Body

Both of these should have returned infinity:

``` python
>>> x = Symbol('x', real=True, positive=True)
>>> integrate(ceiling(x), (x, 0, oo)).evalf()
0.e+209
>>> integrate(floor(x), (x, 0, oo)).evalf()
0.e+209
```

Similarly,

``` python
>>> integrate(ceiling(x) - floor(x), (x, 0, oo)).evalf()
0.e+105
>>> integrate(x - floor(x), (x, 0, oo)).evalf()
0.e+104
```

