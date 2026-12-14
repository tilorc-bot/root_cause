# 19592: Array derivative gives wrong shape

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19592](https://github.com/sympy/sympy/issues/19592) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-06-19 |
| **Updated** | 2020-09-26 |

## Body

```python3
>>> from sympy import *
>>> f, g = Function('f'), Function('g')
>>> a, b = symbols('a b')

>>> x = Array([f(a, b), g(a, b)])
>>> y = Array([a, b])
>>> x.diff(y)
[[Derivative(f(a, b), a), Derivative(g(a, b), a)], [Derivative(f(a, b), b), Derivative(g(a, b), b)]]

>>> c, d = symbols('c d')
>>> z = Array([c, d])
>>> x.diff(z)
[0, 0]
```
I wonder if this is a bug because the latter derivative should be 2*2 array with zeros
from the documentation https://docs.sympy.org/latest/modules/tensor/array.html#derivatives-by-array
