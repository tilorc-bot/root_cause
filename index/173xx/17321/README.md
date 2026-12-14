# 17321: Density of product of two uniform random variables evaluates to 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17321](https://github.com/sympy/sympy/issues/17321) |
| **State** | open |
| **Labels** | `integrals`, `stats` |
| **Opened** | 2019-08-01 |
| **Updated** | 2019-11-20 |

## Body

```
>>> from sympy import *
>>> from sympy.stats import *
>>> x = Uniform('x', 0, 1)
>>> y = Uniform('y', 0, 1)
>>> density(x*y)
Lambda(_z, 0)
```
