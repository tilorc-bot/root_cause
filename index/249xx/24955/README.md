# 24955: Timeout for dsolve(x^2*y'-y^2*y'+2*x*y=0)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24955](https://github.com/sympy/sympy/issues/24955) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-22 |
| **Updated** | 2023-03-22 |

## Body

`x^2*y'-y^2*y'+2*x*y=0`

It is differential equation with replace and separate variables solution

I use master (commit: ff86df0122294fa1c95f3450283312cd709fa021)

https://www.wolframalpha.com/input?i=x%5E2*y%27-y%5E2*y%27%2B2*x*y%3D0

```python
from sympy import dsolve
from sympy import S, Eq, Function
from sympy.abc import x

y = Function('y')

eq = Eq(x**2*y(x).diff() - y(x)**2*y(x).diff() + 2*x*y(x), S.Zero)

dsolve(eq)
```

```
^CTraceback (most recent call last):
  File "/home/satels/Private/workspace/test_sympy/test_diff_equation.py", line 9, in <module>
    dsolve(eq)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 640, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 669, in _helper_simplify
    sols = solvefunc.get_general_solution()
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/single.py", line 283, in get_general_solution
    return self._get_general_solution(simplify_flag=simplify)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/single.py", line 897, in _get_general_solution
    sol = dsolve(eq, func(x))
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 640, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 690, in _helper_simplify
    rv = _remove_redundant_solutions(eq, rv, order, func.args[0])
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 2627, in _remove_redundant_solutions
    if is_special_case_of(soln1, soln2):
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 2622, in is_special_case_of
    return _is_special_case_of(soln1, soln2, eq, order, var)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 2693, in _is_special_case_of
    constant_solns = solve(eqns, constants2)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/solvers.py", line 1147, in solve
    linear, solution = _solve_system(f, symbols, **flags)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/solvers.py", line 1934, in _solve_system
    soln = _vsolve(eq2, s, **flags)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/solvers.py", line 2606, in _vsolve
    return [i[s] for i in _solve(e, s, **flags)]
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/solvers.py", line 1714, in _solve
    result = [r for r in result if
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/solvers.py", line 1715, in <listcomp>
    checksol(f_num, r, **flags) is not False]
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/solvers/solvers.py", line 310, in checksol
    val = simplify(f.subs(sol))
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/simplify/simplify.py", line 644, in simplify
    _e = cancel(expr)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/polys/polytools.py", line 6859, in cancel
    R, (F, G) = sring((p, q), *gens, **args)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/polys/rings.py", line 163, in sring
    reps, opt = _parallel_dict_from_expr(exprs, opt)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/polys/polyutils.py", line 326, in _parallel_dict_from_expr
    exprs = [ expr.expand() for expr in exprs ]
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/polys/polyutils.py", line 326, in <listcomp>
    exprs = [ expr.expand() for expr in exprs ]
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/core/expr.py", line 3682, in expand
    expr, hit = Expr._expand_hint(expr, hint, deep=deep, **hints)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/core/expr.py", line 3615, in _expand_hint
    arg, arghit = Expr._expand_hint(arg, hint, **hints)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/core/expr.py", line 3615, in _expand_hint
    arg, arghit = Expr._expand_hint(arg, hint, **hints)
  File "/home/satels/workenv/test_sympy/lib/python3.10/site-packages/sympy/core/expr.py", line 3615, in _expand_hint
    arg, arghit = Expr._expand_hint(arg, hint, **hints)
  [Previous line repeated 12 more times]
KeyboardInterrupt
```
