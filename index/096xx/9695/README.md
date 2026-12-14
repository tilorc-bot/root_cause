# 9695: Indexed cannot be used as integration variable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9695](https://github.com/sympy/sympy/issues/9695) |
| **State** | open |
| **Labels** | `integrals`, `tensor` |
| **Opened** | 2015-07-19 |
| **Updated** | 2019-03-21 |

## Body

`Indexed` has the potential for many applications in physics as an integration variable.

```
In [1]: from sympy.tensor import *

In [2]: i = symbols('i', cls=Idx)

In [3]: r = Indexed('r', i)

In [4]: r
Out[4]: r[i]

In [5]: Integral(r, r)
---------------------------------------------------------------------------
ValueError: Invalid limits given: (r[i],)
```

How should it work:

```
>>> integrate(r[i], r[i])
1/2*r[i]**2

>>> integrate(r[i], r[k])
r[i]*r[k]

>>> integrate(x, r[i])
x*r[i]

>>> integrate(sin(r[i]), r[i])
-cos(r[i])
```

