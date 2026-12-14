# 19092: dsolve returns incorrect result for a first order non-linear ODE

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19092](https://github.com/sympy/sympy/issues/19092) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2020-04-08 |
| **Updated** | 2020-04-17 |

## Body

Input equation:
```
import sympy as sym
v = sym.Function(v)
t = sym.Symbol('t', real=True, positive=True
g = sym.Symbol('g', real=True, positive=True
D = sym.Symbol('D', real=True, positive=True

diffeq = v(t).diff(t) + g - D*((v(t)**2)
x = sym.dsolve(diffeq, v(t))
```

Output expression:
`Eq(v(t), sqrt(g)/( sqrt(D)*tanh( sqrt(D)*sqrt(g)*(C1-t))))`

However, the correct answer to this should have 
`tanh(sqrt(D)*sqrt(g)*(C1+t)`
 in the numerator. So the correct output should be something like:
`Eq(v(t), (sqrt(g)*(tanh(sqrt(D)*sqrt(g)*(C1+t)) / sqrt(D)`

This appears to be a regression as the textbook "Elementary Mechanics using Python" uses an older version of sympy on page 71 and it returns the correct answer. The analytic solution solving the diffeq and showing tanh is in the numerator is on page 70. This book is currently free from springer (https://link.springer.com/book/10.1007/978-3-319-19596-4)

The solution with tanh in the numerator was also verified using mathematica. 
