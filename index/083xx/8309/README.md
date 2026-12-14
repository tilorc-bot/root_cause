# 8309: Printing expressions in exceptions can be expensive

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8309](https://github.com/sympy/sympy/issues/8309) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2014-10-24 |
| **Updated** | 2019-03-24 |

## Body

Something I just noticed. At https://github.com/sympy/sympy/blob/398447cc2fcd2e02e2f27314885a09097fdb7890/sympy/core/mod.py#L49 it tries to see of something is an integer by calling `int` and catching `TypeError`. This goes to https://github.com/sympy/sympy/blob/398447cc2fcd2e02e2f27314885a09097fdb7890/sympy/core/expr.py#L194 which goes to https://github.com/sympy/sympy/blob/398447cc2fcd2e02e2f27314885a09097fdb7890/sympy/core/expr.py#L3038. 

The line here is `raise TypeError('%s is not a number' % x)`. This causes it to call `str` on `x`, which calls the whole printing machinery, just so that it can caught back in mod.py and ignored. 

I'm sure this sort of issue happens everywhere. I don't know what the best way to fix it is. Probably we should avoid calling str on expressions (e.g., just putting the `type` in the error message, and maybe putting a reference to the object on the exception itself in case you really do want to know what it was). 

