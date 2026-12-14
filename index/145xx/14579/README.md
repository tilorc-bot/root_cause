# 14579: Can't solve Sum in sqrt

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14579](https://github.com/sympy/sympy/issues/14579) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-03-30 |
| **Updated** | 2021-09-29 |

## Body

```
>>> from sympy import *
>>> x=symbols('x')
>>> Sum(sqrt(x), (x,1,oo)).doit()
Sum(sqrt(x), (x, 1, oo))
```
where the answer should have been ```oo```(related to https://github.com/sympy/sympy/issues/14410)
