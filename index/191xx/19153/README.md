# 19153: Should RealElement classes be dynamically created?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19153](https://github.com/sympy/sympy/issues/19153) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-04-20 |
| **Updated** | 2022-01-06 |

## Body

Currently, there is one static class `RealElement` in the `mpelements` module. Each time a new domain of class `RealField` is created, a new `MPContext` instance is created and the `RealElement` class is assigned to the `mpf` attribute of the context. In addition, the `context` class attribute of `RealElement` is patched to point to the created context. This means that the context of the single `RealElement` class will always be the last context created.
```
>>> from sympy import *
>>> a = RR(2)
>>> a.context.prec
53
>>> b = E.n(2)
>>> x = Symbol('x')
>>> p = Poly(x + b, x)
>>> a.context.prec
10
>>> a.parent() == p.domain
True
```
`MPContext` and `RealElement` are subclassed from `mpmath`'s `PythonMPContext` and `_mpf` classes. `PythonMPContext.__init__()` creates dynamically a new `_mpf` class with name `mpf` and assigns it to the `mpf` attribute. This way, instances of different `mpf` classes will preserve their context also when working precision is temporarily changed.

 `MPContext.__init__()` is an an extended copy of `PythonMPContext.__init__()` except that no new `RealElement` class is created. Should that be done in SymPy as well?
