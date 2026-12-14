# 23306: Why does my Taylor series Euler's Number break after 10 decimal places?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23306](https://github.com/sympy/sympy/issues/23306) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2022-04-02 |
| **Updated** | 2022-04-16 |

## Body

referencing https://en.wikipedia.org/wiki/E_(mathematical_constant)
I am specifically wondering why the value is different after 10 decimal places. 
```
from sympy import E,Sum,factorial,oo
from sympy.abc import x,n
(E**5).evalf()
```
OUTPUT:  148.413159102577

```
h = Sum((x**n)/factorial(n),(n,0,oo))
print(h.doit())
```
OUTPUT:  exp(x)
```
h.subs(x,5).evalf()
```
OUTPUT:  148.41315910258

