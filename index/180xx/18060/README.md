# 18060: Improper integral seems to be incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18060](https://github.com/sympy/sympy/issues/18060) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals` |
| **Opened** | 2019-12-17 |
| **Updated** | 2020-03-26 |

## Body

In this case, I think the result should be -pi/6, but sympy gives pi/6, I'm not sure if I'm wrong or sympy was wrong. My sympy version is 1.5.
```
>>> from sympy import *
>>> x=symbols('x')
>>> integrate(1/x/sqrt(x*x-1),(x,-oo,-2))
pi/6
```
