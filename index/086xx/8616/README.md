# 8616: bspline integration is broke (wrong result) on 12fa4d4

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8616](https://github.com/sympy/sympy/issues/8616) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-12-15 |
| **Updated** | 2019-03-23 |

## Body

12fa4d4

``` python
Python 3.3.5 (default, Oct 18 2014, 18:30:53) 
[GCC 4.8.3] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy, numpy
>>> sympy.__version__
'0.7.6-git'
>>> h = 0.1
>>> sympy.var('x')
x
>>> arng = numpy.arange(0, 20*h, h)
>>> f = sympy.bspline_basis(3, arng, 0, x) * sympy.bspline_basis(3, arng, 3, x) * sympy.bspline_basis(3, arng, 2, x)
>>> sympy.integrate(f, (x, 0, 20*h))
-779.537566137571
```

