# 29123: euler_equations() raises IndexError instead of ValueError when Lagrangian has no functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29123](https://github.com/sympy/sympy/issues/29123) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-08 |
| **Updated** | 2026-02-11 |

## Body

On running

```python
from sympy import Symbol, euler_equations
L = Symbol('x')**2  # Lagrangian with no Function terms
euler_equations(L)
```
Output:- 
```python
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
Cell In[44], line 1
----> 1 euler_equations(L)

File /lib/python3.13/site-packages/sympy/calculus/euler.py:84, in euler_equations(L, funcs, vars)
     81 vars = tuple(vars) if iterable(vars) else (vars,)
     83 if not vars:
---> 84     vars = funcs[0].args
     85 else:
     86     vars = tuple(sympify(var) for var in vars)

IndexError: tuple index out of range

```
But should be valueerror instead of IndexError
