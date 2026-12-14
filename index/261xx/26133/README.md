# 26133: Sympy finding certain roots of a polynomial only if factored

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26133](https://github.com/sympy/sympy/issues/26133) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-28 |
| **Updated** | 2024-01-28 |

## Body

```
from sympy import *
import sympy
from sympy.abc import x
equat = x**9 - 36*x**7 + 126*x**5 - 84*x**3 + 9*x
print(factor(equat))
print("\n", "\n")
factor1 = x
factor2 = x**2 - 3
factor3 = x**6 - 33*x**4 + 27*x**2 - 3
print(roots(equat))
print("\n", "\n")
print(roots(factor3, trig = False))
```
From some testing, I found that when sympy has to solve factorable polynomials, it may disregard some of the solutions, that it may find if the polynomial is inputted by itself. In this example code
`print(roots(equat))` outputs
`{-sqrt(3): 1, sqrt(3): 1, 0: 1}`
and `print(roots(factor3, trig = False))` outputs
`8992*2**(1/3)*sqrt(21)*sin(atan(sqrt(3)/37)/3)**3/(1568*2**(1/3)*sin(atan(sqrt(3)/37)/3)**4 + 3136*2**(1/3)*sin(atan(sqrt(3)/37)/3)... `(Disregard the fact that it's not following Trig = False, as I made it present in another issue)
