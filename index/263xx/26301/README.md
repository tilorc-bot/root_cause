# 26301: solve returns an empty set for a linear complex equation of parameters z and conjugate(z), although a solution is expected

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26301](https://github.com/sympy/sympy/issues/26301) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-03-04 |
| **Updated** | 2024-03-05 |

## Body

I try to solve a linear complex equation of parameters z and conjugate(z) using sympy version 1.11.1 in Python 3:

`z - 1 + 2*I*conjugate(z) - I = 0`

From analytical calculation I know the solution is `z=(1+I)/3`.

However, using the following code I receive an empty set. I also tried the above solution which shows that it is a solution.

Code input:
```
# importing from sympy library
import sympy
from sympy import conjugate, solve, Eq, simplify, symbols, I
print("sympy version", sympy.__version__)

# defining the symbolic variable 'z'
z = symbols('z')

# setting up the complex equation z - 1 + 2j*conjugate(z) - 1j
expr = z - 1 + 2*I*conjugate(z) - I
equation = Eq(expr, 0+0*I)

# solving the equation symbolically to find complex solutions
solutions = solve(equation, z)

# printing solutions (empty)
print("Solutions:", solutions)

# try my solution
mySolution = (1+I)/3
print("Check mySolution:", mySolution, " results in LHS=", simplify(expr.subs(z, mySolution)), " = RHS = 0")
```
Code output:

```
sympy version 1.11.1
Solutions: []
Check mySolution: 1/3 + I/3  results in LHS= 0  = RHS = 0
```

Question: Is this equation already too complicate to be solved with sympy?
