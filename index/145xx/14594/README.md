# 14594: No solution for underdetermined system of linear equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14594](https://github.com/sympy/sympy/issues/14594) |
| **State** | open |
| **Labels** | `matrices`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2018-04-03 |
| **Updated** | 2020-03-09 |

## Body

I tried `linsolve`, `solve_linear_system` and `gauss_jordan_solve` to check if there is a solution. I checked with a particular solution, i.e giving values to the variables, x1, x2, .. , x16 (see `particular_X` in code) and evaluating Ax=B to get particular values b1, b2, .. , b11 (see `particular_B` in code). Of course, there are 12 equations and 16 variables. Here is the code:

```

from sympy import Matrix, solve_linear_system, symbols
from sympy.solvers.solveset import linsolve

B = symbols('b0:12')
X = symbols('x0:16')
A = [
    [1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0],
    [1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 1],
    [0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1]
]
A_augmented = [
    [1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, B[0]],
    [0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, B[1]],
    [1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, B[2]],
    [0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, B[3]],
    [1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 1, B[4]],
    [0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, B[5]],
    [0, 0, 0, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 0, 0, 0, B[6]],
    [0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, B[7]],
    [0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, B[8]],
    [0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, B[9]],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, B[10]],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, B[11]]
]

# check for a particular solution!
particular_X = [0, 0.5, 0, 0.5, 0.5, 0, 1.5, 1, 0, 0.5, 1, 1.5, 0.5, 0, 0.5, 0]
particular_B = Matrix([[-1], [-1], [1], [1], [-1], [1], [1], [-1], [-1], [-1], [-1], [-1]])
A_augmented_part = [
    [1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, particular_B[0]],
    [0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, particular_B[1]],
    [1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, particular_B[2]],
    [0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, particular_B[3]],
    [1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 1, particular_B[4]],
    [0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, particular_B[5]],
    [0, 0, 0, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 0, 0, 0, particular_B[6]],
    [0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, particular_B[7]],
    [0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, particular_B[8]],
    [0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, particular_B[9]],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, particular_B[10]],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, particular_B[11]]
]
# here is the check for a particular solution
print(Matrix(A)*Matrix(particular_X))
print(particular_B)
# all of them give _some_ paramatrised solution
print(solve_linear_system(Matrix(A_augmented_part), *X))
system = (Matrix(A), Matrix(particular_B))
print(linsolve(system, *X))
system = Matrix(A)
print(system.gauss_jordan_solve(Matrix(particular_B)))

# none of them give a solution
print(solve_linear_system(Matrix(A_augmented), *X))
system = (Matrix(A), Matrix(B))
print(linsolve(system, *X))
system = Matrix(A)
print(system.gauss_jordan_solve(Matrix(B)))
```

In conclusion, if I provide `A` and `particular_B` to these linear solvers, they do give a paramaterized solution. But if I give `B` as _variables_, then they are not giving any solution. Is something wrong with the solvers, or am I doing something trivially wrong? (because I checked with a particular solution right?!)
