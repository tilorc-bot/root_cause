# 15570: Derivative of Order objects is not valid

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15570](https://github.com/sympy/sympy/issues/15570) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-11-30 |
| **Updated** | 2020-05-22 |

## Body

This is incorrect: 
```
>>> x = symbols('x')
>>> O(x**2).diff(x)
O(x)
```
If an expression is `O(x**2)`, we do not know anything about its derivative. It should be unevaluated. 
