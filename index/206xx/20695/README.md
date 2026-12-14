# 20695: Allow Equation class in calls to power...

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20695](https://github.com/sympy/sympy/issues/20695) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2020-12-29 |
| **Updated** | 2021-01-10 |

## Body

Once the `Equation` class is folded into `core` we will run up against the deprecation of passing anything not of type `Expr` to `power` and similar operations. As an `Equation` is simply two `Expr`, I believe it should be allowed for power and similar operations.

I want to be able to continue doing things such as:
```
>>> from sympy import *
>>> var('a b c')
(a, b, c)
>>> eq1 = Eqn(a,b/c)
>>> eq1
a = b/c
>>> eq1**3
a**3 = b**3/c**3
>>> logcombine(3*log(eq1), force=True)
log(a**3) = log(b**3/c**3)
```
