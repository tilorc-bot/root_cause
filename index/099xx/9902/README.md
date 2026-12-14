# 9902: Sum(n**(-0.5), (n, 1, oo)).evalf() should be oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9902](https://github.com/sympy/sympy/issues/9902) |
| **State** | open |
| **Labels** | `core.evalf`, `series` |
| **Opened** | 2015-09-08 |
| **Updated** | 2019-03-20 |

## Body

Knowing that `1/n = o 1/n**a` for `a in ]0,1[`, the result of `Sum(1/n**a, (n, 1, oo)).subs(a, 0.5).evalf()` should be `oo`, the returned value is `0.e+65`. I am not sure if this is intended or not.

