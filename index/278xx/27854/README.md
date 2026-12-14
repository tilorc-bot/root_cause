# 27854: Infinite loop when solving normal equation with MatrixSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27854](https://github.com/sympy/sympy/issues/27854) |
| **State** | open |
| **Labels** | `matrices.expressions`, `solvers.solve` |
| **Opened** | 2025-03-30 |
| **Updated** | 2025-03-30 |

## Body

I want to solve the linear least squares problem

$$
\underset{x}{\min} \lVert A x - b \rVert_2^2.
$$

The usual approach is to take the derivative with respect to $x$, set the result equal to zero and solve it for $x$. I was able to obtain the derivative $2 A^T (A x - b)$, but as soon as I call `solve`, my computer turns into a space heater.

```python
from sympy import symbols, MatrixSymbol, solve

m, n = symbols("m n")

A = MatrixSymbol("A", m, n)
x = MatrixSymbol("x", n, 1)
b = MatrixSymbol('b', m, 1)

r = A * x - b

f = r.T * r

grad_f = f.diff(x)

print("Worked up til here:", grad_f)

print("Now entering infinite loop. Cancel with Ctrl + C.")

print(solve(grad_f, x))
```

This was on SymPy version 1.13.3.
