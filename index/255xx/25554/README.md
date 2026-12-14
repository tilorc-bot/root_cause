# 25554: `expand()` does not expand matrix powers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25554](https://github.com/sympy/sympy/issues/25554) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-18 |
| **Updated** | 2023-08-20 |

## Body

When working with matrices I expect the `expand()` command to expand matrix powers (example use case: checking if two matrix expressions are equal).

Example:
```python
import sympy as sp

n, m = sp.symbols('n m')
A = sp.MatrixSymbol('A', n, m)

result = (A.T @ A) @ (A.T @ A) - A.T @ A @ A.T @ A
print(result)
```

I expect the result to be `0` based on matmul associativity, but it is giving me `(U.T*U)**2 - U.T*U*U.T*U`.
Any combination of `expand()`, `doit()`, or `simplify()` does not change the output.

For some cases (although not this one), the following hack seems to do the trick:
```python
terms, (expr,) = sp.cse(result)
result = expr.subs(terms).doit().expand()
```
with an arbitrary number and combination of `subs(terms)`, `expand()`, `doit()`, and `simplify()` for the result.

I have not found any way to expand matrix powers. Anyone have an idea?

Python 3.11.4
Sympy 1.12
