# 23206: Evalf does not evaluate some parts of expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23206](https://github.com/sympy/sympy/issues/23206) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2022-03-04 |
| **Updated** | 2022-09-21 |

## Body

When calling evalf on sympified expression, some parts of the expression does not get evaluated.
```
>>> sympy.sympify('(acot(x*log(2)))').evalf(10)
acot(x*log(2))
>>> sympy.sympify('(x*log(2))').evalf(10)
0.6931471806*x
>>> sympy.sympify('(acot(x*log(2)))').evalf(10, {'x': 1})
0.9646843921
```
Is there a way how to evaluate all the sub-expressions such as to convert `log(2)` to float?
Thanks



