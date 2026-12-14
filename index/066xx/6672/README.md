# 6672: lambdify cot and acot numpy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6672](https://github.com/sympy/sympy/issues/6672) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `utilities.lambdify` |
| **Opened** | 2012-12-21 |
| **Updated** | 2021-11-19 |

## Body

```
In [7]: f = sympy.lambdify(x, sympy.cot(x), numpy)

In [8]: f(5)
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
/<ipython-input-8-786fe> in <module>()
----> 1 f(5)

/lib/python/numpy/__init__.py in <lambda>(x)

NameError: global name 'cot' is not defined

In [9]: f = sympy.lambdify(x, sympy.acot(x), numpy)

In [10]: f(5)
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
/<ipython-input-10-786f> in <module>()
----> 1 f(5)

/lib/python/numpy/__init__.py in <lambda>(x)

NameError: global name 'acot' is not defined

In [11]: 

Version Sympy 0.7.2
        Numpy 1.5.1
```

Original issue for #6672: http://code.google.com/p/sympy/issues/detail?id=3573
Original author: https://code.google.com/u/112786146078013975159/

