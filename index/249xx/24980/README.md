# 24980: factor() error for symbolic matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24980](https://github.com/sympy/sympy/issues/24980) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-26 |
| **Updated** | 2023-05-04 |

## Body

An example would be:

```python
import sympy as sy

N = sy.Symbol("N", integer=True, positive=True)
P = sy.Symbol("P", integer=True, positive=True)
X = sy.MatrixSymbol("X", N, P)
Y = sy.MatrixSymbol("Y", N, P)

example =  X * X.T + Y * X.T

example.factor()     # Expect something like: (X + Y) * X.T
```

This fails with a message

```
[...]/sympy/matrices/expressions/matmul.py in as_coeff_matrices(self)
    132         coeff = Mul(*scalars)
    133         if coeff.is_commutative is False:
--> 134             raise NotImplementedError("noncommutative scalars in MatMul are not supported.")
    135 
    136         return coeff, matrices

NotImplementedError: noncommutative scalars in MatMul are not supported.
```
