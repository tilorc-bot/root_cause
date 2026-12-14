# 9155: An even prime is not known to be 2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9155](https://github.com/sympy/sympy/issues/9155) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-03-16 |
| **Updated** | 2019-03-22 |

## Body

There's only one even prime, and it is 2. Therefore, the following assertion should hold:

``` python
>>> p = Symbol('p', prime=True, even=True)
>>> assert p < 3
```

