# 16431: a.is_zero is False does not imply a.is_nonzero is True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16431](https://github.com/sympy/sympy/issues/16431) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-03-25 |
| **Updated** | 2019-03-30 |

## Body

Not sure if I'm understanding this correctly but I had assumed that zero=False would imply that nonzero=True:
```
In [1]: a = Symbol('a', zero=False)                                                                                                            

In [2]: a.is_zero                                                                                                                              
Out[2]: False

In [3]: a.is_nonzero                                                                                                                           

In [4]: print(a.is_nonzero)                                                                                                                    
None
```
I don't see many references to `is_nonzero` in the codebase.

Should I expect this to work or should I just use `a.is_zero is False` instead of `a.is_nonzero`?
