# 12238: match can take a long time (possibly forever)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12238](https://github.com/sympy/sympy/issues/12238) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2017-03-01 |
| **Updated** | 2019-03-12 |

## Body

```python
>>> from sympy import *
>>> from sympy.abc import *
>>> a11, a12, a22, a13, a23, a33 = symbols('a11 a12 a22 a13 a23 a33', exclude=[x, y, z], cls=Wild)
>>> tmpl = a11*x**2 + 2*a12*x*y + a22*y**2 + 2*a13*x + 2*a23*y + a33
>>> eq = -x**2 + 12*x*y - 8*x - 36*y**2 - y - 4
>>> eq.match(tmpl)
```
