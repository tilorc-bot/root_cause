# 4787: Functions should be objects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4787](https://github.com/sympy/sympy/issues/4787) |
| **State** | open |
| **Labels** | `core`, `imported` |
| **Opened** | 2009-10-30 |
| **Updated** | 2022-09-21 |

## Body

```
Currently, a function f only exists in sympy as the class of expressions
like f(x) but not as an object in its own right. This causes a number of
problems such as the impossibility of representing f'(0) and prevents the
definition of functionals and operators on functions.
```

Original issue for #4787: http://code.google.com/p/sympy/issues/detail?id=1688
Original author: https://code.google.com/u/101272611947379421629/
Referenced issues: #4832, #4833, #4834, #3978, #6412, #5105
Original owner: https://code.google.com/u/101272611947379421629/

