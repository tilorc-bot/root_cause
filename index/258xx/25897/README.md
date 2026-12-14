# 25897: nsolve: TypeError: '>=' not supported between instances of 'NoneType' and 'int'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25897](https://github.com/sympy/sympy/issues/25897) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2023-11-11 |
| **Updated** | 2024-01-01 |

## Body

Code:
```python
from sympy import symbols, Eq, nsolve

x, y, z = symbols('x y z', real=True)

args = ([Eq(x + 1, y**2 + 2*y*z + z**2), Eq(4*y*z, 4*x + 1), Eq(x*(y + z), (y - z)**2)], [z, y, x], (-10, -10, -10))

kwargs = {'modules': ['mpmath', 'sympy']}

nsolve(*args, **kwargs)
```

The error:
```python
Traceback (most recent call last):
    nsolve(*args, **kwargs)
  File "sympy/utilities/decorator.py", line 87, in func_wrapper
    return func(*args, **kwargs)
  File "sympy/solvers/solvers.py", line 3065, in nsolve
    x = findroot(f, x0, J=J, **kwargs)
  File "mpmath/calculus/optimization.py", line 969, in findroot
    for x, error in iterations:
  File "mpmath/calculus/optimization.py", line 660, in __iter__
    s = self.ctx.lu_solve(Jx, fxn)
  File "mpmath/matrices/linalg.py", line 224, in lu_solve
    A, p = ctx.LU_decomp(A)
  File "mpmath/matrices/linalg.py", line 140, in LU_decomp
    ctx.swap_row(A, j, p[j])
  File "mpmath/matrices/matrices.py", line 880, in swap_row
    A[i,k], A[j,k] = A[j,k], A[i,k]
  File "mpmath/matrices/matrices.py", line 490, in __getitem__
    if key[0] >= self.__rows or key[1] >= self.__cols:
TypeError: '>=' not supported between instances of 'NoneType' and 'int'
```
