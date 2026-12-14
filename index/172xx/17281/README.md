# 17281: Imaginary axis should include zero(?)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17281](https://github.com/sympy/sympy/issues/17281) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-07-27 |
| **Updated** | 2019-08-05 |

## Body

It seems like this can need some refreshing once discussing the assumptions. Also see #7649
```
In [9]: from sympy import S, Symbol

In [10]: i = Symbol('i', imaginary=True)

In [11]: ri=1/i

In [12]: ri.is_finite
Out[12]: True

In [13]: x=Symbol('x')

In [14]: rx=1/x

In [15]: rx.is_finite

In [16]: r=Symbol('r', real=True)

In [17]: rr=1/r

In [18]: rr.is_finite

In [21]: S(0).is_complex
Out[21]: True

In [22]: S(0).is_imaginary
Out[22]: False

In [23]: S(0).is_real
Out[23]: True
```

It does seem a bit inconsistent that the imaginary axis is discontinuous. Clearly, currently, one should not use `imaginary=True`, but `real=True` and multiply with `I` to see what happens along the imaginary axis. Seems like a quite big potential pitfall.
