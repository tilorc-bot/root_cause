# 9399: Abs with assumptions is not simplified with refine.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9399](https://github.com/sympy/sympy/issues/9399) |
| **State** | open |
| **Labels** | `assumptions`, `functions.elementary.piecewise` |
| **Opened** | 2015-05-12 |
| **Updated** | 2019-03-22 |

## Body

Using assumptions `Q.is_true` is not being recognized. For example: 

```
>>> from sympy import *
>>> x,y=symbols('x y')
>>> z=y-x
>>> a1=Q.positive(z)
>>> a2=Q.is_true(z>0)
>>> print refine(abs(z), a1)
-x+y
>>> print refine(abs(z), a2)
Abs(-x+y)
```

I want to use the `Q.is_true` because that would allow me the flexibility to write `Q.is_true(y>x)` which should result in `-x+y` instead of `Abs(-x+y)`

In Maxima I would do something like:

```
assume(y>x)
abs(y-x)'''
y-x
```

I looked at the issue tracker and wiki, but couldn't resolve this issue. Let me know if I can provide more information. Thanks!

