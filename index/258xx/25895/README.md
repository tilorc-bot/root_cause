# 25895: Numerical solve system of equations function (there is Abs) raise NameError 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25895](https://github.com/sympy/sympy/issues/25895) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2023-11-10 |
| **Updated** | 2023-11-11 |

## Body

```python
from sympy import nsolve, Eq, Abs, symbols

x, y = symbols('x y')


args = ([Eq(x - Abs(y), 3), Eq(4*x + 5*Abs(y), 21)], [y, x], (-10, -10))
kwargs = {'modules': ['mpmath', 'sympy']}


sol = nsolve(*args, **kwargs)
```

The error:
```python
Traceback (most recent call last):
    sol = nsolve(*args, **kwargs)
  File "sympy/utilities/decorator.py", line 87, in func_wrapper
    return func(*args, **kwargs)
  File "sympy/solvers/solvers.py", line 3065, in nsolve
    x = findroot(f, x0, J=J, **kwargs)
  File "mpmath/calculus/optimization.py", line 969, in findroot
    for x, error in iterations:
  File "mpmath/calculus/optimization.py", line 659, in __iter__
    Jx = J(*x0)
  File "<lambdifygenerated-2>", line 5, in _lambdifygenerated
    ImmutableDenseMatrix([[-(re(y)*Derivative(re(y), y) + im(y)*Derivative(im(y), y))*sign(y)/y, 1], [5*(re(y)*Derivative(re(y), y) + im(y)*Derivative(im(y), y))*sign(y)/y, 4]]))
NameError: name 'Derivative' is not defined
```
