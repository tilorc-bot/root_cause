# 8077: wrong Sum(binomial(n, k)*(n - k)**4*(-1)**k, (k,0,n))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8077](https://github.com/sympy/sympy/issues/8077) |
| **State** | open |
| **Labels** | `Wrong Result`, `concrete` |
| **Opened** | 2014-09-22 |
| **Updated** | 2014-10-02 |

## Body

```
>>> from sympy import *
>>> n = symbols('n', integer=True, positive=True)
>>> k = symbols('k', integer=True)
>>> Sum(binomial(n, k)*(n - k)**4*(-1)**k, (k,0,n)).doit()
0
```

This is wrong for  `n <= 4`

