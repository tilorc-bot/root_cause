# 13847: Should Integral(f(x), (x, 0, 1)) have is_number = False? 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13847](https://github.com/sympy/sympy/issues/13847) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-01-05 |
| **Updated** | 2019-02-27 |

## Body

According to #13619, `is_number` now is only True for something that will evaluate to a number (though it may not do so with precision). For example, `f(2).is_number == False` if `f` is an undefined function. However, 
```
from sympy import *
x, f = Symbol('x'), Function('f')
Integral(f(x), (x, 0, 1)).is_number  
```
returns True in current master branch. It seems to me that the definite integral of an undefined function `f` is no more numeric than `f(1)`. 

Should `is_number` mean: no free symbols __and__  no bound symbols __and__ no AppliedUndef?
