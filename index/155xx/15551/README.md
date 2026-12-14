# 15551: Simplification of noncommutative and symbolic matrix exponentials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15551](https://github.com/sympy/sympy/issues/15551) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2018-11-27 |
| **Updated** | 2019-01-25 |

## Body

Attempting to simplify some straightforward expressions involving exponentials of noncommutative or matrix symbols produces wrong results or TypeErrors in the following sample code:
```
from sympy import symbols, exp, exptrigsimp, MatrixSymbol

a,b = symbols('a b', commutative=False)
c = exp(a)*exp(b) - exp(b)*exp(a)
print(c) #Works as expected
print(c.simplify()) #Wrongly prints zero
print(exptrigsimp(c))
print(exptrigsimp(exp(a)*exp(b))) #Wrongly prints exp(a+b)


A = MatrixSymbol('A', 2, 2)
B = MatrixSymbol('B', 2, 2)
C = exp(A)*exp(B) - exp(B)*exp(A)
print(C)
print(C.simplify()) #This throws a TypeError.
print()
```

I have already coded up a (hackish) fix for the noncommutative symbol test case. (Pull request to follow...)

I have yet to closely look at the MatrixSymbol simplification TypeError, but it seems to come from attempting to add the scalar S.Pi/2 to the MatrixSymbol argument of some exponential function. This problem would likely be pervasive throughout the simplification code, and directly tackling it is likely to make the code significantly uglier. The task of simplifying expressions involving matrix exponentials is certainly very legitimate, but I'm wondering if it should best happen by other means.
