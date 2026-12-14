# 11217: Set range of a Symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11217](https://github.com/sympy/sympy/issues/11217) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2016-06-09 |
| **Updated** | 2019-03-16 |

## Body

Sympy does not support symbols with variable range. I want API to support something like this : 

``` python
>>> from sympy import *
>>> x = Symbol('x', real=True, range=(1,2)U(3,4) )
```

