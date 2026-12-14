# 23250: 1.10 Regression: nonlinsolve raises multivariate errors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23250](https://github.com/sympy/sympy/issues/23250) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2022-03-16 |
| **Updated** | 2022-04-03 |

## Body

This code example solves a simple equation using `nonlinsolve`. 

With `sympy` 1.9, this executes correctly with no errors. With version 1.10, the `nonlinsolve` step raises a `NotImplementedError` due to "multivariate conditions not being supported". This seems to be due to how the `max` function is parsed in the different versions. 

```
"""
Sympy version 1.10 nonlinsolve "multivariate" issue
"""

import sympy
import sympy.solvers

print(f"SymPy version : {sympy.__version__}")

# Equation to solve is y = x(z) + max(1 - a/b, 0) * z for z in terms of x(a) and max(...)

expression = "x(a) + max(1 - a / b, 0) * z"
y = sympy.symbols('y')
sym_expression = sympy.sympify(expression)

equation = sympy.Eq(y, sym_expression)

# Using solve()
solution_solve = sympy.solvers.solve(equation, sympy.Symbol('z'))
print(solution_solve)

# Using nonlinsolve() - this works in sympy 1.9, not 1.10
solution_nls = sympy.solvers.nonlinsolve([equation], sympy.Symbol('z'))
print(solution_nls)
```

Output with `sympy` version 1.9:

```
SymPy version : 1.9
[(y - x(a))/max((-a + b)/b, 0)]
{((y - x(a))/max(-a/b + 1, 0),)}
```

Output with `sympy` version 1.10:

```
SymPy version : 1.10
[(y - x(a))/Max(0, (-a + b)/b)]
Traceback (most recent call last):
  File ".../scratch_2.py", line 23, in <module>
    solution_nls = sympy.solvers.nonlinsolve([equation], sympy.Symbol('z'))
  File "...\lib\site-packages\sympy\solvers\solveset.py", line 3665, in nonlinsolve
    return _solveset_work(system, symbols)
  File "...\lib\site-packages\sympy\solvers\solveset.py", line 3413, in _solveset_work
    soln = solveset(system[0], symbols[0])
  File "...\lib\site-packages\sympy\solvers\solveset.py", line 2216, in solveset
    rv = solveset(f.xreplace({symbol: x}), x, domain)
  File "...\lib\site-packages\sympy\solvers\solveset.py", line 2240, in solveset
    return _solveset(f, symbol, domain, _check=True)
  File "...\lib\site-packages\sympy\solvers\solveset.py", line 1034, in _solveset
    expr_set_pairs = f.as_expr_set_pairs(domain)
  File "...\lib\site-packages\sympy\functions\elementary\piecewise.py", line 943, in as_expr_set_pairs
    raise NotImplementedError(filldedent('''
NotImplementedError: 
multivariate conditions are not handled.

Process finished with exit code 1

```
