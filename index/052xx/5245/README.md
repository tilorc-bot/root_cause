# 5245: Should SympifyError (and other errors) be imported with "import *"?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5245](https://github.com/sympy/sympy/issues/5245) |
| **State** | open |
| **Labels** | `Bug`, `Code quality`, `imported` |
| **Opened** | 2011-01-09 |
| **Updated** | 2021-11-19 |

## Body

```
Right now SympifyError is not imported with "from sympy import *".  Should it be?  There are also other errors that sympy function can raise like MatrixError. But some errors are imported (from isympy):

In [2]: for i in dir():
   ...:     if "Error" in str(i):
   ...:         print i
   ...:         
   ...:         
DomainError
GeometryError
PoleError
PolynomialError
```

Original issue for #5245: http://code.google.com/p/sympy/issues/detail?id=2146
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

