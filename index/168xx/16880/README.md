# 16880: Dsolve with ics can't handle non-unique solutions for constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16880](https://github.com/sympy/sympy/issues/16880) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-05-23 |
| **Updated** | 2021-01-06 |

## Body

There are two values for `C1` satisfying the initial condition. Either gives a possible solution. Depending on the interpretation of the sqrt in the ODE one possibility could be considered invalid but returning both would be better than raising:
```julia
In [45]: dsolve(f(x).diff(x)-sqrt(f(x)))                                                                                       
Out[45]: 
         2           2
       C₁    C₁⋅x   x 
f(x) = ─── + ──── + ──
        4     2     4 

In [46]: dsolve(f(x).diff(x)-sqrt(f(x)), ics={f(0):1})                                                                         
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-46-a41c74abd9cf> in <module>
----> 1 dsolve(f(x).diff(x)-sqrt(f(x)), ics={f(0):1})

~/current/sympy/sympy.git/sympy/solvers/ode.py in dsolve(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)
    672             # The key 'hint' stores the hint needed to be solved for.
    673             hint = hints['hint']
--> 674             return _helper_simplify(eq, hint, hints, simplify, ics=ics)
    675 
    676 def _helper_simplify(eq, hint, match, simplify=True, ics=None, **kwargs):

~/current/sympy/sympy.git/sympy/solvers/ode.py in _helper_simplify(eq, hint, match, simplify, ics, **kwargs)
    709     if ics and not 'power_series' in hint:
    710         if isinstance(rv, Expr):
--> 711             solved_constants = solve_ics([rv], [r['func']], cons(rv), ics)
    712             rv = rv.subs(solved_constants)
    713         else:

~/current/sympy/sympy.git/sympy/solvers/ode.py in solve_ics(sols, funcs, constants, ics)
    823 
    824     if len(solved_constants) > 1:
--> 825         raise NotImplementedError("Initial conditions produced too many solutions for constants")
    826 
    827     return solved_constants[0]

NotImplementedError: Initial conditions produced too many solutions for constants
```
