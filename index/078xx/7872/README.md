# 7872: Substitution in Order fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7872](https://github.com/sympy/sympy/issues/7872) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2014-08-14 |
| **Updated** | 2020-02-11 |

## Body

`O(x**3).subs(x, exp(-x**2))` should be `O(exp(-3*x**2), (x, oo))`
but gives an error

Related to #7529 

