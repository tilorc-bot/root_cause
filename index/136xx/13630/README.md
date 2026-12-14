# 13630: square roots don't simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13630](https://github.com/sympy/sympy/issues/13630) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2017-11-20 |
| **Updated** | 2021-08-15 |

## Body

Here's the problem.

```python
>>> from sympy import *
>>> from sympy.abc import x
>>> a=(x**2 + x*sqrt(x**2 + 1) + 1)/(x + sqrt(x**2 + 1))
>>> b=sqrt(x**2+1)
>>> solveset(Eq(a,b),x)        # these are equal
S.Complexes
>>> simplify(b)
sqrt(x**2 + 1)
>>> simplify(a)     # but this does not simplify to b
(x**2 + x*sqrt(x**2 + 1) + 1)/(x + sqrt(x**2 + 1))
>>> 
```
