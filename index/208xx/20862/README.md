# 20862: Solver freezes on matrix equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20862](https://github.com/sympy/sympy/issues/20862) |
| **State** | open |
| **Labels** | `matrices`, `solvers` |
| **Opened** | 2021-01-25 |
| **Updated** | 2021-12-11 |

## Body

I'm trying to use SymPy to symbolically solve some basic matrix equations. Here's an example, using it to compute the closed-form optimal coefficient vector for least-squares linear regression:

```from sympy import *
from sympy.solvers import solve

# n := number of data points
# d := dimension of input
n, d = symbols('n d', integer=True, positive=True)

# data matrices
X = MatrixSymbol('X', n, d)
y = MatrixSymbol('y', n, 1)
# weight matrix
β = MatrixSymbol('β', d, 1)

errors = y - X*β
loss = errors.T*errors
gradient = diff(loss, β)
ans = solve(gradient, β) # this line freezes
```

This is a pretty straightforward problem with a solution of `(X.T*X)**(-1)*X.T*y`. Everything looks fine up until the point that the solver is invoked, at which point it simply freezes up and never returns an answer.

Is this a bug? Is there something I need to do differently to make it go through? Or is this a known limitation of the solver?
