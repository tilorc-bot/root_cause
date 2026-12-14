# 17528: (log((b + 3)*LambertW(1/(b + 3))/a**5)/(3*log(a))).subs(a,0) returns 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17528](https://github.com/sympy/sympy/issues/17528) |
| **State** | open |
| **Labels** | `Wrong Result` |
| **Opened** | 2019-08-27 |
| **Updated** | 2021-11-03 |

## Body

```
>>> from sympy import *
>>> from sympy.abc import a, b
>>> e = log((b + 3)*LambertW(1/(b + 3))/a**5)/(3*log(a))
>>> e.subs(a, 0)
0
>>> e.subs(b,2).subs(a,0)
nan
>>> limit(e, a, 0)
-5/3
```

