# 19859: nonlinsolve() and linsolve() fail on a under-determined system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19859](https://github.com/sympy/sympy/issues/19859) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2020-07-30 |
| **Updated** | 2020-08-26 |

## Body

Hi,
I am new to SymPy and trying to solve a parametric linear system with 4 variables x1, x2, x3, x4 and 4 parameters a, b, i, and j. The system is under-determined, it has 1 free variable despite the fact that there are 5 equations. However, `nonlinsolve()` and `linsolve()` does not detect that the system is under-determined and provided meaningless result. Here is a minimal reproducible example:
```
import sympy
x1,x2,x3,x4=sympy.symbols(", ".join("x"+str(i+1) for i in range(4)))
i,j,a,b=sympy.symbols("i, j, a, b")
sy=[x1+x2+x3+x4-1, x1+x3-i, x2+x4-j, x3-a*(x3+x4), x4-b*(x3+x4)]
sympy.nonlinsolve(sy, [x1,x2,x3,x4])
# {(i, j, 0, 0)}

sympy.linsolve(sy, [x1,x2,x3,x4])
# EmptySet()
```

And here is an example of a solution:
```
dsn={x1: -(a*x4 - b*i)/b, x2: j - x4, x3: a*x4/b, x4: x4}
# dict of substitutions which follow from the original system
dsub={(i+j):1, (a+b): 1}

# check that dsn is indeed a solution
[sympy.simplify(v.subs(dsn)).subs(dsub) for v in sy]
# [0, 0, 0, 0, 0]
```
I am using Python 3.7.6 and sympy 1.3 on a rpm based Linux.
