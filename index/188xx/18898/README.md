# 18898: Unable to substitute custom function inside Integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18898](https://github.com/sympy/sympy/issues/18898) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-03-18 |
| **Updated** | 2020-03-25 |

## Body

Undefined function can be substituted:
```python
>>> from sympy import Integral, symbols, Function
>>> f1 = Function('f1')
>>> x,y = symbols('x y')
>>> integ1 = Integral(f1(x,y), (y,1,2))
>>> integ1.subs(f1(x,y), x*y)
Integral(x*y, (y, 1, 2))
```

However, custom function is not substituted:
```python
>>> class f2(Function):
...     pass
>>> integ2 = Integral(f2(x,y), (y,1,2))
>>> integ2.subs(f2(x,y), x*y)
Integral(f2(x,y), (y, 1, 2))
```
