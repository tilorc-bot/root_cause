# 19034: solve MatrixSymbol equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19034](https://github.com/sympy/sympy/issues/19034) |
| **State** | open |
| **Labels** | `matrices.expressions`, `solvers.solve` |
| **Opened** | 2020-03-31 |
| **Updated** | 2025-10-31 |

## Body

Could `solve()` function in sympy solve MatrixSymbol equations with Transpose?
I have tried,
```
a = MatrixSymbol('a',3,3)
b = MatrixSymbol('b',3,3)
eq = Eq(a.T*a, b.T)
solve(eq, b)
```
and returns Type error, `TypeError: Mix of Matrix and Scalar symbols`.
The solution should be obvious that `b = a.T*a`.
However, for the simplest case, where 
```
eq = Eq(2*a,b)
solve(eq, b)
```
,
`solve()` function returns the solution b = 2*a. 
I'm wondering if there are any approaches to fix it.

