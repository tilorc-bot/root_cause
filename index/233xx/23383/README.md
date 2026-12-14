# 23383: Sympy subs not outputting a substituted expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23383](https://github.com/sympy/sympy/issues/23383) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2022-04-18 |
| **Updated** | 2022-05-07 |

## Body

`.evalf(subs={"k":1})`

has no substitution effect on some expressions. Full example on this SO post:
https://stackoverflow.com/questions/61465322/sympy-subs-not-outputting-a-substituted-expression/66065695#66065695

Tested on Sympy 1.10.1 

Example:


```
from sympy import *

x, t = symbols('x t')

def expt(m):
    return exp(t * (x - x ** m) / (1 - x ** m))

m = 2
s = series(expt(m), x)
ls = Add.make_args(s)
ls2 = [l.evalf(subs={x:1}) for l in ls]
print(ls2[1])

>>> t*x
```



(instead of the correct result, t )
