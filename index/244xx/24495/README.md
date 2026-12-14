# 24495: Necessary parenthesis in printing (or if I abused printing?)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24495](https://github.com/sympy/sympy/issues/24495) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-01-11 |
| **Updated** | 2023-01-12 |

## Body

Hello, I encountered the following when printing an expression. I'm not sure if it is sympy's issue or it is my abuse of `UnevaluatedExpr` or `is_commutative`. Could someone take a look? Thanks!
```
from sympy import *

a = Symbol('a')
u = Symbol('u')

class CommutativeUnevaluatedExpr(UnevaluatedExpr):
  is_commutative = True

a2inv = Pow(CommutativeUnevaluatedExpr(Mul(a,a,evaluate=False)), -1)
d = Mul(-2, u, a2inv)

print("This should be -2*u/(a*a)")
print(d)
```
Output:
```
This should be -2*u/(a*a)
-2*u/a*a
```

Python 3.8.10, sympy-1.11.1


