# 27548: solve returns no solution depending on integer lenght

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27548](https://github.com/sympy/sympy/issues/27548) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2025-02-02 |
| **Updated** | 2025-02-03 |

## Body

I found the following unexpected behavior of sympy (version 1.13.2) running python version 3.12.3:
      
      >>> import sympy as sp
      
      >>> # This returns a solution
      >>> fx = sp.sympify("1100000000/a-1/(100000000*a*x^2)")
      >>> sp.solve(fx, sp.Symbol('x'))
      [-sqrt(11)/1100000000, sqrt(11)/1100000000]
  
      >>> # Now add one zero to one of the two integers:
      >>> fx = sp.sympify("11000000000/a-1/(100000000*a*x^2)")
      >>> sp.solve(fx, sp.Symbol('x'))
      []

A work around is to substitute x with 1/x then solve and take (1/solution):

     >>> x, a = sp.symbols('x, a')
     >>> fx = 11000000000/a-1/(100000000*a*x**2)
     >>> sols = sp.solve(fx.subs(x, 1/x), x)
     >>> sols = [1/sol for sol in sols]
     >>> sols
     [-sqrt(110)/11000000000, sqrt(110)/11000000000]
