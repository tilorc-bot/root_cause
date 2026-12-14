# 19962: Error when solving ODE: 'BooleanFalse' object has no attribute 'rhs'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19962](https://github.com/sympy/sympy/issues/19962) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2020-08-14 |
| **Updated** | 2022-01-27 |

## Body

**The code that caused the problem:**
```
from sympy import *
E=symbols('E',cls=Function)
t=symbols('t')
diff1=Eq(E(t).diff(t)+Heaviside(t-1)*E(t),Heaviside(t-1)*9.43*DiracDelta(t-5))
dsolve(diff1,E(t),hint='all')
```
**The error report:**
```
AttributeError                            Traceback (most recent call last)
~/Project/forage_single/solve_eq.py in 
      6 diff1=Eq(E(t).diff(t)+Heaviside(t-1)*E(t),Heaviside(t-1)*9.43*DiracDelta(t-5))
      7 diffeq=Eq(E(t).diff(t)+Heaviside(t-1)*E(t),Heaviside(t-1)*(9.43*DiracDelta(t-5)+8.4*DiracDelta(t-7)))
----> 8 dsolve(diff1,E(t),hint='all')

~/.conda/envs/tf2.1/lib/python3.7/site-packages/sympy/solvers/ode.py in dsolve(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)
    654             for hint in hints:
    655                 try:
--> 656                     rv = _helper_simplify(eq, hint, hints[hint], simplify)
    657                 except NotImplementedError as detail:
    658                     failed_hints[hint] = detail

~/.conda/envs/tf2.1/lib/python3.7/site-packages/sympy/solvers/ode.py in _helper_simplify(eq, hint, match, simplify, ics, **kwargs)
    717 
    718     if isinstance(rv, list):
--> 719         rv = _remove_redundant_solutions(eq, rv, order, func.args[0])
    720         if len(rv) == 1:
    721             rv = rv[0]

~/.conda/envs/tf2.1/lib/python3.7/site-packages/sympy/solvers/ode.py in _remove_redundant_solutions(eq, solns, order, var)
   4687     for soln1 in solns:
   4688         for soln2 in unique_solns[:]:
-> 4689             if is_special_case_of(soln1, soln2):
   4690                 break
   4691             elif is_special_case_of(soln2, soln1):

~/.conda/envs/tf2.1/lib/python3.7/site-packages/sympy/solvers/ode.py in is_special_case_of(soln1, soln2)
   4682     """
   4683     def is_special_case_of(soln1, soln2):
-> 4684         return _is_special_case_of(soln1, soln2, eq, order, var)
   4685 
   4686     unique_solns = []

~/.conda/envs/tf2.1/lib/python3.7/site-packages/sympy/solvers/ode.py in _is_special_case_of(soln1, soln2, eq, order, var)
   4716     # In case the solution is in implicit form we subtract the sides
   4717     soln1 = soln1.rhs - soln1.lhs
-> 4718     soln2 = soln2.rhs - soln2.lhs
   4719 
   4720     # Work for the series solution

AttributeError: 'BooleanFalse' object has no attribute 'rhs'
```
