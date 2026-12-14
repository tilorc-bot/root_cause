# 26344: Numerical solve system of equations type error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26344](https://github.com/sympy/sympy/issues/26344) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-10 |
| **Updated** | 2024-03-13 |

## Body

```python
from sympy.abc import x, y
from sympy import nsolve, Eq
equations = [Eq((x - 6)*(y - 5), 0), Eq((y - 2)/(x + y - 8), 3)]
vars = [y, x]
start_points = (-10, 6)
nsolve(equations, vars, start_points, modules=['mpmath', 'sympy'])
```

The error:
```python
Traceback (most recent call last):
    nsolve(equations, vars, start_points, modules=['mpmath', 'sympy'])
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

```python
...
nsolve(equations, vars, start_points, modules=['sympy'])
```

```python
Traceback (most recent call last):
  nsolve(equations, vars, start_points, modules=['sympy'])
  File "sympy/utilities/decorator.py", line 87, in func_wrapper
    return func(*args, **kwargs)
  File "sympy/solvers/solvers.py", line 3065, in nsolve
    x = findroot(f, x0, J=J, **kwargs)
  File "mpmath/calculus/optimization.py", line 969, in findroot
    for x, error in iterations:
  File "mpmath/calculus/optimization.py", line 91, in __iter__
    f0 = f(x0)
TypeError: _lambdifygenerated() missing 1 required positional argument: 'x'
```


```python
...
nsolve(equations, vars, start_points, modules=['numpy'])
```

```python
Traceback (most recent call last):
  nsolve(equations, vars, start_points, modules=['numpy'])
  File "sympy/utilities/decorator.py", line 87, in func_wrapper
    return func(*args, **kwargs)
  File "sympy/solvers/solvers.py", line 3065, in nsolve
    x = findroot(f, x0, J=J, **kwargs)
  File "mpmath/calculus/optimization.py", line 956, in findroot
    if norm(fx) == 0:
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```
