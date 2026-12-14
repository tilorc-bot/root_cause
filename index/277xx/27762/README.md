# 27762: `linsolve` behaves differently depending on the data type of the input

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27762](https://github.com/sympy/sympy/issues/27762) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-14 |
| **Updated** | 2025-07-30 |

## Body

Hello everyone,
first of all, thank you for your great work on this amazing project!  
When I try to solve a system of linear equations using `linsolve`, I get different solutions depending on whether the inputs are integer-valued floats of dtype float or explicitly cast to integers as you can see in the example below. If I pass the array as float, I get no solution, if I pass it as integers, I get a solution (infinitely many, in fact). I believe this difference in behavior must be caused by rounding errors. 

Sympy version: 1.13.1
Python version: 3.12.8

```python
import sympy as sp
import numpy as np

X = np.array([
    [  1.,   0.,   0.,   0.,   0.,   0.,   0.,   0.,   0.,   0.,   0.,  0.,   0.,   0.,   0.],
    [  1.,   1.,   0.,   0.,   0.,   1.,   0.,   0.,   0.,   0.,   0.,  0.,   0.,   0.,   0.],
    [  1.,   2.,   0.,   0.,   0.,   4.,   0.,   0.,   0.,   0.,   0.,  0.,   0.,   0.,   0.],
    [  1.,   3.,   1.,   0.,   0.,   9.,   3.,   0.,   0.,   1.,   0.,  0.,   0.,   0.,   0.],
    [  1.,   4.,   1.,   0.,   0.,  16.,   4.,   0.,   0.,   1.,   0.,  0.,   0.,   0.,   0.],
    [  1.,   5.,   0.,   1.,   0.,  25.,   0.,   5.,   0.,   0.,   0.,  0.,   1.,   0.,   0.],
    [  1.,   6.,   0.,   1.,   0.,  36.,   0.,   6.,   0.,   0.,   0.,  0.,   1.,   0.,   0.],
    [  1.,   7.,   1.,   1.,   0.,  49.,   7.,   7.,   0.,   1.,   1.,  0.,   1.,   0.,   0.],
    [  1.,   8.,   0.,   0.,   1.,  64.,   0.,   0.,   8.,   0.,   0.,  0.,   0.,   0.,   1.],
    [  1.,   9.,   0.,   0.,   1.,  81.,   0.,   0.,   9.,   0.,   0.,  0.,   0.,   0.,   1.],
    [  1.,  10.,   1.,   0.,   1., 100.,  10.,   0.,  10.,   1.,   0.,  1.,   0.,   0.,   1.],
    [  1.,  11.,   0.,   1.,   1., 121.,   0.,  11.,  11.,   0.,   0.,  0.,   1.,   1.,   1.],
    [  1.,  12.,   1.,   0.,   1., 144.,  12.,   0.,  12.,   1.,   0.,  1.,   0.,   0.,   1.]])
y = np.array([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])

A = sp.Matrix(X)
b = sp.Matrix(y)

coeffs = sp.symbols(f'c0:{X.shape[1]}')

solution = sp.linsolve((A, b), coeffs)
print("Sys solutions:", solution)

A = sp.Matrix(X.astype('int')) # only difference: explicit cast to int
solution = sp.linsolve((A, b), coeffs)
print("Sys solutions:", solution)
```

Output:
```txt
Sys solutions: EmptySet
Sys solutions: {(0, 2, -c9 - 12, -c12 - 30, -c14 - 72, -1, 5, 9, 15, c9, -21, -36, c12, -63, c14)}
```
