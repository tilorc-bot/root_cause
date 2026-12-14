# 8736: Forbid symbol names containing "!"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8736](https://github.com/sympy/sympy/issues/8736) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Decision` |
| **Opened** | 2015-01-02 |
| **Updated** | 2015-01-02 |

## Body

This may lead to ambiguities. For example,

``` python
>>> n = Symbol('n!', real=True)
 >>> factorial(n)
n!!
```

(which is confusing with `factorial2`).

In general, I guess that symbol names which contain operators such as `+-*/^!` and similar should be forbidden.

