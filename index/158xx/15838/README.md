# 15838: summation((n+1) / (n*(2*n-1)*(2*n+1)), [n, 2, oo]) returns nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15838](https://github.com/sympy/sympy/issues/15838) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2019-01-24 |
| **Updated** | 2020-04-17 |

## Body

```
>>> from sympy import *
>>> n = Symbol('n')
>>> summation((n+1) / (n*(2*n-1)*(2*n+1)), [n, 2, oo])
nan
```

The actual value has a simple form: `-7/6 + log(4)`.

The finite summation also gives `nan`:
```
>>> k = Symbol('k')
>>> summation((n+1) / (n*(2*n-1)*(2*n+1)), [n, 2, k])
nan
```
